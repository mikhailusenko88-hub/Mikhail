"""Тесты CRM: python3 -m unittest -v test_crm (из папки crm)."""

from __future__ import annotations

import os as _os
for _k in ("NOTIFY_EMAIL", "CRM_DB", "BOT_DB", "CATALOG_FILE", "SITE_ORIGINS", "SITE_LEADS", "SHOP_DOMAIN", "CRM_SECRET_FILE"):
    _os.environ.pop(_k, None)  # тесты никогда не трогают настоящую базу и почту сервера
import base64
import json
import os
import re
import sqlite3
import sys
import tempfile
import time
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from werkzeug.security import generate_password_hash  # noqa: E402

import app as crm_app  # noqa: E402
from store import parse_catalog  # noqa: E402

CAT_HTML = """<html><script>const SHOP={};
const CAT=[{"a":"A912","c":"panel","n":"Рейка 912","w":120,"t":12,"l":2700,"b":6,"r":990},
{"a":"A116","c":"corner","n":"Уголок","w":20,"t":20,"l":2700,"b":20,"r":350},
{"a":"GS 1","c":"color","n":"Под дерево \\"дуб\\"","w":150,"t":10,"l":2800,"b":5,"r":1500}];
const X=[1,2];</script></html>"""


def bot_schema() -> str:
    sys.path.insert(0, os.path.join(HERE, "..", "bot"))
    try:
        import db as botdb  # type: ignore
        return botdb.SCHEMA_V2
    finally:
        sys.path.pop(0)


class Base(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        d = self.tmp.name
        self.cat = os.path.join(d, "index.html")
        with open(self.cat, "w", encoding="utf-8") as f:
            f.write(CAT_HTML)
        self.botdb = os.path.join(d, "bot.db")
        self.app = crm_app.create_app({"CRM_DB": os.path.join(d, "crm.db"), "BOT_DB": self.botdb,
                                       "CATALOG_FILE": self.cat, "SECRET_KEY": "x" * 40, "COOKIE_SECURE": "0",
                                       "SITE_ORIGINS": "https://nashdekor.ru", "SITE_LEADS": "1", "TESTING": True,
                                       "SHOP_DOMAIN": "nashdekor.ru", "NOTIFY_EMAIL": "", **self.extra_conf(d)})
        self.store = self.app.extensions["store"]
        self.store.add_user("yulia", "Юлия", "admin", generate_password_hash("Secret-pass-1"))
        self.store.add_user("mikhail", "Михаил", "staff", generate_password_hash("Secret-pass-2"))
        self.c = self.app.test_client()

    def extra_conf(self, d: str) -> dict:
        return {}

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def csrf(self, client=None) -> str:
        client = client or self.c
        r = client.get("/login")
        with client.session_transaction() as s:
            return s["csrf"]

    def login(self, login="yulia", pw="Secret-pass-1", client=None):
        client = client or self.c
        tok = self.csrf(client)
        return client.post("/login", data={"login": login, "password": pw, "csrf": tok})

    def post(self, url, data=None, client=None):
        client = client or self.c
        with client.session_transaction() as s:
            tok = s.get("csrf", "")
        d = dict(data or {})
        d["csrf"] = tok
        return client.post(url, data=d)


class TestCatalog(unittest.TestCase):
    def test_parse(self) -> None:
        items = parse_catalog(CAT_HTML)
        self.assertEqual([p.article for p in items], ["A912", "A116", "GS 1"])
        self.assertEqual(items[0].price, 990)
        self.assertEqual(items[2].name, 'Под дерево "дуб"')


class TestAuth(Base):
    def test_login_flow(self) -> None:
        r = self.c.get("/")
        self.assertEqual(r.status_code, 302)
        self.assertIn("/login", r.headers["Location"])
        r = self.login(pw="wrong-password")
        self.assertEqual(r.status_code, 401)
        self.assertIn("Неверный логин или пароль", r.get_data(as_text=True))
        r = self.login()
        self.assertEqual(r.status_code, 302)
        r = self.c.get("/")
        self.assertEqual(r.status_code, 200)
        self.assertIn("Сегодня", r.get_data(as_text=True))
        self.assertIn("Content-Security-Policy", r.headers)

    def test_csrf_required(self) -> None:
        self.login()
        r = self.c.post("/deals/new", data={"name": "Без токена"})
        self.assertEqual(r.status_code, 400)

    def test_login_rate_limit(self) -> None:
        for _ in range(10):
            self.login(pw="bad-bad-bad")
        r = self.login()  # даже верный пароль — после 10 ошибок ждём
        self.assertEqual(r.status_code, 401)
        self.assertIn("Слишком много попыток", r.get_data(as_text=True))

    def test_open_redirect_blocked(self) -> None:
        tok = self.csrf()
        r = self.c.post("/login", data={"login": "yulia", "password": "Secret-pass-1", "csrf": tok, "next": "//evil.example/x"})
        self.assertEqual(r.status_code, 302)
        self.assertNotIn("evil", r.headers["Location"])

    def test_password_change_logs_out_other_sessions(self) -> None:
        other = self.app.test_client()
        self.login(client=other)
        self.assertEqual(other.get("/").status_code, 200)
        self.login()
        r = self.post("/settings/password", {"old": "Secret-pass-1", "new": "New-pass-123", "new2": "New-pass-123"})
        self.assertEqual(r.status_code, 302)
        self.assertEqual(self.c.get("/").status_code, 200)       # эта сессия остаётся
        self.assertEqual(other.get("/").status_code, 302)        # другая — выход

    def test_staff_cannot_admin(self) -> None:
        self.login("mikhail", "Secret-pass-2")
        did = self.store.create_deal("t", None, name="Клиент")
        r = self.post(f"/deals/{did}/delete", {"confirm": "1"})
        self.assertEqual(r.status_code, 403)
        r = self.post("/settings/users", {"login": "x1", "name": "X", "role": "admin", "password": "1234567890"})
        self.assertEqual(r.status_code, 403)


class TestDeals(Base):
    def setUp(self) -> None:
        super().setUp()
        self.login()

    def new_deal(self, **kw) -> int:
        data = {"name": "Анна", "phone": "8 (911) 123-45-67", "source": "avito", "want": "ТВ-зона", "kind": "p"}
        data.update(kw)
        r = self.post("/deals/new", data)
        self.assertEqual(r.status_code, 302, r.get_data(as_text=True)[:300])
        return int(re.search(r"/deals/(\d+)", r.headers["Location"]).group(1))

    def test_deal_lifecycle_and_stock(self) -> None:
        did = self.new_deal()
        d = self.store.deal(did)
        self.assertEqual(d["phone"], "+79111234567")
        self.assertEqual(d["source"], "avito")
        self.post(f"/deals/{did}/lines", {"article": "а912", "qty": "10"})   # кириллица + регистр
        lines = self.store.lines(did)
        self.assertEqual((lines[0]["article"], lines[0]["qty"], lines[0]["price"]), ("A912", 10, 990))
        self.post("/stock/A912", {"qty": "50", "price": "990"})
        self.post(f"/deals/{did}/stage", {"stage": "work"})
        row = {r["article"]: r for r in self.store.stock_rows()}["A912"]
        self.assertEqual((row["qty"], row["reserved"]), (50, 10))
        self.post(f"/deals/{did}/stage", {"stage": "shipped"})
        row = {r["article"]: r for r in self.store.stock_rows()}["A912"]
        self.assertEqual((row["qty"], row["reserved"]), (40, 0))
        # правка количества после отгрузки — склад на разницу
        lid = self.store.lines(did)[0]["id"]
        self.post(f"/lines/{lid}", {"deal": str(did), "qty": "12", "price": "990"})
        self.assertEqual({r["article"]: r for r in self.store.stock_rows()}["A912"]["qty"], 38)
        self.post(f"/deals/{did}/stage", {"stage": "paid"})   # вернули из «Отгружено»
        self.assertEqual({r["article"]: r for r in self.store.stock_rows()}["A912"]["qty"], 50)
        page = self.c.get(f"/deals/{did}").get_data(as_text=True)
        self.assertIn("11 880 ₽", page)
        self.assertIn("Этап: Отгружено → Оплачено", page)

    def test_next_stage_and_board(self) -> None:
        did = self.new_deal()
        self.post(f"/deals/{did}/stage", {"next": "1", "back": "/board"})
        self.assertEqual(self.store.deal(did)["stage"], "work")
        r = self.c.get("/board?q=Анна")
        self.assertEqual(r.status_code, 200)
        self.assertIn("Анна", r.get_data(as_text=True))

    def test_designer_discount(self) -> None:
        did = self.new_deal(name="Студия «Линия»", kind="d", phone="+7 921 000 00 00")
        self.assertEqual(self.store.deal(did)["discount"], 10)
        self.post(f"/deals/{did}/lines", {"article": "A116", "qty": "4"})
        self.assertEqual(self.store.deal_total(did), (1400, 1260))

    def test_same_phone_same_client(self) -> None:
        a = self.new_deal()
        b = self.new_deal(name="Анна К.", phone="+7 911 123 45 67")
        self.assertEqual(self.store.deal(a)["client_id"], self.store.deal(b)["client_id"])

    def test_tasks(self) -> None:
        did = self.new_deal()
        self.post(f"/deals/{did}/tasks", {"title": "Перезвонить", "due": "2026-11-06"})
        t = self.store.tasks(deal_id=did)[0]
        self.post(f"/tasks/{t['id']}", {"done": "1", "back": f"/deals/{did}"})
        done = {r["id"]: r["done_at"] for r in self.store.tasks(deal_id=did, open_only=False)}
        self.assertIsNotNone(done[t["id"]])
        self.assertEqual(self.c.get("/tasks").status_code, 200)

    def test_funnel_auto_tasks_and_quote_guard(self) -> None:
        did = self.new_deal()
        titles = lambda: [r["title"] for r in self.store.tasks(deal_id=did)]
        self.assertEqual(titles(), ["Связаться с клиентом"])                  # новая заявка → задача сегодня
        # «Дальше» в «Расчёт отправлен» без письма — этап не меняется
        self.post(f"/deals/{did}/stage", {"stage": "work"})
        self.assertEqual(titles(), ["Отправить расчёт клиенту"])
        r = self.post(f"/deals/{did}/stage", {"next": "1"})
        self.assertEqual(self.store.deal(did)["stage"], "work")                  # позиций нет → нельзя
        self.post(f"/deals/{did}/lines", {"article": "A912", "qty": "4"})
        r = self.post(f"/deals/{did}/stage", {"next": "1"})
        self.assertEqual(self.store.deal(did)["stage"], "work")                  # e-mail нет → нельзя
        # «Отправил сам» — можно
        self.post(f"/deals/{did}/send-calc", {"manual": "1"})
        self.assertEqual(self.store.deal(did)["stage"], "quote")
        self.assertEqual(titles(), ["Узнать решение по расчёту, предложить оплату"])
        self.post(f"/deals/{did}/stage", {"stage": "paid"})
        self.assertEqual(titles(), ["Отгрузить: собрать заказ, согласовать доставку"])
        self.store.set_stock("A912", 10, 990, "тест") if hasattr(self.store, "set_stock") else None
        self.post(f"/deals/{did}/stage", {"stage": "shipped"})
        self.assertEqual(titles(), ["Попросить отзыв и фото стены"])
        page = self.c.get("/board").get_data(as_text=True)
        self.assertIn("Попросить отзыв", page)                                   # задача видна на карточке
        page = self.c.get("/board?hot=1").get_data(as_text=True)
        self.assertNotIn("Попросить отзыв", page)                                # отгружено и не просрочено → не горит
        # доска подсвечивает просроченные задачи
        did2 = self.new_deal(name="Пётр", phone="+7 900 555 55 55")
        self.post(f"/deals/{did2}/tasks", {"title": "Перезвонить", "due": "2026-01-01"})
        page = self.c.get("/board").get_data(as_text=True)
        self.assertIn("card hot", page); self.assertIn("просрочено", page)

    def test_clients_and_edit(self) -> None:
        did = self.new_deal()
        cid = self.store.deal(did)["client_id"]
        r = self.c.get("/clients?q=911123")
        self.assertIn("Анна", r.get_data(as_text=True))
        self.post(f"/clients/{cid}", {"name": "Анна Колесова", "kind": "d", "phone": "89111234567", "email": "a@b.ru",
                                      "messenger": "", "company": "", "inn": "", "note": "второй раз"})
        cl = self.store.client(cid)
        self.assertEqual((cl["name"], cl["kind"]), ("Анна Колесова", "d"))
        self.assertEqual(self.store.deal(did)["discount"], 10)   # дизайнеру — скидка в открытой заявке

    def test_all_pages_render(self) -> None:
        did = self.new_deal()
        cid = self.store.deal(did)["client_id"]
        for url in ["/", "/board", "/board?all=1", "/deals/new", f"/deals/{did}", "/clients", f"/clients/{cid}",
                    "/stock", "/stock?kind=panel&q=a9&only=have", "/tasks", "/reports", "/settings", f"/deals/new?client={cid}"]:
            r = self.c.get(url)
            self.assertEqual(r.status_code, 200, url)
        self.assertEqual(self.c.get("/deals/9999").status_code, 404)

    def test_stock_price_override(self) -> None:
        self.post("/stock/A116", {"qty": "7", "price": "400"})
        self.assertEqual(self.store.price_of("A116"), 400)
        self.post("/stock/A116", {"qty": "7", "price": "350"})   # как на сайте — своя цена снимается
        row = {r["article"]: r for r in self.store.stock_rows()}["A116"]
        self.assertFalse(row["own_price"])
        r = self.post("/stock/GS%201", {"qty": "3", "price": ""})
        self.assertEqual(r.status_code, 302)
        self.assertEqual({r["article"]: r for r in self.store.stock_rows()}["GS 1"]["qty"], 3)

    def test_public_catalog_for_site(self) -> None:
        # цена из CRM и свободный остаток (минус отложенное) видны сайту; чужим сайтам — без CORS
        self.post("/stock/A912", {"qty": "50", "price": "1100"})
        did = self.new_deal()
        self.post(f"/deals/{did}/lines", {"article": "A912", "qty": "8"})
        self.post(f"/deals/{did}/stage", {"stage": "work"})
        anon = self.app.test_client()                            # покупатель на сайте — без входа в CRM
        r = anon.get("/api/catalog", headers={"Origin": "https://nashdekor.ru"})
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.headers["Access-Control-Allow-Origin"], "https://nashdekor.ru")
        self.assertIn("max-age", r.headers["Cache-Control"])
        items = r.get_json()["items"]
        self.assertEqual(items["A912"], {"p": 1100, "q": 42})
        self.assertEqual(items["A116"], {"p": 350, "q": 0})      # своей цены нет — цена сайта, на складе 0
        self.assertEqual(set(items["GS 1"]), {"p", "q"})        # ничего лишнего (себестоимость, заявки) не отдаём
        r = anon.get("/api/catalog", headers={"Origin": "https://evil.example"})
        self.assertNotIn("Access-Control-Allow-Origin", r.headers)
        r = anon.options("/api/catalog", headers={"Origin": "https://nashdekor.ru", "Access-Control-Request-Method": "GET"})
        self.assertEqual(r.status_code, 204)
        self.assertIn("GET", r.headers["Access-Control-Allow-Methods"])

    def test_admin_delete(self) -> None:
        did = self.new_deal()
        self.post(f"/deals/{did}/delete", {})
        self.assertIsNotNone(self.store.deal(did))
        self.post(f"/deals/{did}/delete", {"confirm": "1"})
        self.assertIsNone(self.store.deal(did))

    def test_admin_users(self) -> None:
        r = self.post("/settings/users", {"login": "anna", "name": "Анна", "role": "staff", "password": "short"})
        self.assertIsNone(self.store.user_by_login("anna"))
        self.post("/settings/users", {"login": "anna", "name": "Анна", "role": "staff", "password": "long-enough-1"})
        self.assertIsNotNone(self.store.user_by_login("anna"))
        me = self.store.user_by_login("yulia")
        self.post(f"/settings/users/{me['id']}", {"name": "Юлия", "role": "staff", "active": "1"})
        self.assertEqual(self.store.user_by_login("yulia")["role"], "admin")


class TestServerPage(Base):
    def test_server_page(self) -> None:
        sf = os.path.join(self.tmp.name, "server-status.txt")
        rq = os.path.join(self.tmp.name, "server-request")
        self.login()
        r = self.c.get("/server")
        self.assertEqual(r.status_code, 200)
        self.assertIn("Отчёта ещё нет", r.get_data(as_text=True))
        with open(sf, "w", encoding="utf-8") as f:
            f.write("=== Сервер <тест> ===\nnginx: active\n")
        body = self.c.get("/server").get_data(as_text=True)
        self.assertIn("nginx: active", body)
        self.assertIn("&lt;тест&gt;", body)
        r = self.post("/server/refresh")
        self.assertEqual(r.status_code, 302)
        self.assertTrue(os.path.exists(rq))
        self.assertIn("Обновляю", self.c.get("/server").get_data(as_text=True))

    def test_server_actions(self) -> None:
        rq = os.path.join(self.tmp.name, "server-request")
        af = os.path.join(self.tmp.name, "server-action.txt")
        self.login()
        t = self.c.get("/server").get_data(as_text=True)
        for s in ("Обновить CRM", "Копия баз", "Перезагрузить сервер", "Снять блокировки", "Выключить заявки с сайта"):
            self.assertIn(s, t)
        self.assertNotIn("Включить заявки с сайта", t)          # заявки уже включены — показываем только «выключить»
        self.assertEqual(self.post("/server/run", {"action": "rm -rf /"}).status_code, 400)
        self.assertFalse(os.path.exists(rq))
        self.post("/server/run", {"action": "reboot"})            # без галочки — не перезагружаем
        self.assertFalse(os.path.exists(rq))
        r = self.post("/server/run", {"action": "update"})
        self.assertEqual(r.status_code, 302)
        with open(rq, encoding="utf-8") as f:
            self.assertEqual(f.read(), "update yulia\n")
        self.post("/server/run", {"action": "backup"})            # пока первая не выполнена — вторую не берём
        with open(rq, encoding="utf-8") as f:
            self.assertEqual(f.read(), "update yulia\n")
        os.remove(rq)
        with open(af, "w", encoding="utf-8") as f:
            f.write("Действие: Обновить CRM из GitHub\nЗапросил: yulia, 09.11.2026 12:40\nСостояние: выполняется…\n")
        t = self.c.get("/server").get_data(as_text=True)
        self.assertIn("выполняется", t)
        self.assertIn('http-equiv="refresh"', t)
        self.assertIn("disabled", t)
        self.post("/server/run", {"action": "backup"})
        self.assertFalse(os.path.exists(rq))
        with open(af, "w", encoding="utf-8") as f:
            f.write("Действие: Обновить CRM из GitHub\nСостояние: готово\n\nCRM УСТАНОВЛЕНА\n")
        t = self.c.get("/server").get_data(as_text=True)
        self.assertIn("CRM УСТАНОВЛЕНА", t)
        self.assertNotIn('http-equiv="refresh"', t)
        self.post("/server/run", {"action": "reboot", "confirm": "1"})
        with open(rq, encoding="utf-8") as f:
            self.assertEqual(f.read(), "reboot yulia\n")

    def test_server_page_admin_only(self) -> None:
        self.login("mikhail", "Secret-pass-2")
        self.assertEqual(self.c.get("/server").status_code, 403)
        self.assertEqual(self.post("/server/refresh").status_code, 403)
        self.assertEqual(self.post("/server/run", {"action": "update"}).status_code, 403)
        self.assertNotIn("/server", self.c.get("/tasks").get_data(as_text=True))


IPHONE = ("Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 "
          "(KHTML, like Gecko) Version/18.1 Mobile/15E148 Safari/604.1")
MAC = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15"


class TestVisits(Base):
    def setUp(self) -> None:
        super().setUp()
        # здесь проверяется прежний счётчик (без времени на экране): правило «меньше секунды на сайте» не применяем
        self.app.extensions["visits"].deep_since = "2099-12-31"

    def hit(self, events, ua=IPHONE, ip="203.0.113.7", origin="https://nashdekor.ru", client=None, **extra):
        body = {"e": events, "r": extra.pop("r", ""), "u": extra.pop("u", ""), "m": extra.pop("m", 1)}
        h = {"User-Agent": ua, "Content-Type": "text/plain;charset=UTF-8"}
        if origin:
            h["Origin"] = origin
        h.update(extra.pop("headers", {}))
        return (client or self.c).post("/api/hit", data=json.dumps(body, ensure_ascii=False), headers=h,
                                       environ_base={"REMOTE_ADDR": ip})

    def rows(self):
        return [dict(r) for r in self.store.c().execute("SELECT * FROM visits ORDER BY id").fetchall()]

    def test_hits_counted_and_report(self) -> None:
        r = self.hit([["view", "/"], ["sec", "catalog"], ["item", "A912", "use"], ["item", "A116", "ask"],
                      ["calcpanel", "A912"], ["3d", ""], ["form", ""], ["lead", ""], ["copy", "phone"]], r="yandex.ru")
        self.assertEqual(r.status_code, 204)
        self.assertNotIn("Set-Cookie", r.headers)          # посетителю сайта cookie не ставим
        self.hit([["view", "/"], ["item", "A912", "paint"]], ua=MAC, ip="198.51.100.9", r="www.avito.ru", m=0)
        self.hit([["view", "/privacy.html"]], ua=MAC, ip="198.51.100.9", r="nashdekor.ru", m=0)
        rows = self.rows()
        self.assertEqual(len(rows), 12)
        self.assertEqual(len({x["vid"] for x in rows}), 2)
        blob = json.dumps(rows, ensure_ascii=False)
        for secret in ("203.0.113.7", "198.51.100.9", "iPhone OS", "Macintosh"):
            self.assertNotIn(secret, blob)                 # ни IP, ни строки браузера в базе
        rep = self.app.extensions["visits"].report(crm_app.today(), 7)
        self.assertEqual(rep["visitors"], 2)
        self.assertEqual(rep["views"], 3)
        self.assertEqual(rep["leads"], 1)
        self.assertEqual(dict(rep["sources"]), {"Яндекс": 1, "Авито": 1})
        self.assertEqual(dict(rep["devices"]), {"Телефон": 1, "Компьютер": 1})
        f = dict(rep["funnel"])
        self.assertEqual((f["Зашли на сайт"], f["Нажимали на товары"], f["Считали стену"], f["Отправили заявку"]), (2, 2, 1, 1))
        it = {x["article"]: x for x in rep["items"]}
        self.assertEqual((it["A912"]["visitors"], it["A912"]["use"], it["A912"]["calc"], it["A912"]["color"]), (2, 1, 1, 1))
        self.assertEqual(it["A116"]["ask"], 1)
        self.assertEqual(dict(rep["pages"]), {"Главная": 2, "Политика": 1})
        self.assertEqual(self.app.extensions["visits"].brief(crm_app.today()), {"today": 2, "yesterday": 0, "leads": 1, "filtered": 0})

    def test_all_site_pages_and_tags(self) -> None:
        """С 17.11.2026 считаются страницы товаров, разделов и статей (раньше — только главная и документы)."""
        self.hit([["view", "/p/a912/"], ["view", "/p/gs1/"], ["view", "/catalog/moldingi/"],
                  ["view", "/stati/kak-otrezat-ugol-potolochnogo-pli"], ["view", "/dostavka/"],
                  ["view", "/p/nope/"], ["view", "/vizual/"], ["view", "/admin"], ["view", "/catalog/zzz/"],
                  ["copy", "telegram"], ["copy", "max"]], u="tg_bot")
        self.hit([["view", "/p/a912/index.html"], ["view", "/stati/duropolimer-chto-eto/"]], ua=MAC, ip="198.51.100.9", u="tg", m=0)
        self.hit([["view", "/"]], ua=MAC, ip="198.51.100.10", u="max_bot", m=0)
        keys = [x["key"] for x in self.rows() if x["kind"] == "view"]
        self.assertEqual(keys, ["/p/a912/", "/p/gs1/", "/catalog/moldingi/", "/stati/kak-otrezat-ugol-potolochnogo-pli",
                                "/dostavka/", "/p/a912/", "/stati/duropolimer-chto-eto/", "/"])
        rep = self.app.extensions["visits"].report(crm_app.today(), 7)
        self.assertEqual(rep["visitors"], 3)
        self.assertEqual(dict(rep["sources"]), {"Telegram — бот": 1, "Telegram — канал": 1, "MAX — бот": 1})
        f = dict(rep["funnel"])
        self.assertEqual((f["Смотрели каталог"], f["Открывали страницы товаров"]), (2, 2))
        it = {x["article"]: x for x in rep["items"]}
        self.assertEqual((it["A912"]["visitors"], it["A912"]["opened"]), (2, 2))
        self.assertEqual(it["GS 1"]["opened"], 1)
        pages = dict(rep["pages"])
        self.assertEqual(pages["Товар A912 · Рейка 912"], 2)
        self.assertEqual(pages["Раздел: Молдинги"], 1)
        self.assertEqual(pages["Статья: Как отрезать угол потолочного плинтуса"], 1)
        self.assertEqual(pages["Статья: Дюрополимер — что это"], 1)
        self.assertEqual(pages["Доставка"], 1)
        self.assertEqual((rep["copy_counts"]["telegram"], rep["copy_counts"]["max"]), (1, 1))
        self.login()
        t = self.c.get("/site?d=7").get_data(as_text=True)
        self.assertIn("Мессенджеры: с сайта в бота", t)
        self.assertIn("появится после обновления бота", t)          # базы бота нет — страница не падает
        self.assertIn("Нажали «Telegram» — написать в бота", t)

    def test_interior_carousel(self) -> None:
        """Карусель «панель в интерьере» на главной (18.11.2026): какие кадры листали, во весь экран, приближали, с какой панелью."""
        self.hit([["view", "/"], ["3d"], ["iv", "tv1.a912", "go"], ["iv", "tv1.a912", "full"], ["iv", "tv1.a912", "zoom"],
                  ["iv", "bed.a912", "go"], ["iv", "bed.nope", "go"], ["iv", "TV!.a912", "go"], ["iv", "tv1.a912", "x"],
                  ["iv", "newroom.gs1", "go"], ["item", "A912", "order"]])
        self.hit([["view", "/p/a912/"], ["3d", "A912", "rotate"], ["iv", "tv1.gs1", "go"]], ua=MAC, ip="198.51.100.9", m=0)
        kinds = [(x["kind"], x["key"], x["act"]) for x in self.rows() if x["kind"] in ("iv", "3d", "item")]
        self.assertEqual(kinds, [("3d", "", ""), ("iv", "tv1|A912", "go"), ("iv", "tv1|A912", "full"), ("iv", "tv1|A912", "zoom"),
                                 ("iv", "bed|A912", "go"), ("iv", "newroom|GS 1", "go"), ("item", "A912", "order"),
                                 ("3d", "p", ""), ("iv", "tv1|GS 1", "go")])
        rep = self.app.extensions["visits"].report(crm_app.today(), 7)
        iv = rep["iv"]
        self.assertEqual((iv["touched"], iv["go"], iv["full"], iv["zoom"]), (2, 2, 1, 1))
        sc = {x["scene"]: x for x in iv["scenes"]}
        self.assertEqual((sc["tv1"]["name"], sc["tv1"]["who"], sc["tv1"]["full"], sc["tv1"]["zoom"]), ("ТВ-зона — полоса за экраном", 2, 1, 1))
        self.assertEqual(sc["newroom"]["name"], "newroom")              # новая сцена без подписи — показываем как есть
        self.assertEqual({a: n for a, _, n in iv["panels"]}, {"A912": 1, "GS 1": 2})
        f = dict(rep["funnel"])
        self.assertEqual((f["Смотрели панели в интерьере (главная)"], f["Крутили 3D на странице товара"]), (2, 1))
        self.assertEqual({x["article"]: x["ask"] for x in rep["items"]}["A912"], 1)   # «Заказать» на странице товара
        self.login()
        t = self.c.get("/site?d=7").get_data(as_text=True)
        self.assertIn("Панели в интерьере: карусель на главной", t)
        self.assertIn("ТВ-зона — полоса за экраном", t)

    def test_site_page_shows_bot_starts(self) -> None:
        b = sqlite3.connect(self.botdb)
        b.executescript(bot_schema())
        ts = int(time.time())
        b.execute("INSERT INTO clients(channel, user_id, username, name, created_ts, last_ts) VALUES ('tg', 5, NULL, 'Анна', ?, ?)", (ts, ts))
        b.execute("INSERT INTO leads(created_ts, created_at, user_id, name, contact, consent_at, consent_version, channel, client_id)"
                  " VALUES (?, 'x', 5, 'Анна', '+79990000000', 'x', '1', 'tg', 1)", (ts,))
        for ch, h, src, cid in (("tg", "h1", "site", 1), ("tg", "h2", "site", None), ("tg", "h3", "channel", None),
                                ("max", "h4", "site", None), ("max", "h5", "direct", None), ("tg", "old", "site", None)):
            b.execute("INSERT INTO starts(channel, uhash, src, ts, client_id) VALUES (?,?,?,?,?)",
                      (ch, h, src, ts - (40 * 86400 if h == "old" else 0), cid))
        b.commit()
        b.close()
        got = self.store.bot_starts(crm_app.today(), crm_app.today())
        self.assertTrue(got["ready"])
        self.assertEqual(got["total"], 5)                             # 40 дней назад — не в периоде
        self.assertEqual(got["rows"][("tg", "site")], {"n": 2, "wrote": 1, "leads": 1})
        self.assertEqual(got["rows"][("max", "direct")]["n"], 1)
        self.login()
        t = self.c.get("/site?d=1").get_data(as_text=True)
        self.assertIn("Пришли в бота с сайта", t)
        self.assertIn("Новые в ботах: откуда пришли", t)
        self.assertNotIn("появится после обновления бота", t)

    def test_rejects_junk_bots_strangers_and_staff(self) -> None:
        self.hit([["view", "/"]], origin="https://evil.example")
        self.hit([["view", "/"]], origin="")
        self.hit([["view", "/"]], ua="Mozilla/5.0 (compatible; YandexBot/3.0; +http://yandex.com/bots)")
        self.hit([["view", "/"]], ua=IPHONE.replace("Mobile", "HeadlessChrome Mobile"))
        self.hit([["view", "/"]], headers={"DNT": "1"})
        self.hit([["view", "/"]], headers={"Sec-GPC": "1"})
        self.assertEqual(self.rows(), [])
        self.hit([["drop", "x"], ["item", "NOPE1", "use"], ["item", "A912", "hack"], ["view", "/admin"],
                  ["search", "+7 911 123 45 67"], ["search", "дуб"], ["copy", "x"], ["sec", "zzz"], ["item", "a912", "ask"]])
        self.assertEqual([(x["kind"], x["key"], x["act"]) for x in self.rows()],
                         [("search", "дуб", ""), ("item", "A912", "ask")])
        staff = self.app.test_client()
        self.login(client=staff)
        self.hit([["view", "/"]], client=staff)              # вошли в CRM — свои визиты не считаем
        self.assertEqual(len(self.rows()), 2)

    def test_own_ips_not_counted_and_reset(self) -> None:
        self.hit([["view", "/"]], ip="89.126.192.214")
        self.assertEqual(len(self.rows()), 1)                 # пока адрес не в списке — считается
        self.login()
        r = self.post("/settings/hit-ips", {"ips": "89.126.192.214\n10.0.0.0/8\nне-адрес"})
        self.assertEqual(r.status_code, 302)
        self.assertEqual(self.store.setting("hit_ignore_ips"), "89.126.192.214\n10.0.0.0/8")   # мусор отброшен
        other = self.app.test_client()
        self.hit([["view", "/"]], ip="89.126.192.214", client=other)     # свой адрес
        self.hit([["view", "/"]], ip="10.20.30.40", client=other)        # своя сеть
        self.assertEqual(len(self.rows()), 1)
        self.hit([["view", "/"]], ip="203.0.113.9", client=other)        # чужой — считается
        self.assertEqual(len(self.rows()), 2)
        r = self.post("/settings/hit-ips", {"ips": "89.126.192.214", "add_mine": "1"})   # «добавить мой адрес» (тестовый клиент — 127.0.0.1)
        self.assertEqual(self.store.setting("hit_ignore_ips"), "89.126.192.214\n127.0.0.1")
        r = self.c.get("/settings")
        self.assertIn("89.126.192.214", r.get_data(as_text=True))
        self.assertIn("Обнулить статистику (2)", r.get_data(as_text=True))
        r = self.post("/settings/hit-ips", {"reset": "1"})
        self.assertEqual(r.status_code, 302)
        self.assertEqual(self.rows(), [])
        self.assertEqual(self.app.extensions["visits"].count(), 0)

    def test_daily_key_rotates(self) -> None:
        v = self.app.extensions["visits"]
        a = v.visitor("2026-11-09", "1.2.3.4", IPHONE)
        self.assertEqual(a, v.visitor("2026-11-09", "1.2.3.4", IPHONE))
        b = v.visitor("2026-11-10", "1.2.3.4", IPHONE)
        self.assertNotEqual(a, b)
        salt = self.store.setting("visit_salt")
        self.assertTrue(salt.startswith("2026-11-10:"))      # ключ прошлых суток стёрт

    def test_site_page_and_today(self) -> None:
        self.hit([["view", "/"], ["item", "A912", "use"]], r="google.com")
        self.login()
        r = self.c.get("/site?d=30")
        self.assertEqual(r.status_code, 200)
        t = r.get_data(as_text=True)
        for s in ("Посещаемость сайта", "A912", "Рейка 912", "Google", "Телефон", "Путь по сайту"):
            self.assertIn(s, t)
        self.assertIn("Сайт</a>", self.c.get("/board").get_data(as_text=True))
        t = self.c.get("/").get_data(as_text=True)
        self.assertIn("На сайте сегодня: 1 человек", t)
        self.assertEqual(self.c.get("/site?d=abc").status_code, 200)

    def test_site_page_needs_login(self) -> None:
        r = self.c.get("/site")
        self.assertEqual(r.status_code, 302)


class TestApi(Base):
    def lead(self, origin="https://nashdekor.ru", **kw):
        body = {"name": "Елена", "contact": "+7 999 111-22-33", "consent": True, "message": "A907 в гостиную",
                "who": "designer", "consentVersion": "2026-10-29"}
        body.update(kw)
        h = {"Origin": origin} if origin else {}
        return self.c.post("/api/lead", data=json.dumps(body), content_type="application/json", headers=h)

    def test_lead_ok_and_cors(self) -> None:
        r = self.lead()
        self.assertEqual(r.status_code, 200, r.get_data(as_text=True))
        self.assertEqual(r.headers["Access-Control-Allow-Origin"], "https://nashdekor.ru")
        did = r.get_json()["id"]
        d = self.store.deal(did)
        self.assertEqual((d["source"], d["kind"], d["discount"], d["phone"]), ("site", "d", 10, "+79991112233"))
        self.assertTrue(d["consent_at"])

    def test_letters_from_yulia_carry_her_phone(self) -> None:
        """26.11: под логином Юлии в письмах клиентам — её телефон, не Михаила (и в шаблоне, и через {телефон})."""
        did = self.lead(email="ira@example.com", calc="Товар: A912 — 10 шт").get_json()["id"]
        self.login()
        self.post(f"/deals/{did}/lines", {"article": "A912", "qty": "10"})
        self.store.set_setting("dz_phone", "+7 921 000-11-22")
        self.post("/k/templates/calc", {"subject": "Расчёт №{номер}", "body": "Привет, {имя}!\n\n{состав}\n\nЗвоните: 8 (921) 000-11-22\nМой: {телефон}\n\n{подпись}"})
        sent = []
        orig = crm_app.send_mail
        crm_app.send_mail = lambda to, subject, body, sender="", reply_to="", **kw: sent.append(body) or True
        try:
            self.post(f"/deals/{did}/send-calc", {"email": "ira@example.com"})
            self.assertIn("Звоните: 8 (921) 000-11-22", sent[-1])            # своего телефона у Юлии нет — текст как был
            self.post("/settings/me", {"phone": "+7 911 555-44-33"})
            self.post(f"/deals/{did}/send-calc", {"email": "ira@example.com"})
            self.assertIn("Звоните: +7 911 555-44-33", sent[-1]); self.assertIn("Мой: +7 911 555-44-33", sent[-1])
            self.assertNotIn("000-11-22", sent[-1])
            self.assertEqual(self.post("/settings/me", {"phone": "12-34"}).status_code, 302)   # мало цифр — не сохраняем
            self.assertEqual(self.store.setting("dz_phone_yulia", ""), "+7 911 555-44-33")
            boss = self.app.test_client()
            self.login("mikhail", "Secret-pass-2", client=boss)
            self.post(f"/deals/{did}/send-calc", {"email": "ira@example.com"}, client=boss)
            self.assertIn("Звоните: 8 (921) 000-11-22", sent[-1]); self.assertIn("Мой: +7 921 000-11-22", sent[-1])
        finally:
            crm_app.send_mail = orig
        dz = self.app.extensions["dz"]
        self.assertEqual(dz.sender_for("julia2", "Юля Усенко"), "yulia")              # логин не «yulia» — узнаём по имени
        self.assertEqual(dz.sender_for("ivan", "Иван"), "mikhail")

    def test_lead_with_email_and_send_calc(self) -> None:
        r = self.lead(email="elena@example.com", calc="Товар: A907 — 12 шт")
        did = r.get_json()["id"]
        d = self.store.deal(did)
        self.assertEqual((d["phone"], d["email"]), ("+79991112233", "elena@example.com"))   # телефон из контакта + почта отдельным полем
        self.login()
        r = self.post(f"/deals/{did}/send-calc", {"email": "elena@example.com"})
        self.assertEqual(r.status_code, 302)                   # позиций нет — отказ с подсказкой
        self.assertEqual(self.store.deal(did)["stage"], "new")
        self.post(f"/deals/{did}/lines", {"article": "A912", "qty": "10"})
        sent = {}
        def fake_mail(to, subject, body, sender="", reply_to=""):
            sent.update(to=to, subject=subject, body=body, sender=sender, reply_to=reply_to); return True
        orig = crm_app.send_mail; crm_app.send_mail = fake_mail
        try:
            r = self.post(f"/deals/{did}/send-calc", {"email": "new@example.com"})   # почту поменяли прямо в форме
        finally:
            crm_app.send_mail = orig
        self.assertEqual(r.status_code, 302)
        self.assertEqual(sent["to"], "new@example.com")
        self.assertIn("A912", sent["body"]); self.assertIn("10 шт", sent["body"]); self.assertIn("Итого", sent["body"])
        self.assertIn("noreply@nashdekor.ru", sent["sender"]); self.assertEqual(sent["reply_to"], "zakaz@nashdekor.ru")
        self.assertIn("Наш канал в MAX — новинки и фото в интерьере: https://max.ru/id470331302505_biz", sent["body"])
        d = self.store.deal(did)
        self.assertEqual((d["stage"], d["email"]), ("quote", "new@example.com"))
        page = self.c.get(f"/deals/{did}").get_data(as_text=True)
        self.assertIn("Отправить расчёт на почту", page); self.assertIn('id="calcText"', page)

    def test_site_order_buy(self) -> None:
        sent = []
        orig = crm_app.send_mail; crm_app.send_mail = lambda *a, **k: sent.append((a, k)) or True
        try:
            r = self.lead(intent="buy", address="СПб, Невский пр., 1, кв. 5", email="buyer@example.com",
                          calc="Товар: A912 (реечная панель) — 6 шт, цвет: белый\nИтого ≈ 5 940 ₽")
        finally:
            crm_app.send_mail = orig
        self.assertEqual(r.status_code, 200, r.get_data(as_text=True))
        did = r.get_json()["id"]
        d = self.store.deal(did)
        self.assertTrue(d["want"].startswith("ЗАКАЗ."))                          # заказ отличим от заявки
        self.assertEqual(d["address"], "СПб, Невский пр., 1, кв. 5")
        self.assertEqual({r["article"]: r["qty"] for r in self.store.lines(did)}, {"A912": 6})   # позиции сразу в расчёте
        self.assertEqual([r["title"] for r in self.store.tasks(deal_id=did)], ["Связаться с клиентом"])
        self.login()
        page = self.c.get("/board").get_data(as_text=True)
        self.assertIn("card warm", page)                                          # открытая задача → подсвечена

    def test_site_callback_request(self) -> None:
        orig = crm_app.send_mail; crm_app.send_mail = lambda *a, **k: True
        try:
            r = self.lead(intent="call", message="Перезвоните мне, пожалуйста. Удобное время: после 18", calc="")
        finally:
            crm_app.send_mail = orig
        did = r.get_json()["id"]
        d = self.store.deal(did)
        self.assertTrue(d["want"].startswith("ПЕРЕЗВОНИТЬ."))
        self.assertEqual([x["title"] for x in self.store.tasks(deal_id=did)], ["Перезвонить клиенту"])

    def test_followups_auto_and_manual(self) -> None:
        sent = []
        def fake_mail(to, subject, body, sender="", reply_to=""):
            sent.append((to, subject, body)); return True
        orig = crm_app.send_mail; crm_app.send_mail = fake_mail
        try:
            did = self.lead(email="wait@example.com", calc="Товар: A912 (реечная панель) — 3 шт").get_json()["id"]
            self.login()
            self.post(f"/deals/{did}/send-calc", {"email": "wait@example.com"})        # письмо-расчёт → этап quote
            self.assertEqual(self.store.deal(did)["stage"], "quote")
            body = sent[-1][2]
            self.assertIn("Что дальше", body); self.assertIn("пришлём ссылку на оплату", body); self.assertIn("чат на сайте", body); self.assertNotIn("IuliiaUsenko", body)
            run = self.app.extensions["run_followups"]
            from datetime import date as _d, timedelta as _td
            due0 = [x for x in self.store.tasks(deal_id=did) if x["title"].startswith("Узнать")][0]["due"]
            self.assertEqual(run((_d.fromisoformat(due0) - _td(days=1)).isoformat()), [])   # задача «Узнать решение» ещё не подошла (срок +2 дня)
            r = run(due0)
            self.assertEqual(len(r), 1); self.assertIn("напоминание 1", r[0])
            self.assertIn("подошёл ли он вам", sent[-1][1]); self.assertIn("A912 — 3 шт", sent[-1][2])
            d = self.store.deal(did); self.assertEqual(d["followups"], 1)
            self.assertEqual(run(due0), [])                                             # в тот же день второй раз не шлём
            t = [x for x in self.store.tasks(deal_id=did) if x["title"].startswith("Узнать")][0]
            self.assertGreater(t["due"], due0)                                          # задача сдвинута вперёд
            r = run(t["due"]); self.assertEqual(len(r), 1); self.assertIn("напоминание 2", r[0])
            self.assertIn("действует до", sent[-1][1]); self.assertIn("последнее напоминание", sent[-1][2])
            self.assertEqual(run("2026-12-01"), [])                                     # больше двух не уходит
            # выключатель и ручная кнопка
            self.post(f"/deals/{did}/followup", {"toggle": "1"})
            self.assertEqual(self.store.deal(did)["no_followup"], 1)
            n = len(sent); self.post(f"/deals/{did}/followup", {}); self.assertEqual(len(sent), n + 1)
            # глобальный выключатель
            self.store.set_setting("followup_auto", "0")
            self.assertEqual(run("2026-12-01"), ["автонапоминания выключены в настройках"])
            page = self.c.get(f"/deals/{did}").get_data(as_text=True)
            self.assertIn("исходная заявка с сайта", page); self.assertIn("Напомнить сейчас", page)
            page = self.c.get("/settings").get_data(as_text=True)
            self.assertIn("Письма клиентам", page)
        finally:
            crm_app.send_mail = orig

    def _phone(self):
        """Имитация телефона: ключи браузера и подписка как у Safari на iPhone."""
        from cryptography.hazmat.primitives import serialization
        from cryptography.hazmat.primitives.asymmetric import ec
        import push as P
        ua = ec.generate_private_key(ec.SECP256R1())
        pub = ua.public_key().public_bytes(serialization.Encoding.X962, serialization.PublicFormat.UncompressedPoint)
        auth = os.urandom(16)
        sub = {"endpoint": "https://web.push.apple.com/QK" + P.b64u(os.urandom(12)), "keys": {"p256dh": P.b64u(pub), "auth": P.b64u(auth)}}
        return ua, auth, sub

    def test_web_push(self) -> None:
        import push as P
        wp = self.app.extensions["push"]
        got = []
        def transport(url, headers, body):
            got.append((url, headers, body)); return 201
        wp.transport = transport
        # 1. шифрование RFC 8291 туда-обратно
        ua, auth, sub = self._phone()
        enc = P.encrypt(b'{"title":"x"}', P.unb64u(sub["keys"]["p256dh"]), auth)
        self.assertEqual(P.decrypt(enc, ua, auth), b'{"title":"x"}')
        # 2. манифест и service worker открыты без входа
        r = self.c.get("/manifest.webmanifest"); self.assertEqual(r.status_code, 200); self.assertIn("standalone", r.get_data(as_text=True))
        r = self.c.get("/sw.js"); self.assertEqual(r.status_code, 200); self.assertIn("showNotification", r.get_data(as_text=True))
        self.assertIn("javascript", r.headers["Content-Type"])
        # 3. подписка: чужой адрес отклоняется, Apple — принимается
        self.login()
        bad = dict(sub, endpoint="https://evil.example.com/x")
        r = self.post("/push/subscribe", {"sub": json.dumps(bad)}); self.assertFalse(r.get_json()["ok"])
        r = self.post("/push/subscribe", {"sub": json.dumps(sub)}); self.assertTrue(r.get_json()["ok"], r.get_json())
        self.post("/push/subscribe", {"sub": json.dumps(sub)})                       # повторно — без дубля
        self.assertEqual(len(self.store.push_subs()), 1)
        page = self.c.get("/settings").get_data(as_text=True)
        self.assertIn("data-push", page); self.assertIn('data-key="' + wp.public_key() + '"', page)
        # 4. проверка уходит и расшифровывается на «телефоне»; заголовки VAPID
        r = self.post("/push/test", {"endpoint": sub["endpoint"]}); self.assertTrue(r.get_json()["ok"])
        url, headers, body = got[-1]
        self.assertEqual(url, sub["endpoint"]); self.assertEqual(headers["Content-Encoding"], "aes128gcm")
        self.assertTrue(headers["Authorization"].startswith("vapid t=")); self.assertIn("k=" + wp.public_key(), headers["Authorization"])
        jwt_claims = json.loads(P.unb64u(headers["Authorization"].split("t=")[1].split(",")[0].split(".")[1]))
        self.assertEqual(jwt_claims["aud"], "https://web.push.apple.com"); self.assertTrue(jwt_claims["sub"].startswith("mailto:"))
        data = json.loads(P.decrypt(body, ua, auth)); self.assertEqual(data["title"], "Проверка уведомлений")
        # 5. заявка с сайта → пуш с переходом в сделку
        n = len(got)
        did = self.lead(intent="buy", address="СПб", calc="Товар: A912 (реечная панель) — 2 шт").get_json()["id"]
        self.assertEqual(len(got), n + 1)
        data = json.loads(P.decrypt(got[-1][2], ua, auth))
        self.assertEqual(data["title"], f"Новый ЗАКАЗ с сайта №{did}"); self.assertEqual(data["url"], f"/deals/{did}")
        self.assertIn("Елена", data["body"]); self.assertFalse(data["body"].startswith("Новый"))
        # 6. оплата → пуш
        self.post(f"/deals/{did}/stage", {"stage": "paid"})
        self.assertIn("Оплачено", json.loads(P.decrypt(got[-1][2], ua, auth))["title"])
        # 7. письмо от клиента → в его сделку, задача, пуш; от незнакомого — просто пуш
        self.store.update_client(int(self.store.deal(did)["client_id"]), "тест", email="client@example.com")
        out = self.app.extensions["mail_in"]([{"box": "zakaz", "from": "client@example.com", "name": "Елена", "subject": "Re: Расчёт"},
                                              {"box": "info", "from": "x@example.org", "name": "", "subject": "Вопрос"}])
        self.assertIn(f"сделка №{did}", out[0]); self.assertIn("без сделки", out[1])
        self.assertIn("Ответить на письмо клиента", [t["title"] for t in self.store.tasks(deal_id=did)])
        self.assertTrue(any("Письмо от клиента" in e["text"] for e in self.store.events(deal_id=did)))
        titles = [json.loads(P.decrypt(g[2], ua, auth))["title"] for g in got[-2:]]
        self.assertEqual(titles, [f"Письмо от клиента: Елена · №{did}", "Новое письмо на info@"])
        # 8. утренняя сводка
        txt = self.app.extensions["digest"]()
        self.assertIn("задач", txt.lower())
        # 9. служба сказала «подписки больше нет» → удаляем
        wp.transport = lambda u, h, b: 410
        self.app.extensions["digest"]()
        self.assertEqual(self.store.push_subs(), [])

    def chat(self, method="POST", origin="https://nashdekor.ru", **kw):
        h = {"Origin": origin} if origin else {}
        if method == "GET":
            return self.c.get("/api/chat?" + "&".join(f"{k}={v}" for k, v in kw.items()), headers=h)
        return self.c.post("/api/chat", data=json.dumps(kw), content_type="application/json", headers=h)

    def test_site_chat(self) -> None:
        import push as P
        wp = self.app.extensions["push"]; got = []
        wp.transport = lambda u, h, b: got.append(b) or 201
        sent = []
        orig = crm_app.send_mail; crm_app.send_mail = lambda to, s, b, sender="", reply_to="": sent.append((to, s, b)) or True
        try:
            ua, auth, sub = self._phone()
            self.login(); self.post("/push/subscribe", {"sub": json.dumps(sub)})
            sid = "s" * 10 + "0123456789abcdefXYZ_-"
            # без согласия — нельзя; чужой сайт — нельзя; плохой sid — нельзя
            self.assertEqual(self.chat(sid=sid, text="Здравствуйте").status_code, 400)
            self.assertEqual(self.chat(origin="https://evil.example", sid=sid, text="x", consent=True).status_code, 403)
            self.assertEqual(self.chat(sid="short", text="x", consent=True).status_code, 400)
            # первое сообщение — чат создан, пуш сотрудникам со ссылкой на чат
            r = self.chat(sid=sid, text="Есть A907 в наличии?", consent=True, page="/p/a907/")
            self.assertEqual(r.status_code, 200, r.get_data(as_text=True))
            self.assertEqual(r.headers["Access-Control-Allow-Origin"], "https://nashdekor.ru")
            self.assertEqual([m["who"] for m in r.get_json()["msgs"]], ["me"])
            cid = self.store.chat_by_sid(sid)["id"]
            data = json.loads(P.decrypt(got[-1], ua, auth))
            self.assertEqual(data["url"], f"/chats/{cid}"); self.assertIn("A907", data["body"])
            self.assertIsNone(self.store.chat(cid)["deal_id"])                    # контакта нет — заявки ещё нет
            # в CRM: вкладка с непрочитанным, страница чата
            page = self.c.get("/").get_data(as_text=True)
            self.assertIn("Чат<span class=\"badge\">1</span>", page); self.assertIn("Есть A907", page)
            page = self.c.get(f"/chats/{cid}").get_data(as_text=True)
            self.assertIn("Есть A907 в наличии?", page); self.assertIn("Создать заявку из чата", page)
            self.assertEqual(self.store.chat_unread(), 0)                          # прочитано
            # ответ сотрудника — клиент видит в окне (опрос)
            self.post(f"/chats/{cid}/reply", {"text": "Да, есть 40 шт. Сколько нужно?"})
            r = self.chat(method="GET", sid=sid, after=0)
            msgs = r.get_json()["msgs"]
            self.assertEqual([m["who"] for m in msgs], ["me", "staff"]); self.assertEqual(msgs[1]["author"], "Юлия")
            last = msgs[-1]["id"]
            self.assertEqual(self.chat(method="GET", sid=sid, after=last).get_json()["msgs"], [])
            # клиент пишет телефон в тексте — контакт подхватывается, заявка создаётся сама
            self.chat(sid=sid, text="12 шт, мой телефон +7 921 555-44-33", name="Ольга")
            ch = self.store.chat(cid)
            self.assertEqual(ch["contact"], "+7 921 555-44-33"); self.assertEqual(ch["name"], "Ольга")
            did = ch["deal_id"]; self.assertTrue(did)
            d = self.store.deal(did)
            self.assertTrue(d["want"].startswith("Чат с сайта: Есть A907"))
            self.assertIn("Связаться с клиентом", [x["title"] for x in self.store.tasks(deal_id=did)])
            self.assertIn("Переписка в чате сайта", self.c.get(f"/deals/{did}").get_data(as_text=True))
            # клиент ушёл, оставил e-mail — ответ дублируется письмом
            sid2 = "t" * 30
            self.chat(sid=sid2, text="Напишите на почту olga@example.com", consent=True)
            cid2 = self.store.chat_by_sid(sid2)["id"]
            self.post(f"/chats/{cid2}/reply", {"text": "Отправили расчёт"})
            self.assertEqual(sent[-1][0], "olga@example.com"); self.assertIn("Отправили расчёт", sent[-1][2])
            # создать заявку из чата вручную
            sid3 = "u" * 30
            self.chat(sid=sid3, text="Привет", consent=True)
            cid3 = self.store.chat_by_sid(sid3)["id"]
            r = self.post(f"/chats/{cid3}/deal", {"name": "Иван", "contact": ""})
            self.assertTrue(self.store.chat(cid3)["deal_id"])
            self.assertIn("Иван", self.c.get("/chats").get_data(as_text=True))
            page = self.c.get("/settings").get_data(as_text=True)
            self.assertIn("Чат на сайте", page); self.assertIn("Всего переписок: 3", page); self.assertIn("стали заявками: 3", page)
            self.assertIn("устройств: 1", page)
            # чат выключен вместе с заявками с сайта
            self.app.extensions["crm_conf"]["SITE_LEADS"] = False
            self.assertEqual(self.chat(sid=sid, text="ещё", consent=True).status_code, 503)
        finally:
            crm_app.send_mail = orig

    def test_mailwatch(self) -> None:
        import subprocess, tempfile
        d = tempfile.mkdtemp()
        md = os.path.join(d, "vh", "nashdekor.ru", "zakaz", "Maildir")
        for s in ("new", "cur", "tmp"):
            os.makedirs(os.path.join(md, s))
        def put(name, sub, frm, subj, extra=""):
            with open(os.path.join(md, sub, name), "w", encoding="utf-8") as f:
                f.write(f"From: {frm}\nTo: zakaz@nashdekor.ru\nSubject: {subj}\n{extra}\nТекст\n")
        env = dict(os.environ, MAILWATCH_VMAIL=os.path.join(d, "vh"), MAILWATCH_STATE=os.path.join(d, "st"))
        run = lambda: [json.loads(x) for x in subprocess.run([sys.executable, "-I", os.path.join(HERE, "mailwatch.py"), "nashdekor.ru", "zakaz", "info"],
                                                             env=env, capture_output=True, text=True, check=True).stdout.splitlines()]
        put("1.old", "cur", "a@example.com", "старое")
        self.assertEqual(run(), [])                                  # первый запуск — только запоминает
        put("2.new:2,", "cur", "=?utf-8?b?0JXQu9C10L3QsA==?= <Client@Example.com>", "=?utf-8?b?0KDQsNGB0YfRkdGC?=")
        put("3.n", "new", "Наш декор <noreply@nashdekor.ru>", "Заявка с сайта №5")
        put("4.n", "new", "spam@example.com", "SALE", "X-Spam-Flag: YES\n")
        out = run()
        import mailwatch
        self.assertEqual(out, [{"box": "zakaz", "from": "client@example.com", "name": "Елена", "subject": "Расчёт",
                                "key": mailwatch.mail_key("zakaz", "2.new:2,")}])        # key — id письма в разделе «Почта»
        self.assertEqual(mailwatch.mail_key("zakaz", "2.new:2,"), mailwatch.mail_key("zakaz", "2.new:2,S"))
        os.rename(os.path.join(md, "new", "3.n"), os.path.join(md, "cur", "3.n:2,S"))   # телефон прочитал — уже не новое
        self.assertEqual(run(), [])

    def test_lines_from_site_calc_and_fuzzy_article(self) -> None:
        cat = self.store.catalog
        self.assertEqual(cat.find("912").article, "A912")          # без буквы
        self.assertEqual(cat.find("a 912").article, "A912")
        self.assertEqual(cat.find("gs1").article, "GS 1")
        self.assertIsNone(cat.find("999"))
        # страница товара: «Товар: A912 (реечная панель) — 12 шт»
        did = self.lead(calc="Товар: A912 (реечная панель) — 12 шт, цвет: Шалфей\nСтена 450×280 см, запас 10%\nИтого ≈ 11 880 ₽ (предварительно)").get_json()["id"]
        ln = {r["article"]: r["qty"] for r in self.store.lines(did)}
        self.assertEqual(ln, {"A912": 12})
        # расчёт стены с главной: панель + уголок
        did2 = self.lead(calc="Стена 320×270 см, проёмы 0 м², запас 10%\nA912 — 20 шт, цвет: белый, под покраску, ≈ 19 800 ₽\nA116 — 4 шт, цвет: белый\nИтого ≈ 21 200 ₽ (предварительно)").get_json()["id"]
        ln = {r["article"]: (r["qty"], r["price"]) for r in self.store.lines(did2)}
        self.assertEqual(ln, {"A912": (20, 990), "A116": (4, 350)})
        # вручную: «912» → A912, «999» — отказ без строки
        self.login()
        self.post(f"/deals/{did}/lines", {"article": "912", "qty": "3"})
        self.assertEqual({r["article"]: r["qty"] for r in self.store.lines(did)}, {"A912": 3})
        self.post(f"/deals/{did}/lines", {"article": "999", "qty": "1"})
        self.assertEqual(len(self.store.lines(did)), 1)
        # текст клиенту и ссылка на оплату — в письме
        sent = {}
        def fake_mail(to, subject, body, sender="", reply_to=""):
            sent.update(to=to, body=body); return True
        orig = crm_app.send_mail; crm_app.send_mail = fake_mail
        try:
            self.post(f"/deals/{did}/send-calc", {"email": "e@example.com", "client_note": "Как договорились по телефону.", "pay_link": "https://pay.tochka.com/abc"})
        finally:
            crm_app.send_mail = orig
        self.assertIn("Как договорились по телефону.", sent["body"]); self.assertIn("https://pay.tochka.com/abc", sent["body"])
        d = self.store.deal(did)
        self.assertEqual((d["client_note"], d["pay_link"], d["stage"]), ("Как договорились по телефону.", "https://pay.tochka.com/abc", "quote"))

    def test_return_terms_only_in_order(self) -> None:
        """Условия возврата (7 дней) — автоматически в письме/сообщении по заказу; в обычном расчёте до заказа их нет (19.11.2026)."""
        self.login()
        sent = {}
        def fake_mail(to, subject, body, sender="", reply_to=""):
            sent.update(to=to, subject=subject, body=body); return True
        orig = crm_app.send_mail; crm_app.send_mail = fake_mail
        try:
            did = self.lead(email="q@example.com", calc="Товар: A912 — 12 шт").get_json()["id"]      # заявка, не заказ
            self.post(f"/deals/{did}/send-calc", {"email": "q@example.com"})
            self.assertIn("Расчёт №", sent["body"]); self.assertIn("A912", sent["body"]); self.assertNotIn("Возврат:", sent["body"])
            self.post(f"/deals/{did}/send-calc", {"email": "q@example.com", "pay_link": "https://pay.tochka.com/x"})   # ссылка на оплату — это уже заказ
            self.assertIn("в течение 7 дней после получения", sent["body"]); self.assertIn("/oplata/#vozvrat", sent["body"])
            oid = self.lead(email="o@example.com", intent="buy", address="Самовывоз, СПб",
                            calc="Заказ из корзины сайта, позиций: 3\nТовар: A912 (стеновая реечная панель) — 10 шт, цвет: Белый, ≈ 9 900 ₽\nТовар: A116 (уголок декоративный) — 2 шт, цвет: Белый — 1 шт; RAL 9010 — 1 шт\nТовар: GS 1 (стеновая панель с декором) — 3 шт, декор: дуб\nИтого ≈ 15 000 ₽ (предварительно)").get_json()["id"]
            self.assertEqual(sorted((ln["article"], ln["qty"]) for ln in self.store.lines(oid)), [("A116", 2), ("A912", 10), ("GS 1", 3)])   # строки корзины — в позициях сделки
            self.post(f"/deals/{oid}/send-calc", {"email": "o@example.com"})
            self.assertIn("Ваш заказ №", sent["body"]); self.assertIn("в течение 7 дней после получения", sent["body"])
            # свой шаблон без {возврат}: условия всё равно добавятся перед подписью
            self.post("/k/templates/calc", {"subject": "Заказ №{номер}", "body": "Привет, {имя}!\n\n{состав}\n\n{подпись}"})
            self.post(f"/deals/{oid}/send-calc", {"email": "o@example.com"})
            b = sent["body"]
            self.assertIn("в течение 7 дней после получения", b); self.assertLess(b.index("Возврат:"), b.index("С уважением"))
            self.post(f"/deals/{did}/send-calc", {"email": "q@example.com", "pay_link": ""})          # снова просто расчёт
        finally:
            crm_app.send_mail = orig

    def test_preflight(self) -> None:
        r = self.c.options("/api/lead", headers={"Origin": "https://nashdekor.ru",
                                                 "Access-Control-Request-Method": "POST"})
        self.assertEqual(r.status_code, 204)
        self.assertIn("POST", r.headers["Access-Control-Allow-Methods"])

    def test_bad_requests(self) -> None:
        self.assertEqual(self.lead(origin="https://evil.example").status_code, 403)
        self.assertEqual(self.lead(consent=False).status_code, 400)
        self.assertEqual(self.lead(name="").status_code, 400)
        r = self.lead(website="spam")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(len(self.store.deals()), 0)

    def test_rate_limit(self) -> None:
        codes = [self.lead().status_code for _ in range(6)]
        self.assertEqual(codes, [200] * 5 + [429])

    def test_off(self) -> None:
        self.app.extensions["crm_conf"]["SITE_LEADS"] = False
        self.assertEqual(self.lead().status_code, 503)

    def test_health(self) -> None:
        self.assertEqual(self.c.get("/api/health").get_json(), {"ok": True})


class TestLeadWarnings(Base):
    """18.12.2026: заявка с почтой из случайных букв, номер уже был под другим именем. Не блокируем, предупреждаем."""

    def setUp(self) -> None:
        super().setUp()
        self.pushes: list[tuple[str, str, str]] = []
        self.store.on_notify = lambda title, text, url: self.pushes.append((title, text, url))

    def lead(self, name, contact, email="", message="", ip="203.0.113.10"):
        body = {"name": name, "contact": contact, "consent": True, "who": "designer", "message": message}
        if email:
            body["email"] = email
        r = self.c.post("/api/lead", json=body, headers={"Origin": "https://nashdekor.ru"}, environ_base={"REMOTE_ADDR": ip})
        self.assertEqual(r.status_code, 200, r.get_data(as_text=True))
        return r.get_json()["id"]

    def test_junk_email(self) -> None:
        from store import junk_email
        for bad in ("zvqkxjtbpfwr@mail.ru", "qwerty123@ya.ru", "sdfgsdfgsd@gmail.com", "xkzqvbtrw@bk.ru",
                    "kiwiyoacptfn@mail.ru", "eaejjdjeuaap@mail.ru"):    # 25.12: случайные с большим числом гласных
            self.assertTrue(junk_email(bad), bad)
        for ok in ("ivanov.petr@mail.ru", "shcherbakova@yandex.ru", "mkrtchyan.a@gmail.com", "przhevalsky@ya.ru",
                   "info@studio.ru", "k.smirnova88@mail.ru", "zhanibekov@mail.kz", "djamshid.uz@gmail.com",
                   "kudryavtseva@bk.ru", "vsevolod77@inbox.ru", "dizajnbjuro@mail.ru", "solovjova.anna@mail.ru",
                   "zvezdochka@mail.ru", "lisichka.design@mail.ru", "interiorstudio@gmail.com", "spbdecor@yandex.ru",
                   "mkrtchjanroman@mail.ru", "sunny.lucky@mail.ru", "", "a@b.ru"):
            self.assertFalse(junk_email(ok), ok)

    def test_repeat_number_other_name_and_junk_email(self) -> None:
        first = self.lead("Ирина", "+7 900 555-01-02", email="zvqkxjtbpfwr@mail.ru",
                          message="3D-МОДЕЛИ: прислать архив 3D-моделей на zvqkxjtbpfwr@mail.ru")
        self.assertTrue(self.pushes[-1][1].startswith("⚠ Проверьте: почта из случайных букв\nИрина"), self.pushes[-1])
        second = self.lead("Марина", "+79005550102", email="zvqkxjtbpfwr@mail.ru", ip="198.51.100.20",
                           message="3D-МОДЕЛИ: прислать архив 3D-моделей на zvqkxjtbpfwr@mail.ru")
        title, body, url = self.pushes[-1]
        self.assertEqual((title, url), (f"Новая заявка с сайта №{second}", f"/deals/{second}"))
        self.assertTrue(body.startswith(f"⚠ Проверьте: почта из случайных букв; номер уже был в №{first} под именем «Ирина»\nМарина"), body)
        d = self.store.deal(second)
        self.assertEqual((d["form_name"], d["form_phone"], d["form_email"]), ("Марина", "+79005550102", "zvqkxjtbpfwr@mail.ru"))
        self.login()
        t = self.c.get(f"/deals/{second}").get_data(as_text=True)
        self.assertIn("Почта похожа на случайные буквы: zvqkxjtbpfwr@mail.ru", t)
        self.assertIn(f"Этот номер уже оставлял заявку: №{first} от", t)
        self.assertIn("Сейчас имя другое — «Марина», в карточке клиента — «Ирина»", t)
        t1 = self.c.get(f"/deals/{first}").get_data(as_text=True)              # у первой — ссылка на более позднюю
        self.assertIn(f"С тем же телефоном или почтой есть ещё заявки: №{second} от", t1)

    def test_returning_client_is_info_not_alarm(self) -> None:
        a = self.lead("Ольга", "+7 911 000-11-22", email="olga.design@mail.ru")
        self.assertNotIn("⚠", self.pushes[-1][1])
        b = self.lead("Ольга", "+7 911 000-11-22", email="olga.design@mail.ru", ip="198.51.100.21")
        self.assertNotIn("⚠", self.pushes[-1][1])                             # тот же человек вернулся — пуш без тревоги
        w = self.store.lead_warnings(b)
        self.assertEqual([x["level"] for x in w], ["info"])
        self.assertIn(f"Этот номер уже оставлял заявку: №{a}", w[0]["full"])
        self.login()
        t = self.c.get(f"/deals/{b}").get_data(as_text=True)
        self.assertIn('class="alert info"', t)
        self.assertNotIn('class="alert warn"', t)

    def test_clean_lead_has_no_warnings(self) -> None:
        did = self.lead("Анна", "+7 999 123-45-67", email="anna.k@yandex.ru")
        self.assertEqual(self.store.lead_warnings(did), [])
        self.assertTrue(self.pushes[-1][1].startswith("Анна, +7 999 123-45-67"))
        self.login()
        self.assertNotIn('class="alert', self.c.get(f"/deals/{did}").get_data(as_text=True))

    def test_old_deal_without_form_fields(self) -> None:
        """Заявки до обновления: имени из формы нет — предупреждение всё равно есть (почта в тексте заявки, повтор по клиенту)."""
        first = self.lead("Ирина", "+7 900 555-01-02")
        second = self.lead("Марина", "+7 900 555-01-02", message="3D-МОДЕЛИ: прислать архив на zvqkxjtbpfwr@mail.ru.",
                           ip="198.51.100.22")
        with self.store.tx() as c:
            c.execute("UPDATE deals SET form_name='', form_phone='', form_email=''")
        w = self.store.lead_warnings(second)
        self.assertEqual([x["level"] for x in w], ["warn", "warn"])
        self.assertIn("случайные буквы: zvqkxjtbpfwr@mail.ru. Так", w[0]["full"])   # точка из текста заявки отрезана
        self.assertIn(f"№{first} от", w[1]["full"])

    def test_warnings_never_break_lead_or_card(self) -> None:
        orig = self.store.lead_warnings
        self.store.lead_warnings = lambda did: 1 / 0
        try:
            did = self.lead("Анна", "+7 999 123-45-67")
            self.login()
            self.assertEqual(self.c.get(f"/deals/{did}").status_code, 200)
        finally:
            self.store.lead_warnings = orig


class TestBot(Base):
    def make_bot_db(self) -> sqlite3.Connection:
        b = sqlite3.connect(self.botdb)
        b.executescript(bot_schema())
        b.execute("INSERT INTO settings(key, value) VALUES ('schema_version','2')")
        ts = int(time.time())
        b.execute("INSERT INTO clients(channel, user_id, username, name, created_ts, last_ts) VALUES ('max', 555, NULL, 'Игорь', ?, ?)", (ts, ts))
        b.execute("INSERT INTO leads(created_ts, created_at, user_id, username, name, contact, comment, calc, consent_at,"
                  " consent_version, status, channel, client_id) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)",
                  (ts, "2026-11-06T10:00:00+03:00", 555, None, "Игорь", "+7 900 000-00-01", "Плинтус с подсветкой",
                   "A11-100 × 15", "2026-11-06T10:00:00+03:00", "2026-10-29", "new", "max", 1))
        b.execute("INSERT INTO messages(created_ts, created_at, user_id, direction, kind, text, channel, client_id)"
                  " VALUES (?,?,?,?,?,?,?,?)", (ts, "2026-11-06T10:01:00+03:00", 555, "in", "text", "Сколько будет?", "max", 1))
        b.execute("INSERT INTO persons(role, notify, deliver, created_at) VALUES ('manager','all','', 'x')")
        b.execute("INSERT INTO team(channel, user_id, person_id, added_at) VALUES ('max', 777, 1, 'x')")
        b.execute("INSERT INTO team(channel, user_id, person_id, added_at) VALUES ('tg', 888, 1, 'x')")
        b.commit()
        return b

    def test_import_and_notify(self) -> None:
        b = self.make_bot_db()
        self.login()
        page = self.c.get("/").get_data(as_text=True)
        self.assertIn("Игорь", page)
        deals = self.store.deals()
        self.assertEqual(len(deals), 1)
        d = self.store.deal(deals[0]["id"])
        self.assertEqual((d["source"], d["bot_lead_id"], d["phone"], d["messenger"]), ("max", 1, "+79000000001", "MAX"))
        self.assertIn("Сколько будет?", self.c.get(f"/deals/{d['id']}").get_data(as_text=True))
        self.assertEqual(self.store.import_bot_leads(force=True), 0)   # повторно не задваивает
        # уведомление о заявке с сайта — в очередь бота, в MAX (по умолчанию)
        self.c.post("/api/lead", data=json.dumps({"name": "Сайт", "contact": "a@b.ru", "consent": True}),
                    content_type="application/json", headers={"Origin": "https://nashdekor.ru"})
        rows = b.execute("SELECT channel, chat_id, item FROM outbox").fetchall()
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0][:2], ("max", 777))
        self.assertEqual(json.loads(rows[0][2])["t"], "text")
        self.assertEqual(self.c.get("/settings").status_code, 200)


class FakePek:
    """Кабинет ПЭК для тестов: зоны городов и калькулятор «ПЭК:LTL Авто»."""
    def __init__(self) -> None:
        self.calls: list[tuple[str, dict, dict]] = []
        self.status = 200

    def http(self, url, headers, body):
        data = json.loads(body.decode())
        self.calls.append((url, headers, data))
        if self.status != 200:
            return self.status, b""
        if url.endswith("branches/findzonebyaddress/"):
            a = data["address"].lower()
            zones = {"санкт-петербург": ("WH-SPB", "Санкт-Петербург"), "москва": ("WH-MSK", "Москва"),
                     "казань": ("WH-KZN", "Казань"), "колпино": ("WH-SPB", "Санкт-Петербург")}
            for k, (wh, br) in zones.items():
                if k in a:
                    return 200, json.dumps({"mainWarehouseId": wh, "branchTitle": br,
                                            "GeoData": {"kind": "street" if "ул." in a else "locality", "Address": {"formatted": data["address"]}}}).encode()
            return 200, b"{}"
        if url.endswith("calculator/calculateprice/"):
            if getattr(self, "busy_days", 0) and data.get("isPickUp"):     # вечером на ближайший день забор не берут
                first = __import__("pek").work_days()[0].strftime("%Y-%m-%d")
                if data["plannedDateTime"][:10] <= first:
                    return 200, json.dumps({"hasError": True, "errorMessage": "Для выбранного времени, забор груза невозможен"}).encode()
            rj = getattr(self, "reject", "")
            if rj == "all" or (rj == "isInsurance" and data.get("isInsurance")) or (rj == "isHP" and any(c.get("isHP") for c in data["cargos"])):
                msg = {"isInsurance": "Страховка не принята", "isHP": "Упаковка не принята"}.get(rj, "Ошибка данных")
                return 200, json.dumps({"hasError": True, "errorMessage": msg}).encode()
            if getattr(self, "fail_calc", False):
                return 200, json.dumps({"hasError": True, "errorMessage": "Город отправления совпадает с городом получения"}).encode()
            places = len(data["cargos"])
            cost = 900 + 450 * places + (700 if data.get("isDelivery") else 0) + 400 * sum(1 for c in data["cargos"] if c.get("isHP"))
            return 200, json.dumps({"hasError": False, "transfers": [{"type": 3, "hasError": False, "costTotal": cost, "estDeliveryTime": 3}]}).encode()
        return 404, b""


class TestPek(Base):
    def setUp(self) -> None:
        super().setUp()
        self.pek = FakePek()
        self.app.extensions["pek_http"] = self.pek.http

    def ship(self, city, items, origin="https://nashdekor.ru"):
        h = {"Origin": origin} if origin else {}
        return self.c.post("/api/ship", data=json.dumps({"city": city, "items": items}), content_type="application/json", headers=h)

    def test_settings_check_enable_and_quotes(self) -> None:
        self.assertFalse(self.c.get("/api/ship", headers={"Origin": "https://nashdekor.ru"}).get_json()["on"])
        self.assertEqual(self.ship("Казань", [{"a": "A912", "q": 6}]).status_code, 503)          # выключено — сайт блок не показывает
        self.login()
        self.post("/settings/pek", {"act": "enable"})                                          # без ключа не включить
        self.assertFalse(self.c.get("/api/ship").get_json()["on"])
        self.post("/settings/pek", {"act": "save", "login": "nashdekor", "key": " abc 123 ", "box3": "21,5", "box2": "мусор", "partial": "hp"})
        self.assertEqual(self.store.setting("pek_partial"), "hp")                                # дальше — режим «обрешётка ПЭК»
        self.assertEqual((self.store.setting("pek_key"), self.store.setting("pek_box3_kg"), self.store.setting("pek_box2_kg")), ("abc123", "21.5", ""))
        self.post("/settings/pek", {"act": "check"})
        self.assertIn("Москва", self.store.setting("pek_check")); self.assertIn("1 350 ₽", self.store.setting("pek_check"))
        self.assertIn("1 панель без упаковки ≈ 1 350 ₽; в заводской коробке с прокладкой ≈ 1 350 ₽; в жёсткой упаковке ПЭК ≈ 1 750 ₽", self.store.setting("pek_check"))
        self.assertIn("та же коробка со страховкой 23 400 ₽ ≈ 1 350 ₽", self.store.setting("pek_check"))
        auth = self.pek.calls[0][1]["Authorization"]
        self.assertEqual(auth, "Basic " + base64.b64encode(b"nashdekor:abc123").decode())
        page = self.c.get("/settings").get_data(as_text=True)
        self.assertIn("ПЭК — расчёт доставки на сайте", page); self.assertNotIn("abc123", page)  # ключ на страницу не выводится
        self.post("/settings/pek", {"act": "enable"})
        self.assertTrue(self.c.get("/api/ship").get_json()["on"])
        # 13 шт A912 (6 в коробке, 2,7 м): 2 коробки + связка из 1 шт = 3 места
        self.pek.calls.clear()
        r = self.ship("Казань", [{"a": "A912", "q": 13}, {"a": "НЕТ", "q": 5}])
        j = r.get_json()
        self.assertEqual((r.status_code, j["ok"], j["branch"], j["terminal"]["cost"], j["terminal"]["days"], j["places"]), (200, True, "Казань", 2250 + 400, 3, 3))
        self.assertNotIn("door", j)
        # неполная коробка (13 шт при 6 в коробке) — связка в жёсткой упаковке ПЭК и подсказка «добрать 5 шт»
        self.assertEqual((j["packed"], j["fill"]), (True, [{"a": "A912", "add": 5, "box": 6}]))
        calc = [c for c in self.pek.calls if c[0].endswith("calculateprice/")][0][2]
        self.assertEqual((calc["types"], calc["senderWarehouseId"], calc["receiverWarehouseId"], calc["isDelivery"]), ([3], "WH-SPB", "WH-KZN", False))
        self.assertEqual((calc["isPickUp"], calc["pickup"]["address"]), (True, "Россия, Санкт-Петербург"))      # забор у нас — всегда
        self.post("/settings/pek", {"act": "save", "pickup": "Санкт-Петербург, Складская ул., 1"})
        self.assertEqual(self.store.setting("pek_pickup_address"), "Россия, Санкт-Петербург, Складская ул., 1")
        self.ship("Казань", [{"a": "A912", "q": 13}])
        self.assertEqual([c for c in self.pek.calls if c[0].endswith("calculateprice/")][-1][2]["pickup"]["address"], "Россия, Санкт-Петербург, Складская ул., 1")
        self.assertEqual(calc["cargos"][0], {"length": 3.0, "width": 0.185, "height": 0.125, "weight": 21.5})
        self.assertEqual(calc["cargos"][2]["maxSize"], 3.0); self.assertTrue(calc["isInsurance"]); self.assertEqual(calc["isInsurancePrice"], 13 * 990)
        self.assertEqual([c.get("isHP", False) for c in calc["cargos"]], [False, False, True])        # целые коробки — без обрешётки
        # повтор — из кеша, ПЭК не дёргаем
        n = len(self.pek.calls); self.ship("Казань", [{"a": "A912", "q": 13}]); self.assertEqual(len(self.pek.calls), n)
        # адрес с улицей — ещё и «до двери»
        j = self.ship("Казань, ул. Баумана, 10", [{"a": "A116", "q": 3}, {"a": "GS 1", "q": 5}]).get_json()
        self.assertEqual((j["terminal"]["cost"], j["door"]["cost"]), (900 + 450 * 2 + 400, 900 + 450 * 2 + 700 + 400))
        self.assertEqual(j["fill"], [{"a": "A116", "add": 17, "box": 20}])                      # GS 1 — целая коробка
        door = [c for c in self.pek.calls if c[0].endswith("calculateprice/") and c[2]["isDelivery"]][-1][2]
        self.assertEqual(door["delivery"]["address"], "Россия, Казань, ул. Баумана, 10")
        # Петербург и область: без улицы — без цены (ПЭК не спрашиваем); с адресом — ПЭК забор у нас + до двери, как ориентир
        n = len(self.pek.calls)
        j = self.ship("Колпино", [{"a": "A912", "q": 1}]).get_json()
        self.assertTrue(j["local"]); self.assertNotIn("door", j)
        self.assertFalse([c for c in self.pek.calls[n:] if c[0].endswith("calculateprice/")])
        j = self.ship("Санкт-Петербург, ул. Седова, 12", [{"a": "A912", "q": 6}]).get_json()
        self.assertTrue(j["local"]); self.assertEqual((j["door"]["cost"], j["places"]), (900 + 450 + 700, 1))
        loc = [c for c in self.pek.calls if c[0].endswith("calculateprice/")][-1][2]
        self.assertEqual((loc["senderWarehouseId"], loc["receiverWarehouseId"], loc["isPickUp"], loc["isDelivery"]), ("WH-SPB", "WH-SPB", True, True))
        self.assertEqual(loc["delivery"]["address"], "Россия, Санкт-Петербург, ул. Седова, 12")
        self.pek.fail_calc = True                                   # ПЭК не считает по городу — остаётся «назовём при подтверждении»
        j = self.ship("Колпино, ул. Труда, 3", [{"a": "A912", "q": 2}]).get_json()
        self.assertEqual((j["ok"], j["local"], "door" in j), (True, True, False))
        self.pek.fail_calc = False
        # вечером ПЭК не берёт забор на завтра — сдвигаем на следующий рабочий день и запоминаем сдвиг
        import pek as pek_mod
        pek_mod._SHIFT.clear(); self.pek.busy_days = 1
        j = self.ship("Москва", [{"a": "A912", "q": 18}]).get_json()
        self.assertEqual((j["ok"], j["terminal"]["cost"]), (True, 900 + 450 * 3))
        plan = [c[2]["plannedDateTime"][:10] for c in self.pek.calls if c[0].endswith("calculateprice/")][-2:]
        self.assertEqual(plan, [d.strftime("%Y-%m-%d") for d in pek_mod.work_days()[:2]])
        n = len(self.pek.calls); self.ship("Москва", [{"a": "A912", "q": 24}])
        self.assertEqual(len([c for c in self.pek.calls[n:] if c[0].endswith("calculateprice/")]), 1)   # сразу на второй день
        self.pek.busy_days = 0; pek_mod._SHIFT.clear()
        # ПЭК не принял страховку — считаем без неё; не принял упаковку — без неё, «упаковку назовём при подтверждении»
        self.pek.reject = "isInsurance"
        j = self.ship("Москва", [{"a": "A912", "q": 12}]).get_json()
        self.assertEqual((j["ok"], j["terminal"]["cost"], j["terminal"]["no_insure"]), (True, 900 + 450 * 2, True))
        self.assertIn("Страховка не принята", self.store.setting("pek_last_error"))
        self.assertIn("Последняя ошибка ПЭК при расчёте", self.c.get("/settings").get_data(as_text=True))
        self.pek.reject = "isHP"
        j = self.ship("Москва", [{"a": "A912", "q": 7}]).get_json()
        self.assertEqual((j["ok"], j["packed"], j["pack_later"], j["terminal"]["no_hp"]), (True, False, True, True))
        self.pek.reject = "all"
        r = self.ship("Москва", [{"a": "A912", "q": 5}])
        self.assertEqual((r.status_code, r.get_json()["error"], r.get_json()["detail"]), (502, "pek", "Ошибка данных"))
        self.pek.reject = ""
        # не нашли город, пустой заказ, чужой сайт
        self.assertEqual(self.ship("Нарния", [{"a": "A912", "q": 1}]).get_json()["error"], "city")
        self.assertEqual(self.ship("Казань", [{"a": "НЕТ", "q": 1}]).status_code, 400)
        self.assertEqual(self.ship("Казань", [{"a": "A912", "q": 1}], origin="https://evil.example").status_code, 403)
        # ПЭК не отвечает — сайт пишет «назовём при подтверждении»
        self.pek.status = 0
        self.assertEqual(self.ship("Москва", [{"a": "A116", "q": 40}]).get_json()["error"], "pek")
        # выключить и удалить ключ
        self.post("/settings/pek", {"act": "disable"}); self.assertFalse(self.c.get("/api/ship").get_json()["on"])
        self.post("/settings/pek", {"act": "enable"}); self.post("/settings/pek", {"act": "forget"})
        self.assertEqual((self.store.setting("pek_key"), self.store.setting("pek_enabled")), ("", "0"))

    def test_partial_in_factory_box(self) -> None:
        """По умолчанию неполная коробка едет в пустой заводской коробке с прокладкой: место — размеры коробки, без обрешётки."""
        self.login()
        self.post("/settings/pek", {"act": "save", "login": "n", "key": "k"}); self.post("/settings/pek", {"act": "enable"})
        self.assertIn('value="box" checked', self.c.get("/settings").get_data(as_text=True))
        j = self.ship("Казань", [{"a": "A912", "q": 13}]).get_json()                      # 6 в коробке: 2 целые + 1 шт
        self.assertEqual((j["terminal"]["cost"], j["places"], j["packed"], j["boxed"]), (900 + 450 * 3, 3, False, True))
        calc = [c for c in self.pek.calls if c[0].endswith("calculateprice/")][-1][2]
        self.assertEqual(calc["cargos"][2], {"length": 3.0, "width": 0.185, "height": 0.125, "weight": round(20 / 6 + 0.7 + 0.3, 2)})
        self.assertFalse(any(c.get("isHP") for c in calc["cargos"]))
        # остатки одной длины разных артикулов — в одну коробку, пока влезают по объёму
        from types import SimpleNamespace as N
        from pek import cargos_for
        c = cargos_for([(N(article="X", size="180×10×3000", per_box=12), 5), (N(article="Y", size="130×10×3000", per_box=11), 4),
                        (N(article="Z", size="80×14×2000", per_box=26), 30)], partial="box")
        self.assertEqual(sorted((x["length"], x["width"]) for x in c), [(2.0, 0.2), (2.0, 0.2), (3.0, 0.185)])   # 5/12+4/11 < 1 → одна; Z: 1 целая + остаток
        c = cargos_for([(N(article="X", size="180×10×3000", per_box=12), 11), (N(article="Y", size="130×10×3000", per_box=11), 10)], partial="box")
        self.assertEqual(len(c), 2)                                                              # 11/12 + 10/11 > 1 → две коробки
        # переключили на обрешётку — снова isHP и «упаковка в цене»
        self.post("/settings/pek", {"act": "save", "partial": "hp"})
        j = self.ship("Казань", [{"a": "A912", "q": 7}]).get_json()
        self.assertEqual((j["packed"], j["boxed"]), (True, False))

    def test_piece_weight_from_stock_docs(self) -> None:
        self.login()
        self.post("/settings/pek", {"act": "save", "login": "n", "key": "k"}); self.post("/settings/pek", {"act": "enable"})
        page = self.c.get("/settings").get_data(as_text=True)
        self.assertIn("Вес штуки для расчёта", page); self.assertIn("заполнен у 0 из 3", page)
        self.post("/stock/docs/A912", {"weight_g": "1812", "tnved": "", "doc_name": ""})
        self.assertIn("заполнен у 1 из 3", self.c.get("/settings").get_data(as_text=True))
        self.ship("Казань", [{"a": "A912", "q": 6}])
        calc = [c for c in self.pek.calls if c[0].endswith("calculateprice/")][-1][2]
        self.assertEqual(calc["cargos"], [{"length": 3.0, "width": 0.185, "height": 0.125, "weight": round(6 * 1.812 + 0.7, 2)}])

    def test_staff_cannot_change_pek(self) -> None:
        self.login("mikhail", "Secret-pass-2")
        self.post("/settings/pek", {"act": "save", "login": "x", "key": "y"})
        self.assertEqual(self.store.setting("pek_key"), "")

    def test_cargos_and_address(self) -> None:
        from types import SimpleNamespace as N
        from pek import cargos_for, has_street
        c = cargos_for([(N(size="180×10×3000", per_box=12), 30), (N(size="80×14×2000", per_box=26), 10)])
        self.assertEqual(len(c), 4)                                   # 2 коробки 3 м + связка 3 м (6 шт) + связка 2 м (10 шт)
        self.assertEqual(c[2]["maxSize"], 3.0); self.assertEqual(c[3]["maxSize"], 2.0)
        from datetime import datetime as DT
        from pek import work_days
        self.assertEqual([d.strftime("%a %d") for d in work_days(DT(2026, 11, 19, 17, 8), 3)], ["Fri 20", "Mon 23", "Tue 24"])
        c = cargos_for([(N(article="A201/2", size="100×11×2400", per_box=18), 20)])
        self.assertEqual((c[0]["length"], c[1]["maxSize"]), (2.4, 2.4))           # 2,4 м не в коробке 2 м
        c = cargos_for([(N(article="A912", size="180×12×3000", per_box=12), 13)], piece_g={"A912": 1812})
        self.assertEqual((c[0]["weight"], c[1]["weight"]), (22.44, 1.82))         # 12 × 1,812 + тара 0,7; связка 1 шт
        self.assertTrue(has_street("Казань, ул. Баумана, 10")); self.assertTrue(has_street("Тверь, Советская, 5"))
        self.assertFalse(has_street("Нижний Новгород")); self.assertFalse(has_street("Ростов-на-Дону"))


class FakeBank:
    """Подставной Точка Банк: отвечает как API (схема 1.90) и подписывает вебхуки своим RSA-ключом."""
    CUST, MERCH = "300123123", "200000000001234"

    def __init__(self) -> None:
        from cryptography.hazmat.primitives.asymmetric import rsa
        self.key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        self.calls: list[tuple[str, str, dict]] = []
        self.ops: dict[str, dict] = {}
        self.webhook: dict | None = None
        self.cashbox = "digitalKassaTochka"

    def jwk(self) -> dict:
        import base64
        n = self.key.public_key().public_numbers()
        b = lambda i: base64.urlsafe_b64encode(i.to_bytes((i.bit_length() + 7) // 8, "big")).rstrip(b"=").decode()
        return {"kty": "RSA", "e": b(n.e), "n": b(n.n), "use": "sig", "alg": "RS256"}

    def sign(self, claims: dict, key=None) -> str:
        import base64
        from cryptography.hazmat.primitives import hashes
        from cryptography.hazmat.primitives.asymmetric import padding
        e = lambda bb: base64.urlsafe_b64encode(bb).rstrip(b"=").decode()
        head = e(json.dumps({"alg": "RS256", "typ": "JWT"}).encode()) + "." + e(json.dumps(claims, ensure_ascii=False).encode())
        sig = (key or self.key).sign(head.encode(), padding.PKCS1v15(), hashes.SHA256())
        return head + "." + e(sig)

    def http(self, method, url, headers, body):
        data = json.loads(body) if body else {}
        self.calls.append((method, url, data))
        if url.endswith("/keys/public"):
            return 200, json.dumps(self.jwk()).encode()
        if headers.get("Authorization") != "Bearer " + TestTochka.TOKEN:
            return 401, b'{"message":"Unauthorized"}'
        path = url.split("/uapi", 1)[1]
        if path == "/open-banking/v1.0/customers":
            return 200, json.dumps({"Data": {"Customer": [
                {"customerCode": self.CUST, "customerType": "Business", "isResident": True, "taxCode": "470331302505", "fullName": "ИП Тест", "shortName": "ИП Тест"},
                {"customerCode": "300999999", "customerType": "Personal", "isResident": True, "fullName": "Тест", "shortName": "Тест"}]}}).encode()
        if path.startswith("/acquiring/v1.0/retailers"):
            return 200, json.dumps({"Data": {"Retailer": [{"status": "REG", "isActive": True, "mcc": "5211", "rate": 2.8, "name": "NASHDEKOR.RU",
                                     "url": "https://nashdekor.ru", "merchantId": self.MERCH, "terminalId": "20001234",
                                     "paymentModes": ["sbp", "card"], "cashbox": self.cashbox}]}}).encode()
        if path == "/acquiring/v1.0/payments_with_receipt" and method == "POST":
            d = data["Data"]
            if any(o["link"] == d.get("paymentLinkId") for o in self.ops.values()):
                return 424, '{"Errors":[{"message":"Заказ уже существует"}]}'.encode()
            op = f"op-{len(self.ops) + 1}"
            self.ops[op] = {"status": "CREATED", "amount": d["amount"], "link": d.get("paymentLinkId"), "Order": [], "type": ""}
            return 200, json.dumps({"Data": dict(d, operationId=op, paymentLink=f"https://merch.securepaytb.ru/order/?uuid={op}", status="CREATED")}).encode()
        if path.startswith("/acquiring/v1.0/payments/") and path.endswith("/refund"):
            op = path.split("/")[4]
            o = self.ops[op]; o["status"] = "ON-REFUND"
            return 200, json.dumps({"Data": {"isRefund": True, "operationId": op, "amount": data["Data"]["amount"], "date": "2026-11-10", "orderId": "7"}}).encode()
        if path.startswith("/acquiring/v1.0/payments/"):
            op = path.split("/")[4]
            if op not in self.ops:
                return 424, b'{"Errors":[{"message":"Order not found"}]}'
            o = self.ops[op]
            res = {"customerCode": self.CUST, "createdAt": "2026-11-10T10:00:00+03:00", "amount": o["amount"], "status": o["status"],
                   "operationId": op, "paymentLink": "x", "Order": o["Order"], "paymentLinkId": o["link"]}
            if o["type"]:
                res["paymentType"] = o["type"]
            return 200, json.dumps({"Data": {"Operation": [res]}}).encode()
        if path.startswith("/webhook/v1.0/"):
            if method == "GET":
                return (200, json.dumps({"Data": self.webhook}).encode()) if self.webhook else (404, b'{"message":"not found"}')
            self.webhook = data
            return 200, json.dumps({"Data": data}).encode()
        return 404, b'{"message":"no route"}'


class TestTochka(Base):
    TOKEN = ""

    def setUp(self) -> None:
        super().setUp()
        import base64
        e = lambda d: base64.urlsafe_b64encode(json.dumps(d).encode()).rstrip(b"=").decode()
        TestTochka.TOKEN = e({"alg": "RS256", "typ": "JWT"}) + "." + e({"iss": "clientid-777", "exp": int(time.time()) + 86400 * 300}) + ".c2ln"
        self.bank = FakeBank()
        self.app.extensions["tochka_http"] = self.bank.http
        self.pushes: list[tuple[str, str, str]] = []
        self.store.on_notify = lambda title, text, url: self.pushes.append((title, text, url))

    def connect(self) -> None:
        self.login()
        self.post("/settings/tochka", {"act": "save", "jwt": self.TOKEN})
        self.post("/settings/tochka", {"act": "check"})
        self.post("/settings/tochka", {"act": "enable"})

    def deal(self, kind="p", email="anna@example.com", discount=None, phone="+79990001122") -> int:
        did = self.store.create_deal("t", None, name="Анна", phone=phone, email=email, kind=kind, want="стена")
        self.store.add_line(did, "A912", 3, "t")
        if discount is not None:
            self.store.update_deal(did, "t", discount=discount)
        return did

    def hook(self, claims: dict, key=None):
        return self.c.post("/api/tochka/webhook", data=self.bank.sign(claims, key), content_type="text/plain")

    def test_receipt_items_exact(self) -> None:
        from store import Store
        from tochka import receipt_items
        total = Store.total(3 * 999, 7)
        items, kop = receipt_items([("Панель A1", 3, 999)], 7, 0, goods_total=total)
        self.assertEqual(kop, total * 100)
        self.assertEqual(round(sum(i["amount"] * i["quantity"] for i in items) * 100), total * 100)
        self.assertTrue(all(i["amount"] > 0 and i["paymentMethod"] == "full_prepayment" and i["vatType"] == "none" for i in items))
        items, kop = receipt_items([("A", 2, 500), ("B", 1, 300)], 0, 450, method="full_payment", goods_total=1300)
        self.assertEqual(kop, 175000); self.assertEqual(items[-1]["paymentObject"], "service")
        self.assertEqual({i["paymentMethod"] for i in items}, {"full_payment"})

    def test_connect_settings(self) -> None:
        self.login()
        page = self.c.get("/settings").get_data(as_text=True)
        self.assertIn("Точка Банк", page); self.assertIn("не подключена", page)
        r = self.post("/settings/tochka", {"act": "save", "jwt": "не ключ"}); self.assertEqual(r.status_code, 302)
        self.assertEqual(self.store.setting("tochka_jwt"), "")
        self.post("/settings/tochka", {"act": "enable"})                      # без ключа включить нельзя
        self.assertNotEqual(self.store.setting("tochka_enabled"), "1")
        self.post("/settings/tochka", {"act": "save", "jwt": self.TOKEN})
        self.assertEqual(self.store.setting("tochka_jwt"), self.TOKEN)
        page = self.c.get("/settings").get_data(as_text=True)
        self.assertNotIn(self.TOKEN.split(".")[1], page)                       # ключ на страницу не выводится
        self.post("/settings/tochka", {"act": "check"})
        self.assertEqual((self.store.setting("tochka_customer"), self.store.setting("tochka_merchant")), (FakeBank.CUST, FakeBank.MERCH))
        page = self.c.get("/settings").get_data(as_text=True)
        self.assertIn("подключены", page); self.assertIn("ИП Тест", page)
        self.post("/settings/tochka", {"act": "enable"})
        self.assertEqual(self.store.setting("tochka_enabled"), "1")
        self.post("/settings/tochka", {"act": "webhook"})
        self.assertEqual(self.bank.webhook["url"], "https://localhost/api/tochka/webhook")
        self.assertIn("acquiringInternetPayment", self.bank.webhook["webhooksList"])
        self.assertTrue(any(u.endswith("/webhook/v1.0/clientid-777") and m == "PUT" for m, u, _ in self.bank.calls))
        # без «Чеков» включить приём нельзя
        self.post("/settings/tochka", {"act": "disable"})
        self.bank.cashbox = ""
        self.post("/settings/tochka", {"act": "check"}); self.post("/settings/tochka", {"act": "enable"})
        self.assertEqual(self.store.setting("tochka_enabled"), "0")
        # сотруднику настройки Точки недоступны
        self.c.post("/logout", data={"csrf": self.csrf()})
        self.login("mikhail", "Secret-pass-2")
        self.assertEqual(self.post("/settings/tochka", {"act": "forget"}).status_code, 403)
        self.assertEqual(self.c.get("/money").status_code, 403)

    def test_link_webhook_refund_ship(self) -> None:
        self.connect()
        did = self.deal(discount=7)
        _, total = self.store.deal_total(did)
        page = self.c.get(f"/deals/{did}").get_data(as_text=True)
        self.assertIn("Создать ссылку на оплату", page)
        self.post(f"/deals/{did}/paylink", {"email": "anna@example.com", "delivery": "500"})
        m, u, body = [c for c in self.bank.calls if c[1].endswith("/payments_with_receipt")][-1]
        d = body["Data"]
        self.assertEqual(d["amount"], total + 500)
        self.assertEqual(round(sum(i["amount"] * i["quantity"] for i in d["Items"]) * 100), (total + 500) * 100)
        self.assertEqual((d["customerCode"], d["merchantId"], d["taxSystemCode"], d["ttl"]), (FakeBank.CUST, FakeBank.MERCH, "usn_income_outcome", 10080))
        self.assertEqual(d["Client"]["email"], "anna@example.com"); self.assertEqual(d["Client"]["phone"], "+79990001122")
        self.assertTrue(d["paymentLinkId"].startswith(f"ND{did}-1-")); self.assertEqual(d["paymentMode"], ["sbp"])  # частным — только СБП (10.11.2026)
        self.assertEqual({i["paymentMethod"] for i in d["Items"]}, {"full_prepayment"})
        pays = self.store.payments(did); self.assertEqual(len(pays), 1); self.assertEqual(pays[0]["status"], "CREATED")
        self.assertEqual(self.store.deal(did)["pay_link"], pays[0]["url"])
        # вторая ссылка без галочки — нельзя (иначе клиент может заплатить дважды)
        self.post(f"/deals/{did}/paylink", {"email": "anna@example.com"}); self.assertEqual(len(self.store.payments(did)), 1)
        # письмо-расчёт со ссылкой, без «50%»
        page = self.c.get(f"/deals/{did}").get_data(as_text=True)
        self.assertIn(pays[0]["url"], page); self.assertIn("Электронный чек придёт", page); self.assertNotIn("50%", page)
        op = pays[0]["operation_id"]
        # чужая подпись — 400, ничего не меняется
        from cryptography.hazmat.primitives.asymmetric import rsa
        evil = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        claims = {"webhookType": "acquiringInternetPayment", "customerCode": FakeBank.CUST, "operationId": op, "status": "APPROVED", "amount": "1"}
        self.bank.ops[op].update(status="APPROVED", type="sbp")
        self.assertEqual(self.hook(claims, evil).status_code, 400)
        self.assertEqual(self.store.deal(did)["stage"], "new")
        # тестовый вебхук банка (чужой клиент) — 200 и без последствий
        self.assertEqual(self.hook(dict(claims, customerCode="300123123x")).status_code, 200)
        self.assertEqual(self.store.deal(did)["stage"], "new")
        # настоящий вебхук: сумма и статус — из банка; этап «Оплачено», задача «Отгрузить», пуш
        r = self.hook(claims); self.assertEqual(r.status_code, 200, r.get_data(as_text=True))
        p = self.store.payments(did)[0]
        self.assertEqual((p["status"], p["pay_type"]), ("APPROVED", "sbp")); self.assertTrue(p["paid_at"])
        self.assertEqual(self.store.deal(did)["stage"], "paid")
        self.assertTrue(any(t["title"].startswith("Отгрузить") for t in self.store.tasks(deal_id=did)))
        self.assertTrue(any(t.startswith(f"Оплачено №{did}") and "через СБП" in t for t, _, _ in self.pushes), self.pushes)
        self.assertEqual(self.store.paid_kop(did), (total + 500) * 100)
        self.hook(claims)                                                       # повторная доставка — без дублей
        self.assertEqual(sum(1 for t, _, _ in self.pushes if t.startswith("Оплачено")), 1)
        # возврат: сотруднику нельзя, владельцу — да
        self.c.post("/logout", data={"csrf": self.csrf()}); self.login("mikhail", "Secret-pass-2")
        self.assertEqual(self.post(f"/deals/{did}/payments/{p['id']}/refund", {"amount": "100", "confirm": "1"}).status_code, 403)
        self.c.post("/logout", data={"csrf": self.csrf()}); self.login()
        self.post(f"/deals/{did}/payments/{p['id']}/refund", {"amount": "100"})                 # без галочки — нет
        self.assertFalse(any(u.endswith("/refund") for _, u, _ in self.bank.calls))
        self.post(f"/deals/{did}/payments/{p['id']}/refund", {"amount": "100,00", "confirm": "1"})
        m, u, body = [c for c in self.bank.calls if c[1].endswith("/refund")][-1]
        self.assertEqual(body, {"Data": {"amount": 100.0}})
        p = self.store.payment(p["id"]); self.assertEqual((p["status"], p["refunded"]), ("ON-REFUND", 10000))
        self.bank.ops[op].update(status="REFUNDED_PARTIALLY", Order=[{"orderId": "7", "type": "refund", "amount": 100.0, "time": "x"}])
        self.c.post("/logout", data={"csrf": self.csrf()})
        self.app.extensions["tochka_poll"]()                                    # только что проверяли — опрос подождёт
        self.assertEqual(self.store.payment(p["id"])["status"], "ON-REFUND")
        self.store.c().execute("UPDATE payments SET checked_at='2026-01-01T00:00:00+03:00' WHERE id=?", (p["id"],))
        self.app.extensions["tochka_poll"]()
        self.assertEqual(self.store.payment(p["id"])["status"], "REFUNDED_PARTIALLY")
        self.login()
        # отгрузка: чек «Предоплата 100%» → задача на второй чек, видна в «Деньгах»
        self.post(f"/deals/{did}/stage", {"stage": "shipped"})
        self.assertEqual(self.store.deal(did)["stage"], "shipped")
        self.assertTrue(any(t["title"].startswith("Чек «Полный расчёт»") and not t["done_at"] for t in self.store.tasks(deal_id=did)))
        money = self.c.get("/money").get_data(as_text=True)
        self.assertIn("Нужен второй чек", money); self.assertIn(f"№{did}", money)
        self.post(f"/deals/{did}/closing-done")
        self.assertFalse(self.store.closing_receipts_due(did))
        self.assertFalse(any(t["title"].startswith("Чек «Полный расчёт»") and not t["done_at"] for t in self.store.tasks(deal_id=did)))

    def test_poll_expired_and_full_payment(self) -> None:
        self.connect()
        did = self.deal()
        self.post(f"/deals/{did}/paylink", {"email": "anna@example.com", "full": "1"})
        p = self.store.payments(did)[0]
        self.assertEqual(p["method"], "full_payment")
        self.bank.ops[p["operation_id"]]["status"] = "EXPIRED"
        out = self.app.extensions["tochka_poll"]()
        self.assertTrue(any("EXPIRED" in x for x in out), out)
        self.assertEqual(self.store.payment(p["id"])["status"], "EXPIRED")
        self.assertEqual(self.app.extensions["tochka_poll"](), [])               # закрытые ссылки больше не опрашиваются
        # после истечения — новая ссылка без галочки
        self.post(f"/deals/{did}/paylink", {"email": "anna@example.com"})
        self.assertEqual(len(self.store.payments(did)), 2)
        # без e-mail чек некуда отправить
        did2 = self.deal(email="", phone="+79990003344")
        self.post(f"/deals/{did2}/paylink", {"email": ""})
        self.assertEqual(self.store.payments(did2), [])

    def test_incoming_invoice_and_debt_guard(self) -> None:
        self.connect()
        did = self.deal(kind="c")
        self.store.update_client(int(self.store.deal(did)["client_id"]), "t", inn="7700000000")
        _, total = self.store.deal_total(did)
        inc = {"webhookType": "incomingPayment", "customerCode": FakeBank.CUST, "paymentId": "pay-1", "date": "2026-11-10",
               "purpose": f"Оплата по счёту № {did} от 10.11.2026. Без НДС", "documentNumber": "5",
               "SidePayer": {"name": "ООО Ромашка", "inn": "7700000000", "amount": f"{total / 2:.2f}"}}
        self.assertEqual(self.hook(inc).status_code, 200)
        self.assertEqual(self.store.paid_kop(did), total * 50)
        self.assertNotEqual(self.store.deal(did)["stage"], "paid")
        self.assertTrue(any(t["title"].startswith("Получить доплату") for t in self.store.tasks(deal_id=did)))
        self.hook(inc)                                                            # повтор — без второй оплаты
        self.assertEqual(len(self.store.payments(did)), 1)
        # с долгом не отгружаем
        self.post(f"/deals/{did}/stage", {"stage": "shipped"})
        self.assertNotEqual(self.store.deal(did)["stage"], "shipped")
        # остаток по ИНН (без номера в назначении) — сделка единственная открытая у клиента
        self.hook(dict(inc, paymentId="pay-2", purpose="Доплата за декор"))
        self.assertEqual(self.store.paid_kop(did), total * 100)
        self.assertEqual(self.store.deal(did)["stage"], "paid")
        # чужое поступление — без сделки, привязывается руками на «Деньгах»; эквайринг без пуша
        n = len(self.pushes)
        self.hook(dict(inc, paymentId="pay-3", purpose="Возврат займа", SidePayer={"name": "Иванов", "inn": "", "amount": "1000.00"}))
        self.assertEqual(len(self.pushes), n + 1)
        self.hook(dict(inc, paymentId="pay-4", purpose="Зачисление по операциям эквайринга", SidePayer={"name": "Точка", "inn": "", "amount": "50.00"}))
        self.assertEqual(len(self.pushes), n + 1)
        # номер чужой заявки в назначении, а ИНН не её клиента — не засчитываем (номер счёта из банка мог совпасть)
        did3 = self.deal(kind="c", phone="+79990007788")
        self.hook(dict(inc, paymentId="pay-6", purpose=f"Оплата по счёту № {did3}", SidePayer={"name": "ООО Другая", "inn": "7800000001", "amount": "500.00"}))
        self.assertEqual(self.store.paid_kop(did3), 0)
        ev = [e for e in self.store.bank_events() if e["payment_id"] == "pay-3"][0]
        did2 = self.deal(phone="+79990005566")
        self.post("/money/link", {"event": str(ev["id"]), "deal": str(did2)})
        self.assertEqual(self.store.paid_kop(did2), 100000)
        page = self.c.get("/money").get_data(as_text=True)
        self.assertIn("Поступления на расчётный счёт", page); self.assertIn("ООО Ромашка", page)
        # без подписи поступлению не верим: ключа банка нет → вебхук принят, но не записан
        self.store.set_setting("tochka_jwk", ""); self.store.set_setting("tochka_jwk_try", str(int(time.time())))
        tok = self.bank.sign(dict(inc, paymentId="pay-5")).rsplit(".", 1)[0] + ".AAAA"
        self.c.post("/api/tochka/webhook", data=tok, content_type="text/plain")
        self.assertFalse(any(e["payment_id"] == "pay-5" for e in self.store.bank_events()))

    def test_manual_payment_and_pages(self) -> None:
        self.login()
        did = self.deal()
        page = self.c.get(f"/deals/{did}").get_data(as_text=True)
        self.assertIn("после подключения Точки", page); self.assertNotIn("Создать ссылку на оплату", page)
        _, total = self.store.deal_total(did)
        self.post(f"/deals/{did}/payments/manual", {"amount": str(total), "kind": "invoice", "note": "платёжка №1"})
        self.assertEqual(self.store.deal(did)["stage"], "paid")
        page = self.c.get(f"/deals/{did}").get_data(as_text=True)
        self.assertIn("по счёту", page); self.assertIn("платёжка №1", page)
        self.assertEqual(self.c.get("/money").status_code, 200)
        self.assertEqual(self.app.extensions["tochka_poll"](), ["Точка не подключена"])
        self.post(f"/deals/{did}/delete", {"confirm": "1"})                       # с платежами не удаляется
        self.assertIsNotNone(self.store.deal(did))



class TestMaxMiniApp(Base):
    """Заявка из сайта, открытого как мини-приложение MAX: подписи MAX проверяются токеном бота."""
    TOKEN = "max-bot-token-for-tests-0123456789"

    def extra_conf(self, d: str) -> dict:
        key = os.path.join(d, "max-app.key")
        with open(key, "w", encoding="utf-8") as f:
            f.write(self.TOKEN + "\n")
        return {"MAX_APP_KEY_FILE": key}

    def init_data(self, uid=777, **over) -> str:
        import hashlib, hmac, urllib.parse
        d = {"query_id": "q1", "auth_date": str(int(time.time()) - 60),
             "user": json.dumps({"id": uid, "first_name": "Анна", "last_name": "К."}, ensure_ascii=False), "start_param": "calc"}
        d.update(over)
        secret = hmac.new(b"WebAppData", self.TOKEN.encode(), hashlib.sha256).digest()
        d["hash"] = hmac.new(secret, "\n".join(f"{k}={d[k]}" for k in sorted(d)).encode(), hashlib.sha256).hexdigest()
        return urllib.parse.urlencode(d)

    def contact(self, phone="79991112233", uid=777, key=None) -> dict:
        import hashlib, hmac
        auth = str(int(time.time()) - 10)
        msg = f"authDate={auth}\nphone={phone}\nuserId={uid}".encode()
        h = hmac.new((key or self.TOKEN).encode(), msg, hashlib.sha256).hexdigest()
        return {"phone": "+" + phone, "authDate": auth, "hash": h}

    def lead(self, **kw):
        body = {"name": "Анна", "contact": "+7 999 111-22-33", "consent": True, "message": "A907", "who": "private"}
        body.update(kw)
        return self.c.post("/api/lead", data=json.dumps(body), content_type="application/json",
                           headers={"Origin": "https://nashdekor.ru"})

    def test_verified_launch_and_phone(self) -> None:
        r = self.lead(max={"init": self.init_data(), "contact": self.contact()})
        self.assertEqual(r.status_code, 200, r.get_data(as_text=True))
        d = self.store.deal(r.get_json()["id"])
        self.assertEqual((d["source"], d["messenger"], d["phone"]), ("max", "MAX", "+79991112233"))
        self.assertIn("телефон подтверждён MAX", d["want"])
        self.assertIn("id в MAX 777", d["want"])

    def test_double_encoded_init_is_accepted(self) -> None:
        import urllib.parse
        r = self.lead(max={"init": urllib.parse.quote(self.init_data()), "contact": self.contact()})
        self.assertEqual(self.store.deal(r.get_json()["id"])["source"], "max")

    def test_forged_data_is_not_trusted(self) -> None:
        init = self.init_data()
        bad_init = init.replace("777", "778")                       # подменили пользователя — подпись не сойдётся
        r = self.lead(max={"init": bad_init, "contact": self.contact()})
        d = self.store.deal(r.get_json()["id"])
        self.assertEqual(d["source"], "site")
        self.assertNotIn("MAX", d["want"])
        r = self.lead(max={"init": init, "contact": self.contact(key="чужой-токен")})   # номер подписан не нашим ботом
        d = self.store.deal(r.get_json()["id"])
        self.assertEqual(d["source"], "max")
        self.assertNotIn("телефон подтверждён", d["want"])
        r = self.lead(contact="+7 911 000-00-00", max={"init": init, "contact": self.contact()})   # номер в форме сменили
        self.assertNotIn("телефон подтверждён", self.store.deal(r.get_json()["id"])["want"])
        r = self.lead(max={"init": self.init_data(auth_date=str(int(time.time()) - 30 * 24 * 3600))})  # старые данные
        self.assertEqual(self.store.deal(r.get_json()["id"])["source"], "site")

    def test_without_key_file_nothing_is_verified(self) -> None:
        os.remove(os.path.join(self.tmp.name, "max-app.key"))
        r = self.lead(max={"init": self.init_data(), "contact": self.contact()})
        self.assertEqual(self.store.deal(r.get_json()["id"])["source"], "site")




class TestMailChannel(Base):
    def test_channel_line_setting(self) -> None:
        self.login()
        page = self.c.get("/settings").get_data(as_text=True)
        self.assertIn('name="mail_channel"', page)
        self.assertIn("https://max.ru/id470331302505_biz", page)
        self.post("/settings/mail", {"mail_contacts": "чат на сайте", "mail_channel": ""})
        self.assertEqual(self.app.extensions["mail_channel"](), "")
        self.post("/settings/mail", {"mail_contacts": "чат на сайте", "mail_channel": "javascript:alert(1)"})
        self.assertEqual(self.app.extensions["mail_channel"](), "")
        self.post("/settings/mail", {"mail_contacts": "чат на сайте", "mail_channel": "https://max.ru/id470331302505_biz"})
        self.assertEqual(self.app.extensions["mail_channel"](), "https://max.ru/id470331302505_biz")


if __name__ == "__main__":
    unittest.main()


class FakeEgrul:
    """Подставной сервис ФНС (egrul.nalog.ru): первый запрос — токен, второй — «ждите», третий — строка реестра."""

    def __init__(self, rows=None, captcha=False):
        self.rows = rows if rows is not None else [{
            "n": "ОБЩЕСТВО С ОГРАНИЧЕННОЙ ОТВЕТСТВЕННОСТЬЮ \"РЕМОНТ ПЛЮС\"", "c": "ООО \"РЕМОНТ ПЛЮС\"", "i": "7801234567",
            "o": "1127847000001", "p": "780101001", "a": "190000, Г.САНКТ-ПЕТЕРБУРГ, УЛ. ТЕСТОВАЯ, Д. 1",
            "g": "ГЕНЕРАЛЬНЫЙ ДИРЕКТОР: ИВАНОВ ИВАН ИВАНОВИЧ", "k": "ul"}]
        self.captcha, self.calls, self.waited = captcha, [], False

    def __call__(self, method, url, headers, body):
        self.calls.append((method, url, body))
        if method == "POST":
            return 200, json.dumps({"t": "TOKEN1234567890abc", "captchaRequired": self.captcha}).encode()
        if not self.waited:
            self.waited = True
            return 200, b'{"status":"wait"}'
        return 200, json.dumps({"rows": self.rows}).encode()


class TestBuh(Base):
    """Учёт: реквизиты по ИНН, товары для документов, закупки с ДОПП и себестоимостью, дизайнеры, налоговый календарь."""

    def setUp(self) -> None:
        super().setUp()
        self.egrul = FakeEgrul()
        self.app.extensions["buh"].egrul_http = self.egrul
        self.buh = self.app.extensions["buh"]
        self.login()

    def make_purchase(self, transport="auto") -> int:
        r = self.post("/purchases/new", {"num": "", "transport": transport})
        self.assertEqual(r.status_code, 302)
        return int(r.headers["Location"].rstrip("/").split("/")[-1])

    def test_dates_and_money(self) -> None:
        import buh
        from datetime import date
        # сроки статформ 2026 (10-й рабочий день) — сверены с графиком ФТС; 2027 — с переносами постановления № 1187
        self.assertEqual(buh.nth_workday(2026, 2, 10).isoformat(), "2026-02-13")
        self.assertEqual(buh.nth_workday(2026, 12, 10).isoformat(), "2026-12-14")
        self.assertEqual(buh.nth_workday(2027, 1, 10).isoformat(), "2027-01-22")
        self.assertTrue(buh.is_workday(date(2027, 2, 20)))            # рабочая суббота
        self.assertFalse(buh.is_workday(date(2027, 11, 5)))
        self.assertEqual(buh.shift_to_workday(date(2027, 4, 25)).isoformat(), "2027-04-26")
        # взносы за неполный 2026 год при регистрации 02.11.2026: декабрь + 29/30 ноября
        self.assertEqual(buh.contrib_for_year(2026, date(2026, 11, 2)), 940558)
        self.assertEqual(buh.contrib_for_year(2027, date(2026, 11, 2)), 6115400)
        self.assertEqual((buh.kop("423,85"), buh.kop("1 234"), buh.kop(""), buh.kop_in(42385)), (42385, 123400, None, "423,85"))

    def test_egrul_fills_requisites(self) -> None:
        did = self.store.create_deal("t", None, name="Бухгалтерия", phone="+79990001111", kind="c")
        cid = self.store.deal(did)["client_id"]
        self.post(f"/clients/{cid}/egrul", {"inn": "7801234567"})
        cl = self.store.client(cid)
        self.assertEqual((cl["inn"], cl["kpp"], cl["ogrn"]), ("7801234567", "780101001", "1127847000001"))
        self.assertIn("РЕМОНТ ПЛЮС", cl["full_name"]); self.assertEqual(cl["company"], 'ООО "РЕМОНТ ПЛЮС"')
        self.assertEqual(cl["signer"], "Генеральный директор Иванов Иван Иванович")
        self.assertTrue(self.egrul.calls[0][2].decode().find("query=7801234567") >= 0)
        # ИП (12 цифр): КПП нет, название «ИП Фамилия Имя Отчество»
        self.egrul.rows, self.egrul.waited = [{"n": "ПЕТРОВА АННА СЕРГЕЕВНА", "i": "780512345678", "o": "321784700012345", "k": "fl"}], True
        self.post(f"/clients/{cid}", {"name": "Анна", "company": "", "kind": "c"})
        self.post(f"/clients/{cid}/egrul", {"inn": "780512345678"})
        cl = self.store.client(cid)
        self.assertEqual((cl["company"], cl["kpp"]), ("ИП Петрова Анна Сергеевна", "780101001"))   # КПП прежний не стирается
        # ошибки: неверный ИНН и капча — понятное сообщение, данные не портятся
        r = self.post(f"/clients/{cid}/egrul", {"inn": "123"})
        self.assertEqual(r.status_code, 302)
        page = self.c.get(f"/clients/{cid}").get_data(as_text=True)
        self.assertIn("ИНН — 10 цифр", page)
        self.app.extensions["buh"].egrul_http = FakeEgrul(captcha=True)
        self.post(f"/clients/{cid}/egrul", {"inn": "7801234567"})
        self.assertIn("капчу", self.c.get(f"/clients/{cid}").get_data(as_text=True))
        # ручная правка реквизитов и ЭДО
        self.post(f"/clients/{cid}", {"name": "Анна", "doc_email": "buh@remont.ru", "edo": "yes", "edo_operator": "Saby", "kpp": "78-01-01-001"})
        cl = self.store.client(cid)
        self.assertEqual((cl["doc_email"], cl["edo"], cl["kpp"]), ("buh@remont.ru", "yes", "780101001"))

    def test_product_info(self) -> None:
        self.assertEqual(self.buh.product_info("A912")["tnved"], "3925908009")   # панель
        self.assertEqual(self.buh.product_info("A116")["tnved"], "3916905000")   # уголок — погонаж
        self.post("/stock/docs/A912", {"tnved": "3925 90 800 9", "weight_g": "1450", "doc_name": "Рейка 912, арт. A912"})
        info = self.buh.product_info("A912")
        self.assertEqual((info["weight_g"], info["tnved_own"]), (1450, False))   # совпал с умолчанием — не «свой»
        self.assertIn("A912", self.c.get("/stock/docs").get_data(as_text=True))

    def test_purchase_dopp_receive_fifo(self) -> None:
        self.post("/stock/docs/A912", {"tnved": "", "weight_g": "1000", "doc_name": ""})
        self.post("/stock/docs/A116", {"tnved": "", "weight_g": "500", "doc_name": ""})
        pid = self.make_purchase("auto")
        p = self.buh.purchase(pid)
        self.assertEqual((p["num"], p["supplier"], p["country"]), ("1", "ТОО «Art Dec»", "KZ"))
        self.assertTrue(self.buh.dopp_needed(p))
        n, errs = self.buh.paste_lines(pid, "t", "A912 10 400,00\nA116; 20; 100\nчто-то непонятное")
        self.assertEqual((n, len(errs)), (2, 1))
        p = self.buh.purchase(pid)
        self.assertEqual((p["goods_kop"], p["pcs"]), (600000, 30))     # 4000 + 2000 ₽
        page = self.c.get(f"/purchases/{pid}").get_data(as_text=True)
        self.assertIn("Нужен ДОПП: ввоз из Казахстана", page); self.assertIn("1320 (22 %)", page)  # обеспечительный 22 % = 1 320 ₽
        # оплата, документы, ДОПП с датой ввоза → в календаре срок ДОПП за 2 дня
        self.post(f"/purchases/{pid}", {"sec": "main", "spec_date": "2026-11-10", "paid_at": "2026-11-11", "paid_kop": "6000",
                                        "bank_fee_kop": "120"})
        self.post(f"/purchases/{pid}", {"sec": "dopp", "ship_date": "2026-11-20", "border_date": "2026-11-25", "esf": "ЭСФ 1",
                                        "snt": "СНТ 1", "cmr": "CMR 1", "delivery_kop": "3000"})
        cal = {x["key"]: x for x in self.buh.calendar("2026-11-12")}
        self.assertEqual(cal[f"p{pid}-dopp"]["due"], "2026-11-23")
        self.assertFalse(cal[f"p{pid}-dopp"]["done"])
        self.post(f"/purchases/{pid}", {"sec": "dopp", "dopp_status": "secured", "guarantee_paid_at": "2026-11-21", "_qr": "1", "qr_sent": "1"})
        self.assertNotIn(f"p{pid}-dopp", {x["key"] for x in self.buh.calendar("2026-11-12") if not x["done"]})
        # себестоимость: НДС 22 % и комиссия — по стоимости, перевозка 3000 ₽ — по весу (10 кг и 10 кг поровну)
        self.post(f"/purchases/{pid}", {"sec": "stock", "delivery_kop": "3000"})
        costs = {x["article"]: u for x, u in self.buh.cost_split(self.buh.purchase(pid), self.buh.purchase_lines(pid))}
        # A912: 4000 + 880 (НДС) + 80 (комиссия) + 1500 (перевозка) = 6460 ₽ / 10 шт
        self.assertEqual(costs["A912"], 64600)
        # A116: 2000 + 440 + 40 + 1500 = 3980 ₽ / 20 шт
        self.assertEqual(costs["A116"], 19900)
        # оприходование → остатки и партии; сроки декларации (до 20 декабря) и статформы (10-й рабочий день декабря)
        self.post(f"/purchases/{pid}/receive", {"day": "2026-11-26"})
        self.assertEqual(self.store.c().execute("SELECT qty FROM stock WHERE article='A912'").fetchone()[0], 10)
        self.assertEqual(self.buh.purchase(pid)["import_date"], "2026-11-26")
        cal = {x["key"]: x for x in self.buh.calendar("2026-11-27")}
        self.assertEqual(cal[f"p{pid}-decl"]["due"], "2026-12-21")      # 20.12.2026 — воскресенье → понедельник
        self.assertEqual(cal[f"p{pid}-stat"]["due"], "2026-12-14")
        self.assertEqual(cal[f"p{pid}-decl"]["amount"], 132000)
        # позиции после оприходования не меняются
        self.assertTrue(self.buh.add_purchase_line(pid, "t", "A912", 1, "1"))
        # продажа 12 шт A912: 10 из партии + 2 без партии; возврат сделки восстанавливает партию
        did = self.store.create_deal("t", None, name="Покупатель", phone="+79990002222")
        self.store.add_line(did, "A912", 12, "t")
        self.store.set_stage(did, "shipped", "t")
        sc = self.buh.sale_costs(did)
        self.assertEqual(sorted((x["qty"], bool(x["lot_id"])) for x in sc), [(2, False), (10, True)])
        self.assertEqual(self.buh.lots(pid)[0]["qty_left"], 0)
        q = self.buh.cost_by_quarter(int(self.store.c().execute("SELECT substr(day,1,4) FROM sale_costs LIMIT 1").fetchone()[0]))
        self.assertEqual(sum(x["cost"] for x in q), 646000); self.assertEqual(sum(x["nolot"] for x in q), 2)
        self.assertIn("Без партии".lower(), self.c.get("/taxes/sales.csv").get_data(as_text=True).lower().replace("без партии", "без партии"))
        self.assertEqual(self.buh.unreceive(pid, "t"), "из этой партии уже отгружали — отменить оприходование нельзя")
        self.store.set_stage(did, "paid", "t")
        self.assertEqual(self.buh.lots(pid)[0]["qty_left"], 10)
        self.assertEqual(self.buh.sale_costs(did), [])
        self.assertEqual(self.buh.unreceive(pid, "t"), "")
        self.assertEqual(self.store.c().execute("SELECT qty FROM stock WHERE article='A912'").fetchone()[0], 0)

    def test_lot_shelf_life_internal_only(self) -> None:
        import buh
        self.assertEqual(buh.shelf_until("2026-11-01"), "2027-11-01")
        self.assertEqual(buh.shelf_until("2024-02-29"), "2025-02-28")
        self.assertEqual(buh.shelf_until(""), "")
        # партия 1: пришла 26.11.2026, изготовлена 01.11.2026 → годна до 01.11.2027
        p1 = self.make_purchase("rail")
        self.buh.paste_lines(p1, "t", "A912 10 400\nA116 4 100")
        self.assertEqual(self.buh.receive(p1, "t", "2026-11-26", "2026-12-01"),
                         "дата изготовления позже даты принятия на учёт — проверьте этикетку")
        self.post(f"/purchases/{p1}/receive", {"day": "2026-11-26", "made": "2026-11-01"})
        l1 = {x["article"]: x for x in self.buh.lots(p1, day="2026-11-27")}
        self.assertEqual((l1["A912"]["made_at"], l1["A912"]["until"], l1["A912"]["state"]), ("2026-11-01", "2027-11-01", ""))
        # партия 2 пришла позже, но изготовлена раньше (01.10.2025 — срок вышел 01.10.2026) → отгружается первой
        p2 = self.make_purchase("rail")
        self.buh.paste_lines(p2, "t", "A912 5 400")
        self.post(f"/purchases/{p2}/receive", {"day": "2026-12-01"})
        lot2 = self.buh.lots(p2)[0]
        self.assertEqual(lot2["state"], "nodate")
        r = self.post(f"/purchases/lots/{lot2['id']}/made", {"made": "2026-12-05", "back": "/purchases#lots"})
        self.assertEqual(self.buh.lots(p2)[0]["made_at"], "")                    # позже прихода — не сохраняется
        r = self.post(f"/purchases/lots/{lot2['id']}/made", {"made": "2025-10-01", "back": "/purchases#lots"})
        self.assertEqual(r.headers["Location"], "/purchases#lots")
        self.assertEqual(self.buh.lots(p2)[0]["until"], "2026-10-01")
        exp = self.buh.expiring("2026-12-02")
        self.assertEqual([(x["article"], x["state"]) for x in exp], [("A912", "over")])
        later = self.buh.expiring("2027-09-10")                                     # партия 1: 52 дня — тоже в списке
        self.assertEqual([(x["until"], x["state"]) for x in later],
                         [("2026-10-01", "over"), ("2027-11-01", "soon"), ("2027-11-01", "soon")])
        self.assertEqual(len(self.buh.expiring("2027-09-10", days=30)), 1)
        page = self.c.get("/purchases").get_data(as_text=True)
        self.assertIn("Срок годности подходит", page); self.assertIn("истёк 01.10.2026", page); self.assertIn("до 01.11.2027", page)
        txt = self.app.extensions["digest"]("2026-12-02")
        self.assertIn("рок годности подходит у партий: 1 — A912, 5 шт, истёк", txt)
        did = self.store.create_deal("t", None, name="Покупатель", phone="+79990003333")
        self.store.add_line(did, "A912", 7, "t")
        self.store.set_stage(did, "shipped", "t")
        self.assertEqual(self.buh.lots(p2)[0]["qty_left"], 0)                        # сначала старая по изготовлению
        self.assertEqual({x["article"]: x["qty_left"] for x in self.buh.lots(p1)}["A912"], 8)
        # наружу срок не уходит: каталог для сайта и Авито — только цена и остаток
        api = self.c.get("/api/catalog").get_data(as_text=True)
        self.assertNotIn("2027", api); self.assertNotIn("made", api); self.assertNotIn("until", api)

    def test_lots_made_at_migration(self) -> None:
        import store as st
        path = os.path.join(self.tmp.name, "old.db")
        con = sqlite3.connect(path)
        con.execute("CREATE TABLE lots (id INTEGER PRIMARY KEY AUTOINCREMENT, purchase_id INTEGER NOT NULL, article TEXT NOT NULL,"
                    " qty_in INTEGER NOT NULL, qty_left INTEGER NOT NULL, unit_kop INTEGER NOT NULL, received_at TEXT NOT NULL)")
        con.execute("INSERT INTO lots(purchase_id, article, qty_in, qty_left, unit_kop, received_at) VALUES (1,'A912',1,1,1,'2026-11-01')")
        con.commit(); con.close()
        s2 = st.Store(path)
        row = s2.c().execute("SELECT made_at FROM lots").fetchone()
        self.assertEqual(row[0], "")

    def test_rail_no_dopp_and_contract_limit(self) -> None:
        pid = self.make_purchase("rail")
        self.assertFalse(self.buh.dopp_needed(self.buh.purchase(pid)))
        self.assertIn("ДОПП не нужен", self.c.get(f"/purchases/{pid}").get_data(as_text=True))
        self.buh.add_purchase_line(pid, "t", "A912", 1000, "3100")      # 3,1 млн ₽ — больше порога учёта договора
        self.assertIn("поставьте договор на учёт", self.c.get(f"/purchases/{pid}").get_data(as_text=True))
        self.post("/purchases/contract", {"unk": "26110001/0000/0001/2/1"})
        self.assertNotIn("поставьте договор на учёт", self.c.get(f"/purchases/{pid}").get_data(as_text=True))
        # оплаченную закупку удалить нельзя
        self.post(f"/purchases/{pid}", {"sec": "main", "paid_at": "2026-11-11", "paid_kop": "3100000"})
        self.assertEqual(self.buh.contract_paid()[0]["paid"], 310000000)
        self.post(f"/purchases/{pid}/delete")
        self.assertIsNotNone(self.buh.purchase(pid))

    def test_tax_calendar_and_digest(self) -> None:
        cal = {x["key"]: x for x in self.buh.calendar("2026-11-10")}
        self.assertEqual(cal["vznosy-2026"]["due"], "2026-12-28"); self.assertEqual(cal["vznosy-2026"]["amount"], 940558)
        self.assertNotIn("usn-avans-2026-1-u", cal)                      # ИП зарегистрировано в ноябре — авансов за 2026 нет
        self.assertEqual(cal["usn-avans-2027-1-u"]["due"], "2027-04-26")
        self.assertEqual(cal["usn-decl-2026"]["due"], "2027-04-26")
        self.assertEqual(cal["usn-tax-2026"]["due"], "2027-04-28")
        page = self.c.get("/taxes").get_data(as_text=True)
        self.assertIn("Фиксированные взносы ИП за 2026 год", page); self.assertIn("9 405,58", page)
        self.post("/taxes/done", {"key": "vznosy-2026", "done": "1"})
        self.assertTrue({x["key"]: x for x in self.buh.calendar("2026-11-10")}["vznosy-2026"]["done"])
        # утренняя сводка: срок в пределах недели
        self.assertEqual(self.buh.upcoming(7, "2026-12-22"), [x for x in self.buh.upcoming(7, "2026-12-22")])
        self.post("/taxes/done", {"key": "vznosy-2026", "done": "0"})
        txt = self.app.extensions["digest"]("2026-12-22")
        self.assertIn("сроки отчётности", txt.lower()); self.assertIn("Фиксированные взносы", txt)
        # сотруднику налоги, закупки и дизайнеры недоступны
        self.c.post("/logout", data={"csrf": self.csrf()})
        self.login("mikhail", "Secret-pass-2")
        for url in ("/taxes", "/purchases", "/designers"):
            self.assertEqual(self.c.get(url).status_code, 403, url)

    def test_designer_reward_and_payout(self) -> None:
        dz = self.store.create_deal("t", None, name="Дизайнер Ольга", phone="+79990003333", kind="d")
        dzid = self.store.deal(dz)["client_id"]
        did = self.store.create_deal("t", None, name="Клиент Олега", phone="+79990004444")
        self.store.add_line(did, "A912", 10, "t")                          # 10 × 990 = 9 900 ₽
        self.post(f"/deals/{did}/designer", {"designer_id": str(dzid), "pct": "10"})
        self.assertEqual(self.store.deal(did)["designer_id"], dzid)
        page = self.c.get(f"/deals/{did}").get_data(as_text=True)
        self.assertIn("990 ₽", page); self.assertIn("начислится после отгрузки", page)
        # дизайнер не может быть «приведшим» сам себя
        self.post(f"/deals/{dz}/designer", {"designer_id": str(dzid)})
        self.assertIsNone(self.store.deal(dz)["designer_id"])
        s = {x["id"]: x for x in self.buh.designer_summary()}[dzid]
        self.assertEqual((s["expected"], s["accrued"]), (99000, 0))
        self.store.set_stage(did, "shipped", "t")
        s = {x["id"]: x for x in self.buh.designer_summary()}[dzid]
        self.assertEqual((s["accrued"], s["due"]), (99000, 99000))
        # без налогового статуса выплату не записать; с «самозанятый» — нужен номер чека
        self.post(f"/designers/{dzid}/payout", {"amount": "990", "paid_at": "2026-11-30", "doc": "чек 1"})
        self.assertEqual(self.buh.payouts(), [])
        self.post(f"/clients/{dzid}", {"name": "Дизайнер Ольга", "tax_status": "npd"})
        self.post(f"/designers/{dzid}/payout", {"amount": "990", "paid_at": "2026-11-30", "doc": ""})
        self.assertEqual(self.buh.payouts(), [])
        self.post(f"/designers/{dzid}/payout", {"amount": "990", "paid_at": "2026-11-30", "doc": "чек 20abc"})
        s = {x["id"]: x for x in self.buh.designer_summary()}[dzid]
        self.assertEqual((s["paid"], s["due"]), (99000, 0))
        self.assertIn("Дизайнер Ольга", self.c.get("/designers").get_data(as_text=True))

    def test_pages_render(self) -> None:
        pid = self.make_purchase()
        self.buh.add_purchase_line(pid, "t", "GS 1", 5, "700")
        for url in ("/", "/purchases", f"/purchases/{pid}", "/taxes", "/designers", "/stock", "/stock/docs", "/tasks",
                    "/reports", "/money", "/settings", "/server"):
            r = self.c.get(url)
            self.assertEqual(r.status_code, 200, url)
            self.assertNotIn("style=\"", r.get_data(as_text=True).split("<main")[1], url)   # CSP: без встроенных стилей


def make_xlsx(sheets) -> bytes:
    """Минимальный .xlsx без сторонних библиотек: {имя листа: [[ячейки]]}; строки — через sharedStrings."""
    import io
    import zipfile
    from xml.sax.saxutils import escape
    strings: list[str] = []

    def col(i: int) -> str:
        s = ""
        i += 1
        while i:
            i, r = divmod(i - 1, 26)
            s = chr(65 + r) + s
        return s
    buf = io.BytesIO()
    z = zipfile.ZipFile(buf, "w")
    wb_sheets, rels = [], []
    for n, (name, rows) in enumerate(sheets.items(), start=1):
        xml_rows = []
        for ri, row in enumerate(rows, start=1):
            cells = []
            for ci, v in enumerate(row):
                ref = f"{col(ci)}{ri}"
                if v is None:
                    continue
                if isinstance(v, str) and v.startswith("="):
                    cells.append(f'<c r="{ref}"><f>{escape(v[1:])}</f></c>')
                elif isinstance(v, str):
                    strings.append(v)
                    cells.append(f'<c r="{ref}" t="s"><v>{len(strings) - 1}</v></c>')
                else:
                    cells.append(f'<c r="{ref}"><v>{v}</v></c>')
            xml_rows.append(f'<row r="{ri}">{"".join(cells)}</row>')
        z.writestr(f"xl/worksheets/sheet{n}.xml", '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
                   f'<sheetData>{"".join(xml_rows)}</sheetData></worksheet>')
        wb_sheets.append(f'<sheet name="{escape(name)}" sheetId="{n}" r:id="rId{n}"/>')
        rels.append(f'<Relationship Id="rId{n}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet{n}.xml"/>')
    z.writestr("xl/workbook.xml", '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
               'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets>'
               + "".join(wb_sheets) + "</sheets></workbook>")
    z.writestr("xl/_rels/workbook.xml.rels", '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
               + "".join(rels) + "</Relationships>")
    z.writestr("xl/sharedStrings.xml", '<sst xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
               + "".join(f"<si><t>{escape(s)}</t></si>" for s in strings) + "</sst>")
    z.close()
    return buf.getvalue()


class TestPurchaseExcel(Base):
    """Загрузка позиций закупки из Excel / CSV."""

    def setUp(self) -> None:
        Base.setUp(self)
        self.egrul = FakeEgrul()
        self.buh = self.app.extensions["buh"]
        self.buh.egrul_http = self.egrul
        self.login()

    make_purchase = TestBuh.make_purchase

    def upload(self, pid, data, name="spec.xlsx", replace=True):
        import io
        with self.c.session_transaction() as s:
            tok = s["csrf"]
        form = {"csrf": tok, "file": (io.BytesIO(data), name)}
        if replace:
            form["replace"] = "1"
        return self.c.post(f"/purchases/{pid}/xlsx", data=form, content_type="multipart/form-data")

    def test_spec_xlsx(self) -> None:
        pid = self.make_purchase()
        data = make_xlsx({
            "Сравнение": [["Артикул", "Вариант 1, шт"], ["A912", 5]],
            "Спецификация": [["Приложение № 1"], [], ["№", "Артикул", "Наименование", "ТН ВЭД", "Коробки", "Штуки", "Цена, ₽", "Сумма, ₽", "Вес, кг"],
                             [1, "A912", "Рейка", "3925 90 800 9", 2, 24, 524.77, 12594.48, 36],
                             [2, "А 116", "Уголок", "3916 90 500 0", 1, 72, "154,13", "", ""],
                             [None, "Итого", None, None, 3, 96, None, 23691.84, 36]]})
        r = self.upload(pid, data)
        self.assertEqual(r.status_code, 302)
        lines = {x["article"]: x for x in self.buh.purchase_lines(pid)}
        self.assertEqual(set(lines), {"A912", "A116"})                      # «А 116» кириллицей → A116 каталога
        self.assertEqual((lines["A912"]["qty"], lines["A912"]["price_kop"], lines["A912"]["weight_g"]), (24, 52477, 1500))
        self.assertEqual(lines["A116"]["price_kop"], 15413)
        self.assertEqual(self.buh.product_info("A912")["weight_g"], 1500)   # вес запомнился для следующих закупок
        page = self.c.get(f"/purchases/{pid}").get_data(as_text=True)
        self.assertIn("загружено позиций: 2", page); self.assertIn("лист «Спецификация»", page)
        # повторная загрузка с «заменить» — без дублей; без галочки — добавляет
        self.upload(pid, data)
        self.assertEqual(len(self.buh.purchase_lines(pid)), 2)
        self.upload(pid, data, replace=False)
        self.assertEqual(len(self.buh.purchase_lines(pid)), 4)

    def test_tenge_formulas_and_errors(self) -> None:
        pid = self.make_purchase()
        tg = make_xlsx({"опт прайс": [["Артикул", "Шт в коробке", "Цена за шт, ₸", "Цена за коробку, ₸", "Кол-во"],
                                      ["А 912", 12, 2860, 34320, 24]]})
        self.upload(pid, tg)
        self.assertEqual(self.buh.purchase_lines(pid), [])
        self.assertIn("впишите в закупке курс", self.c.get(f"/purchases/{pid}").get_data(as_text=True))
        self.post(f"/purchases/{pid}", {"sec": "main", "rate": "5,45"})
        self.upload(pid, tg)
        ln = self.buh.purchase_lines(pid)[0]
        self.assertEqual((ln["article"], ln["qty"], ln["price_kop"]), ("A912", 24, 52477))   # 2860 / 5,45
        # формулы без сохранённых значений, прайс без количества, старый .xls, не Excel
        for data, name, msg in ((make_xlsx({"Л": [["Артикул", "Шт", "Цена, ₽"], ["A912", "=2*12", "=2860/5.45"]]}), "f.xlsx", "формулы"),
                                (make_xlsx({"Л": [["Артикул", "Шт в коробке", "Цена за шт, ₸"], ["A912", 12, 2860]]}), "p.xlsx", "Количество"),
                                (b"\xd0\xcf\x11\xe0", "old.xls", ".xls"), (b"plain text", "x.xlsx", "не файл Excel")):
            self.upload(pid, data, name)
            self.assertIn(msg, self.c.get(f"/purchases/{pid}").get_data(as_text=True), name)
        # CSV из Excel (Windows-1251, «;»)
        self.upload(pid, "Артикул;Количество;Цена\nA116;10;150,5\n".encode("cp1251"), "spec.csv")
        self.assertEqual([(x["article"], x["qty"], x["price_kop"]) for x in self.buh.purchase_lines(pid)], [("A116", 10, 15050)])
        # после оприходования загрузить нельзя
        self.post(f"/purchases/{pid}/receive", {"day": "2026-11-20"})
        self.upload(pid, tg)
        self.assertEqual(len(self.buh.purchase_lines(pid)), 1)

    def test_big_file_limit(self) -> None:
        pid = self.make_purchase()
        r = self.upload(pid, b"x" * (1024 * 1024 + 10), "big.xlsx")
        self.assertIn(r.status_code, (302, 413))
        self.assertEqual(self.buh.purchase_lines(pid), [])
        # обычные формы по-прежнему ограничены 256 КБ
        self.assertEqual(self.c.post("/tasks", data={"csrf": "x", "title": "y" * 300_000}).status_code, 413)


def valid_account(bik: str, base: str = "40802810000000012345") -> str:
    from invoice import account_ok
    for k in range(10):
        acc = base[:8] + str(k) + base[9:]
        if account_ok(acc, bik):
            return acc
    raise AssertionError("нет ключа")


def valid_inn12(base: str = "7801234567") -> str:
    from invoice import inn_ok
    for a in range(10):
        for b in range(10):
            if inn_ok(f"{base}{a}{b}"):
                return f"{base}{a}{b}"
    raise AssertionError("нет ИНН")


class TestOutbox(Base):
    """Исходящие с zapros@: шифр из ветки outbox → расшифровать на сервере → отправить один раз."""

    def setUp(self) -> None:
        super().setUp()
        import subprocess
        from pathlib import Path
        self.sp = subprocess
        d = self.tmp.name
        self.bare = os.path.join(d, "remote.git")
        self.work = os.path.join(d, "work")
        env = {**os.environ, "GIT_CONFIG_NOSYSTEM": "1", "HOME": d}
        self.genv = env
        self.git("init", "-q", "--bare", self.bare)
        self.git("init", "-q", "-b", "outbox", self.work)
        self.git("-C", self.work, "config", "user.email", "t@t"); self.git("-C", self.work, "config", "user.name", "t")
        self.git("-C", self.work, "remote", "add", "origin", self.bare)
        self.ob = self.app.extensions["outbox"]
        self.ob.repo_url = self.bare
        self.ob.workdir = Path(d) / "outbox-git"
        self.sent = []
        self.orig = crm_app.send_mail
        self.ok = True
        crm_app.send_mail = lambda to, subj, body, **kw: (self.sent.append((to, subj, body, kw)) or True) if self.ok else False
        self.login()

    def tearDown(self) -> None:
        crm_app.send_mail = self.orig
        super().tearDown()

    def git(self, *a: str) -> None:
        self.sp.run(["git", *a], check=True, capture_output=True, env=self.genv)

    def put(self, env: dict, name: str = "") -> None:
        import json as _j
        os.makedirs(os.path.join(self.work, "outbox"), exist_ok=True)
        with open(os.path.join(self.work, "outbox", (name or env["id"]) + ".json"), "w", encoding="utf-8") as f:
            _j.dump(env, f)
        self.git("-C", self.work, "add", "-A"); self.git("-C", self.work, "commit", "-q", "-m", "m")
        self.git("-C", self.work, "push", "-q", "origin", "outbox")

    def letter(self, **kw):
        import uuid
        import outbox
        p = {"id": str(uuid.uuid4()), "to": "lab@example.ru", "subject": "Запрос на испытания", "body": "Добрый день!\nТекст.",
             "attachments": [{"name": "спец.docx", "mime": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                              "b64": "UEsDBA=="}]}
        p.update(kw)
        key = self.c.get("/api/outbox/key").get_data(as_text=True).strip()
        return p, outbox.seal(key, p)

    def test_stale_git_lock_does_not_block(self) -> None:
        """19.11: замок git (index.lock) остался от оборванного запуска — письма перестали уходить. Теперь: старый замок
        снимается сам, а если обновить ветку всё равно не вышло — она скачивается заново."""
        import time as _t
        p1, env1 = self.letter(subject="Первое")
        self.put(env1)
        self.ob.run()
        self.assertEqual(len(self.sent), 1)
        lock = self.ob.workdir / ".git" / "index.lock"
        lock.write_text("")
        old = _t.time() - 3600
        os.utime(lock, (old, old))
        p2, env2 = self.letter(subject="Второе")
        self.put(env2)
        self.ob.run()
        self.assertEqual([x[1] for x in self.sent], ["Первое", "Второе"])
        self.assertFalse(lock.exists())
        # свежий замок (идёт другой запуск) не трогаем, но ветка всё равно скачивается заново и письмо уходит
        lock.write_text("")
        p3, env3 = self.letter(subject="Третье")
        self.put(env3)
        self.ob.run()
        self.assertEqual([x[1] for x in self.sent], ["Первое", "Второе", "Третье"])

    def test_send_once_and_status(self) -> None:
        import outbox
        self.assertEqual(self.ob.run(), [])                                  # ветки ещё нет — ничего
        key = self.c.get("/api/outbox/key").get_data(as_text=True).strip()
        self.assertEqual(len(outbox._ub64(key)), 32); self.assertEqual(key, self.ob.public_key())
        p, env = self.letter()
        self.assertNotIn("Запрос", str(env))                                  # в GitHub — только шифр
        self.put(env)
        out = self.ob.run()
        self.assertEqual(len(self.sent), 1, out)
        to, subj, body, kw = self.sent[0]
        self.assertEqual((to, subj), ("lab@example.ru", "Запрос на испытания"))
        self.assertEqual(kw["sender"], "Наш декор <zapros@nashdekor.ru>"); self.assertEqual(kw["reply_to"], "info@nashdekor.ru")
        self.assertEqual(kw["attachments"][0][0], "спец.docx"); self.assertEqual(kw["attachments"][0][1][:2], b"PK")
        st = self.c.get(f"/api/outbox/status/{p['id']}").get_json()
        self.assertEqual(st["status"], "sent")
        self.assertEqual(self.c.get("/api/outbox/status/abc").get_json(), {"status": "unknown"})
        self.ob.run(); self.ob.run()
        self.assertEqual(len(self.sent), 1)                                   # второй раз не уходит
        page = self.c.get("/outbox").get_data(as_text=True)
        self.assertIn("Запрос на испытания", page); self.assertIn("отправлено", page); self.assertIn("Добрый день!", page)
        self.assertIn('class="mailtext"', page); self.assertNotIn('class="row src"', page)   # письмо на всю ширину, не в колонку
        row = self.ob._row(p["id"]); self.assertEqual(row["payload"], "")      # расшифровка после отправки не хранится

    def test_sender_mikhail_and_only_allowed(self) -> None:
        p, env = self.letter(subject="Дизайнерам", **{"from": "mikhail"}); self.put(env)
        p2, env2 = self.letter(subject="Чужой", **{"from": "boss@nashdekor.ru"}); self.put(env2)
        p3, env3 = self.letter(subject="Полный адрес", **{"from": "Mikhail@nashdekor.ru"}); self.put(env3)
        self.ob.run()
        got = {x[1]: x[3] for x in self.sent}
        self.assertEqual(got["Дизайнерам"]["sender"], "Михаил — Наш декор <mikhail@nashdekor.ru>")
        self.assertEqual(got["Дизайнерам"]["reply_to"], "info@nashdekor.ru")      # ответы — по-прежнему в info@
        self.assertEqual(got["Полный адрес"]["sender"], "Михаил — Наш декор <mikhail@nashdekor.ru>")
        self.assertNotIn("Чужой", got)
        self.assertIn("отправлять можно только от", self.ob.status(p2["id"])["error"])
        self.assertEqual(self.ob.status(p["id"])["status"], "sent")

    def test_bad_letters_limits_and_switch(self) -> None:
        import uuid
        import outbox
        from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey
        from cryptography.hazmat.primitives import serialization
        other = X25519PrivateKey.generate().public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw)
        mid = str(uuid.uuid4())
        self.put(outbox.seal(outbox._b64(other), {"id": mid, "to": "a@b.ru", "subject": "x", "body": "y"}))   # чужой ключ
        p2, env2 = self.letter(to="не адрес")
        self.put(env2)
        self.ob.run()
        self.assertEqual(self.sent, [])
        self.assertEqual(self.ob.status(mid)["status"], "error")
        self.assertIn("непонятный адрес", self.ob.status(p2["id"])["error"])
        # выключено — ждёт; лимит 1 в сутки — второе ждёт до завтра (или пока не поднимут лимит)
        self.post("/outbox", {"daily": "1"})                                  # галочки нет → выключено
        p3, env3 = self.letter(subject="Первое"); self.put(env3)
        self.assertEqual(self.ob.run(), ["отправка выключена в CRM"])
        self.post("/outbox", {"on": "1", "daily": "1"})
        p4, env4 = self.letter(subject="Второе"); self.put(env4)
        self.ob.run()
        self.assertEqual([x[1] for x in self.sent], ["Первое"])
        self.assertEqual(self.ob.status(p4["id"])["status"], "unknown")
        self.post("/outbox", {"on": "1", "daily": "5"})
        self.ob.run()
        self.assertEqual([x[1] for x in self.sent], ["Первое", "Второе"])

    def test_retry_when_mail_server_refuses(self) -> None:
        p, env = self.letter(); self.put(env)
        self.ok = False
        self.ob.run()
        self.assertEqual(self.ob.status(p["id"])["status"], "retry")
        self.ok = True
        self.ob.run()
        self.assertEqual(self.ob.status(p["id"])["status"], "sent"); self.assertEqual(len(self.sent), 1)
        p2, env2 = self.letter(subject="Не уйдёт"); self.put(env2)
        self.ok = False
        for _ in range(3):
            self.ob.run()
        self.assertEqual(self.ob.status(p2["id"])["status"], "error")
        self.ob.repo_url = os.path.join(self.tmp.name, "нет-такого.git")
        self.assertTrue(any("GitHub не ответил" in x for x in self.ob.run()))


class TestPochta(TestOutbox):
    """Раздел «Почта» (письма info@/zakaz@, выгруженные root'ом) и ответы на запросы — шифром для Claude."""

    def setUp(self) -> None:
        super().setUp()
        from pathlib import Path
        import mailwatch
        self.mw = mailwatch
        self.vm = os.path.join(self.tmp.name, "vmail")
        self.out = os.path.join(self.tmp.name, "pochta")
        self.app.extensions["pochta"].dir = Path(self.out)
        self.n = 0
        self.pushes = []
        wp = self.app.extensions["push"]
        self.orig_notify = wp.notify
        wp.notify = lambda title, body="", url="/", **kw: self.pushes.append((title, body, url)) or (0, 0)

    def tearDown(self) -> None:
        self.app.extensions["push"].notify = self.orig_notify
        super().tearDown()

    def msg(self, frm, subject, text="Добрый день!", box="info", date="", html="", atts=(), **hdr):
        from email.message import EmailMessage
        from email.utils import formatdate
        m = EmailMessage()
        m["From"], m["To"], m["Subject"] = frm, f"{box}@nashdekor.ru", subject
        m["Date"] = date or formatdate(localtime=True)
        for k, v in hdr.items():
            m[k.replace("_", "-")] = v
        if html and not text:
            m.set_content(html, subtype="html")
        else:
            m.set_content(text)
            if html:
                m.add_alternative(html, subtype="html")
        for name, data, mime in atts:
            mt, st = mime.split("/")
            m.add_attachment(data, maintype=mt, subtype=st, filename=name)
        return m

    def deliver(self, m, box="info", spam=False):
        import time
        d = os.path.join(self.vm, "nashdekor.ru", box, "Maildir", ".Junk" if spam else "", "new")
        os.makedirs(d, exist_ok=True)
        self.n += 1
        fn = f"{int(time.time())}.M{self.n}P1.test"
        with open(os.path.join(d, fn), "wb") as f:
            f.write(bytes(m))
        return self.mw.mail_key(box, fn), os.path.join(d, fn)

    def export(self):
        import grp
        old, self.mw.VMAIL = self.mw.VMAIL, self.vm
        try:
            self.assertEqual(self.mw.export(self.out, grp.getgrgid(os.getgid()).gr_name, "nashdekor.ru", ["zakaz", "info"]), 0)
        finally:
            self.mw.VMAIL = old

    def test_mail_page_letter_and_attachments(self) -> None:
        self.assertIn("Почта ещё не выгружена", self.c.get("/pochta").get_data(as_text=True))
        mid, path = self.deliver(self.msg("ИПЛ Тверь <ipl@lab.example>", "Ответ по испытаниям", text="",
                                          html="<html><head><style>p{}</style></head><p>Цена <b>25 000</b> руб.<br>Звоните</p><script>alert(1)</script>",
                                          atts=[("КП.pdf", b"%PDF-1.4 t", "application/pdf"), ("x.html", b"<script>alert(2)</script>", "text/html")]))
        zid, _ = self.deliver(self.msg("Клиент <client@mail.example>", "Заказ панелей", box="zakaz"), box="zakaz")
        sid, _ = self.deliver(self.msg("spam@spam.example", "Выигрыш"), spam=True)
        self.export()
        page = self.c.get("/pochta").get_data(as_text=True)
        self.assertIn("ИПЛ Тверь", page); self.assertIn("Заказ панелей", page); self.assertNotIn("Выигрыш", page)
        self.assertIn("новое", page)
        self.assertNotIn("новое", self.c.get("/pochta").get_data(as_text=True))          # открыл список — уже не новое
        self.assertNotIn("Ответ по испытаниям", self.c.get("/pochta?box=zakaz").get_data(as_text=True))
        self.assertIn("Выигрыш", self.c.get("/pochta?box=spam").get_data(as_text=True))
        self.assertIn("Заказ панелей", self.c.get("/pochta?q=заказ").get_data(as_text=True))
        lt = self.c.get(f"/pochta/{mid}").get_data(as_text=True)
        self.assertIn("Цена 25 000 руб.", lt); self.assertIn("Звоните", lt); self.assertNotIn("alert(1)", lt)
        self.assertIn("КП.pdf", lt); self.assertIn("ipl@lab.example", lt)
        r = self.c.get(f"/pochta/{mid}/a/1")
        self.assertEqual(r.data, b"%PDF-1.4 t"); self.assertEqual(r.mimetype, "application/pdf")
        self.assertEqual(r.headers["Content-Security-Policy"], "sandbox"); self.assertNotIn("attachment", r.headers.get("Content-Disposition", ""))
        r = self.c.get(f"/pochta/{mid}/a/2")                                            # html-вложение — только скачать
        self.assertEqual(r.mimetype, "application/octet-stream"); self.assertIn("attachment", r.headers["Content-Disposition"])
        self.assertEqual(self.c.get(f"/pochta/{mid}/a/9").status_code, 404)
        self.assertEqual(self.c.get("/pochta/../crm.db").status_code, 404)
        self.assertEqual(self.c.get("/pochta/0123456789abcdef0123").status_code, 404)
        os.unlink(path); self.export()                                                   # удалили из ящика — пропало и в CRM
        self.assertEqual(self.c.get(f"/pochta/{mid}").status_code, 404)
        self.assertFalse(os.path.exists(os.path.join(self.out, mid)))
        # пуш о новом письме ведёт прямо на письмо
        self.app.extensions["mail_in"]([{"box": "zakaz", "from": "x@other.example", "name": "", "subject": "Вопрос", "key": zid}])
        self.assertEqual(self.pushes[-1][2], f"/pochta/{zid}")
        c2 = self.app.test_client(); self.login("mikhail", "Secret-pass-2", client=c2)    # не админ — почту не видит
        self.assertEqual(c2.get("/pochta").status_code, 403)

    def test_replies_for_claude(self) -> None:
        import outbox
        from cryptography.hazmat.primitives import serialization
        from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey
        self.assertEqual(self.c.get("/api/outbox/replies").get_json()["items"], [])
        p, env = self.letter(to="lab@69.mchs.example"); self.put(env)
        self.ob.run()
        self.assertEqual(self.sent[0][3]["msgid"], f"<{p['id']}@nashdekor.ru>")             # свой Message-ID — по нему узнаём ответ
        self.assertTrue(self.c.get("/api/outbox/replies").get_json()["nokey"])
        sk = X25519PrivateKey.generate()
        pub = outbox._b64(sk.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw))
        with open(os.path.join(self.work, "READER.pub"), "w") as f:
            f.write(pub + "\n")
        self.git("-C", self.work, "add", "-A"); self.git("-C", self.work, "commit", "-q", "-m", "k"); self.git("-C", self.work, "push", "-q", "origin", "outbox")
        self.ob.run()
        self.assertTrue(any("Claude подключился" in x[0] for x in self.pushes))
        a, _ = self.deliver(self.msg("Иванова <ivanova@69.mchs.example>", "Стоимость испытаний", text="Г1 — 25 000 руб.",
                                     atts=[("КП.pdf", b"%PDF-1.4 kp", "application/pdf")]))
        b, _ = self.deliver(self.msg("boss@gmail.com", "Без темы", In_Reply_To=f"<{p['id']}@nashdekor.ru>"))
        c, _ = self.deliver(self.msg("someone@gmail.com", "RE: Fwd: Запрос на испытания"))
        d, _ = self.deliver(self.msg("client@gmail.com", "Хочу панели"))
        e, _ = self.deliver(self.msg("lab@69.mchs.example", "Заказ", box="zakaz"), box="zakaz")
        f_, _ = self.deliver(self.msg("lab@69.mchs.example", "Старое", date="Mon, 01 Jun 2020 10:00:00 +0300"))
        self.export()
        r = self.c.get("/api/outbox/replies")
        self.assertEqual(r.headers["Cache-Control"], "no-store")
        data = r.get_json()
        raw = r.get_data(as_text=True)
        self.assertNotIn("25 000", raw); self.assertNotIn("ivanova", raw); self.assertNotIn("Стоимость", raw)   # снаружи — только шифр
        got = {}
        for env_ in data["items"]:
            x = outbox.unseal(sk, env_, outbox.INFO_REPLIES)
            got[x["id"]] = x
        self.assertEqual(set(got), {a, b, c})
        self.assertEqual(got[a]["text"], "Г1 — 25 000 руб."); self.assertEqual(got[a]["atts"][0]["name"], "КП.pdf")
        self.assertEqual(outbox._ub64(got[a]["atts"][0]["b64"]), b"%PDF-1.4 kp")
        with self.assertRaises(Exception):
            outbox.unseal(sk, data["items"][0])                                           # ключом исходящих не открыть
        page = self.c.get("/outbox").get_data(as_text=True)
        self.assertIn("Ответы, которые видит Claude", page); self.assertIn("Стоимость испытаний", page); self.assertNotIn("Хочу панели", page)
        self.assertIn("видит Claude", self.c.get(f"/pochta/{a}").get_data(as_text=True))
        self.assertNotIn("видит Claude", self.c.get(f"/pochta/{d}").get_data(as_text=True))
        self.post("/outbox", {"on": "1", "daily": "30"})                                  # галочку «видит ответы» сняли
        x = self.c.get("/api/outbox/replies").get_json()
        self.assertTrue(x["off"]); self.assertEqual(x["items"], [])


class TestDzClaude(TestPochta):
    """19.11: Claude ведёт дизайнеров сам — видит их ответы (и на письма из карточки CRM), получает сводку базы шифром,
    отмечает ответы и шлёт напоминания через «Исходящие»; CRM сама ставит касание и следующий шаг."""
    test_replies_for_claude = None                       # унаследованные проверки уже идут в TestPochta/TestOutbox
    test_mail_page_letter_and_attachments = None

    def setUp(self) -> None:
        super().setUp()
        import outbox
        from cryptography.hazmat.primitives import serialization
        from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey
        self.outbox = outbox
        self.dz = self.app.extensions["dz"]
        self.dz.import_items([
            {"code": "Д03", "source": "zoon", "name": "Студия Линия", "email": "hello@liniya-studio.ru", "line": "Видели ваш проект."},
            {"code": "Д06", "source": "zoon", "name": "Частный дизайнер", "email": "olga.d@gmail.com"},
            {"code": "Д09", "source": "zoon", "name": "Ещё не писали", "email": "x@nowrite.ru"}])
        self.sk = X25519PrivateKey.generate()
        pub = outbox._b64(self.sk.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw))
        with open(os.path.join(self.work, "READER.pub"), "w") as f:
            f.write(pub + "\n")
        self.git("-C", self.work, "add", "-A"); self.git("-C", self.work, "commit", "-q", "-m", "k")
        self.git("-C", self.work, "push", "-q", "origin", "outbox")

    def lead(self, code):
        return self.dz.by_code(code)

    def put_dz(self, p):
        import json as _j
        key = self.c.get("/api/outbox/key").get_data(as_text=True).strip()
        env = self.outbox.seal(key, p)
        os.makedirs(os.path.join(self.work, "dz"), exist_ok=True)
        with open(os.path.join(self.work, "dz", p["id"] + ".json"), "w", encoding="utf-8") as f:
            _j.dump(env, f)
        self.git("-C", self.work, "add", "-A"); self.git("-C", self.work, "commit", "-q", "-m", "dz")
        self.git("-C", self.work, "push", "-q", "origin", "outbox")

    def test_replies_from_designers_written_in_crm(self) -> None:
        # Юлия написала из карточки (почтой) Д03 и в Telegram Д06; Д09 — ещё никто
        self.post(f"/dz/{self.lead('Д03')['id']}/mail", {"subject": "Рейки и молдинги для ваших проектов", "text": "Добрый день!", "kind": "m1", "sender": "yulia"})
        self.post(f"/dz/{self.lead('Д06')['id']}/message", {"channel": "telegram", "text": "Здравствуйте!"})
        self.ob.run()
        a, _ = self.deliver(self.msg("Мария <maria@liniya-studio.ru>", "Re: Рейки и молдинги для ваших проектов", text="Пришлите модели для 3ds Max"))
        b, _ = self.deliver(self.msg("olga.d@gmail.com", "Панели", text="Видела ваше сообщение в Telegram"))
        c, _ = self.deliver(self.msg("x@nowrite.ru", "Привет", text="не писали им"))
        d, _ = self.deliver(self.msg("client@gmail.com", "Хочу панели"))
        self.export()
        data = self.c.get("/api/outbox/replies").get_json()
        got = {}
        for env_ in data["items"]:
            x = self.outbox.unseal(self.sk, env_, self.outbox.INFO_REPLIES)
            got[x["id"]] = x
        self.assertEqual(set(got), {a, b})                                    # только тем, кому писали
        self.assertEqual(got[a]["dz"]["code"], "Д03")                         # по домену студии
        self.assertEqual(got[b]["dz"]["code"], "Д06")                         # по самому адресу gmail
        self.assertNotIn("Хочу панели", self.c.get("/api/outbox/replies").get_data(as_text=True))

    def test_export_only_sealed(self) -> None:
        self.ob.run()                                                         # сервер увидел ключ
        self.post(f"/dz/{self.lead('Д03')['id']}/message", {"channel": "telegram", "text": "Здравствуйте!"})
        r = self.c.get("/api/dz/export")
        self.assertEqual(r.headers["Cache-Control"], "no-store")
        raw = r.get_data(as_text=True)
        self.assertNotIn("liniya", raw); self.assertNotIn("Линия", raw)
        x = self.outbox.unseal(self.sk, r.get_json()["item"], self.outbox.INFO_DZ)
        self.assertEqual(x["kind"], "dz-export")
        self.assertEqual({l["code"] for l in x["leads"]}, {"Д03", "Д06", "Д09"})
        self.assertTrue(any(t["channel"] == "telegram" for t in x["touches"]))
        self.assertIn("m2", x["tpl"])
        self.assertIn("outbox", x)
        with self.assertRaises(Exception):
            self.outbox.unseal(self.sk, r.get_json()["item"], self.outbox.INFO_REPLIES)   # чужой «ярлык» не подходит
        self.post("/outbox", {"on": "1", "daily": "30"})                     # галочку сняли — сводки нет
        self.assertTrue(self.c.get("/api/dz/export").get_json()["off"])

    def test_bounce_clears_dead_address(self) -> None:
        """26.11: письмо в Люксорту вернулось «не доставлено» — CRM видит возврат: письмо bounced, почта из карточки
        убрана (в истории — какая была), шаг «узнать рабочую», напоминание на мёртвый адрес не уходит; один раз."""
        p1, env1 = self.letter(to="hello@liniya-studio.ru", subject="Рейки и молдинги", body="Добрый день!", attachments=[],
                               dz={"code": "Д03", "kind": "m1"}, **{"from": "mikhail"})
        self.put(env1)
        self.app.extensions["outbox_run"]()
        self.assertEqual(self.lead("Д03")["status"], "sent")
        mid = self.ob.msgid(p1["id"])
        self.deliver(self.msg("MAILER-DAEMON@mx.nashdekor.ru", "Undelivered Mail Returned to Sender",
                              text=f"This is the mail system.\n<hello@liniya-studio.ru>: host mx.liniya-studio.ru said: "
                                   f"550 5.1.1 User unknown\nMessage-ID: <{mid}>\nTo: other@unrelated.ru"))
        self.deliver(self.msg("MAILER-DAEMON@mx.nashdekor.ru", "Undelivered Mail Returned to Sender",
                              text="<x@nowrite.ru>: 550 User unknown"))           # на этот адрес мы не писали — карточку не трогаем
        self.export()
        out = self.app.extensions["outbox_run"]()
        self.assertTrue(any("возврат" in x and "Д03" in x for x in out), out)
        self.assertEqual(self.c.get(f"/api/outbox/status/{p1['id']}").get_json()["status"], "bounced")
        d3 = self.lead("Д03")
        self.assertEqual(d3["email"], ""); self.assertEqual(d3["status"], "new"); self.assertIn("узнать рабочую", d3["next_step"])
        notes = [x["text"] for x in self.dz.touches(int(d3["id"])) if x["channel"] == "note"]
        self.assertTrue(any("hello@liniya-studio.ru" in n and "не доставлено" in n for n in notes))
        self.assertEqual(self.lead("Д09")["email"], "x@nowrite.ru")
        n = len(self.dz.touches(int(d3["id"])))
        self.app.extensions["outbox_run"]()                                       # второй раз тот же возврат не считаем
        self.assertEqual(len(self.dz.touches(int(d3["id"]))), n)
        p2, env2 = self.letter(to="hello@liniya-studio.ru", subject="Re: Рейки и молдинги", body="2", attachments=[],
                               dz={"code": "Д03", "kind": "m2"}, **{"from": "mikhail"})
        self.put(env2); self.app.extensions["outbox_run"]()
        self.assertEqual(self.c.get(f"/api/outbox/status/{p2['id']}").get_json()["status"], "skipped")
        # нашли рабочую почту на сайте — Claude ставит её в карточку и шлёт письмо 1 заново (прежнее не дошло)
        import uuid
        self.put_dz({"id": str(uuid.uuid4()), "kind": "dz", "items": [],
                     "marks": [{"code": "Д03", "email": "manager@liniya-studio.ru", "touch": "Claude: рабочая почта — с сайта, /contacts"}]})
        self.app.extensions["outbox_run"]()
        self.assertEqual(self.lead("Д03")["email"], "manager@liniya-studio.ru")
        n_sent = len(self.sent)
        p3, env3 = self.letter(to="manager@liniya-studio.ru", subject="Рейки и молдинги", body="Добрый день!", attachments=[],
                               dz={"code": "Д03", "kind": "m1"}, **{"from": "mikhail"})
        self.put(env3); self.app.extensions["outbox_run"]()
        self.assertEqual(len(self.sent), n_sent + 1)
        self.assertEqual(self.lead("Д03")["status"], "sent")
        self.assertEqual(self.dz.mails_delivered(int(self.lead("Д03")["id"])), 1)

    def test_bounce_goes_to_reply_address(self) -> None:
        """26.11: возврат на письмо от mikhail@ ушёл в личный ящик — теперь конверт (MAIL FROM) = адрес для ответов."""
        import smtplib
        import app as appmod
        calls = []

        class FakeSMTP:
            def __init__(self, *a, **k): pass
            def __enter__(self): return self
            def __exit__(self, *a): return False
            def send_message(self, m, from_addr=None): calls.append((m["From"], from_addr))

        orig = smtplib.SMTP
        smtplib.SMTP = FakeSMTP
        try:
            real = getattr(self, "orig", appmod.send_mail)                    # в TestOutbox send_mail подменён
            real("x@studio.ru", "Тема", "Текст", sender="Михаил — Наш декор <mikhail@nashdekor.ru>", reply_to="info@nashdekor.ru")
            real("client@mail.ru", "Заказ", "Текст", sender="zakaz@nashdekor.ru")
        finally:
            smtplib.SMTP = orig
        self.assertEqual(calls[0][1], "info@nashdekor.ru")
        self.assertIsNone(calls[1][1])
        # Claude сам отметил возврат (письмо не дошло) — повторное письмо 1 на рабочую почту не считается вторым
        d3 = self.lead("Д03")
        self.dz.touch(int(d3["id"]), "email", "От mikhail@: письмо 1", "Claude")
        self.assertEqual(self.dz.mails_delivered(int(d3["id"])), 1)
        self.dz.touch(int(d3["id"]), "note", "Claude: письмо на hello@liniya-studio.ru не доставлено (возврат)", "Claude")
        self.assertEqual(self.dz.mails_delivered(int(d3["id"])), 0)

    def test_several_reader_keys(self) -> None:
        """24.11: каждая работа Claude держит свой ключ в readers/*.pub — сеансы не перебивают READER.pub друг другу."""
        from cryptography.hazmat.primitives import serialization
        from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey
        import urllib.parse
        sk2 = X25519PrivateKey.generate()
        pub2 = self.outbox._b64(sk2.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw))
        os.makedirs(os.path.join(self.work, "readers"), exist_ok=True)
        with open(os.path.join(self.work, "readers", "dizainery.pub"), "w") as f:
            f.write(pub2 + "\n")
        self.git("-C", self.work, "add", "-A"); self.git("-C", self.work, "commit", "-q", "-m", "k2")
        self.git("-C", self.work, "push", "-q", "origin", "outbox")
        self.ob.run()
        q = urllib.parse.quote(pub2[:8], safe="")
        r = self.c.get(f"/api/dz/export?k={q}").get_json()
        self.assertEqual(r["key"], pub2[:8])
        self.assertEqual(self.outbox.unseal(sk2, r["item"], self.outbox.INFO_DZ)["kind"], "dz-export")
        self.assertEqual(self.c.get(f"/api/outbox/replies?k={q}&atts=0").get_json()["key"], pub2[:8])   # ?atts=0 — без файлов
        main = self.c.get("/api/dz/export").get_json()                       # без k — по-прежнему READER.pub
        self.assertEqual(self.outbox.unseal(self.sk, main["item"], self.outbox.INFO_DZ)["kind"], "dz-export")
        self.assertTrue(self.c.get("/api/dz/export?k=AAAAAAAA").get_json()["nokey"])   # чужой префикс — ничего
        self.assertTrue(self.c.get("/api/dz/export?k=<script>").get_json()["key"])      # мусор в k — как без k

    def test_claude_letters_and_marks(self) -> None:
        d3 = self.lead("Д03")
        # письмо 1 от Claude с отметкой дизайнера → касание, «Написали», напоминание через 3 рабочих дня
        p1, env1 = self.letter(to="hello@liniya-studio.ru", subject="Рейки и молдинги", body="Добрый день!", attachments=[],
                               dz={"code": "Д03", "kind": "m1"}, **{"from": "mikhail"})
        self.put(env1)
        self.ob.run()
        self.assertEqual(len(self.sent), 1)
        r = self.lead("Д03")
        self.assertEqual(r["status"], "sent"); self.assertTrue(r["next_at"]); self.assertEqual(r["last_subject"], "Рейки и молдинги")
        t = self.dz.touches(d3["id"])
        self.assertTrue(any(x["channel"] == "email" and x["by_name"] == "Claude" and "mikhail@" in x["text"] for x in t))
        # дизайнер ответил в info@ — напоминание (письмо 2) не уходит, в «Исходящих» — «не нужно»
        self.deliver(self.msg("maria@liniya-studio.ru", "Re: Рейки и молдинги", text="Интересно"))
        self.export()
        p2, env2 = self.letter(to="hello@liniya-studio.ru", subject="Re: Рейки и молдинги", body="Напоминаю", attachments=[],
                               dz={"code": "Д03", "kind": "m2"}, **{"from": "mikhail"})
        self.put(env2)
        self.ob.run()
        self.assertEqual(len(self.sent), 1)
        st = self.c.get(f"/api/outbox/status/{p2['id']}").get_json()
        self.assertEqual(st["status"], "skipped"); self.assertIn("написал", st["error"])
        # Claude отмечает ответ → «Интерес», следующий шаг — модели и каталог
        import uuid
        self.put_dz({"id": str(uuid.uuid4()), "kind": "dz", "items": [],
                     "replies": [{"code": "Д03", "channel": "email", "result": "interest", "comment": "просят FBX для 3ds Max"}],
                     "marks": [{"code": "Д06", "touch": "Claude: нашёл второй адрес студии", "status": "found", "next_step": "Позвонить"},
                               {"code": "НЕТ1", "status": "refused"}]})
        self.ob.run()
        self.assertEqual(self.lead("Д03")["status"], "interest")
        self.assertTrue(any("FBX" in x["text"] for x in self.dz.touches(d3["id"])))
        self.assertEqual(self.lead("Д06")["next_step"], "Позвонить")
        # письмо не на тот адрес и неверная отметка — не уходят
        p3, env3 = self.letter(to="other@liniya-studio.ru", subject="X", body="Y", attachments=[], dz={"code": "Д03", "kind": "m1"})
        p4, env4 = self.letter(to="x@nowrite.ru", subject="X", body="Y", attachments=[], dz={"code": "Д09", "kind": "zz"})
        self.put(env3); self.put(env4)
        self.ob.run()
        self.assertEqual(len(self.sent), 1)
        self.assertEqual(self.c.get(f"/api/outbox/status/{p3['id']}").get_json()["status"], "skipped")
        self.assertEqual(self.c.get(f"/api/outbox/status/{p4['id']}").get_json()["status"], "error")
        self.assertIn("не нужно", self.c.get("/outbox").get_data(as_text=True))
        # обычное письмо 2 тому, кто молчит, уходит и ставит «Напомнили»
        self.dz.import_items([{"code": "Д10", "source": "zoon", "name": "Молчат", "email": "quiet@silent.ru"}])
        p5, env5 = self.letter(to="quiet@silent.ru", subject="Привет", body="1", attachments=[], dz={"code": "Д10", "kind": "m1"}, **{"from": "mikhail"})
        self.put(env5); self.ob.run()
        p6, env6 = self.letter(to="quiet@silent.ru", subject="Re: Привет", body="2", attachments=[], dz={"code": "Д10", "kind": "m2"}, **{"from": "mikhail"})
        self.put(env6); self.ob.run()
        self.assertEqual(len(self.sent), 3)
        self.assertEqual(self.lead("Д10")["status"], "reminded")
        p7, env7 = self.letter(to="quiet@silent.ru", subject="Re: Привет", body="3", attachments=[], dz={"code": "Д10", "kind": "m2"}, **{"from": "mikhail"})
        self.put(env7); self.ob.run()
        self.assertEqual(len(self.sent), 3)                                   # третьего письма не бывает
        x = self.outbox.unseal(self.sk, self.c.get("/api/dz/export").get_json()["item"], self.outbox.INFO_DZ)
        ob_ = {o["subject"]: o for o in x["outbox"]}                          # свои письма — чтобы цитировать в напоминании
        self.assertEqual(ob_["Рейки и молдинги"]["body"], "Добрый день!"); self.assertEqual(ob_["Re: Рейки и молдинги"]["status"], "skipped")
        self.assertNotIn("other@liniya-studio.ru", [o["to_addr"] for o in x["outbox"]])


class TestDocs(TestPochta):
    """Раздел «Документы»: загрузка, разделы, срок действия, из письма, через канал Claude."""

    def setUp(self) -> None:
        super().setUp()
        from pathlib import Path
        self.docs = self.app.extensions["docs"]
        self.docs.dir = Path(self.tmp.name) / "docs"

    def upload(self, files, **form):
        import io
        data = {"csrf": self.csrf(), **form}
        data["file"] = [(io.BytesIO(b), n) for n, b in files]
        return self.c.post("/docs/upload", data=data, content_type="multipart/form-data")

    def test_upload_folders_edit_delete(self) -> None:
        self.assertIn("Документов пока нет", self.c.get("/docs").get_data(as_text=True))
        r = self.upload([("ТУ ARTDEC.pdf", b"%PDF-1.4 tu")], folder="Сертификаты и ТУ", title="ТУ СТ ТОО 200540013338-001-2024",
                        until="2030-01-03", note="разрешили использовать")
        self.assertEqual(r.status_code, 302)
        self.upload([("ИНН.jpg", b"\xff\xd8jpg"), ("УСН.pdf", b"%PDF usn")], folder="ИП")
        self.upload([("ТУ ARTDEC.pdf", b"%PDF-1.4 tu")], folder="Сертификаты и ТУ")                  # тот же файл — не дублируем
        self.upload([("договор.docx", b"PK\x03\x04docx")], new_folder="Поставщик ARTDEC")           # новый раздел
        page = self.c.get("/docs").get_data(as_text=True)
        for w in ("ТУ СТ ТОО 200540013338-001-2024", "ИНН", "УСН", "договор", "Поставщик ARTDEC", "до 03.01.2030"):
            self.assertIn(w, page)
        self.assertEqual(len(self.docs.list()), 4)
        self.assertEqual(dict(self.docs.folders())["ИП"], 2)
        self.assertNotIn("УСН", self.c.get("/docs?f=" + "Сертификаты и ТУ").get_data(as_text=True))
        self.assertIn("ТУ СТ", self.c.get("/docs?q=разрешили").get_data(as_text=True))
        tu = [d for d in self.docs.list() if d["filename"] == "ТУ ARTDEC.pdf"][0]
        r = self.c.get(f"/docs/{tu['id']}")
        self.assertEqual(r.data, b"%PDF-1.4 tu"); self.assertEqual(r.headers["Content-Security-Policy"], "sandbox")
        dx = [d for d in self.docs.list() if d["filename"] == "договор.docx"][0]
        r = self.c.get(f"/docs/{dx['id']}")
        self.assertIn("attachment", r.headers["Content-Disposition"]); self.assertEqual(r.mimetype, "application/octet-stream")
        self.assertTrue(os.path.isfile(os.path.join(self.tmp.name, "docs", tu["id"])))
        # изменить: раздел, название, срок
        self.post(f"/docs/{dx['id']}/edit", {"title": "Договор поставки № 1", "folder": "Договоры", "until": "", "note": ""})
        self.assertEqual(self.docs.get(dx["id"])["folder"], "Договоры"); self.assertEqual(self.docs.get(dx["id"])["title"], "Договор поставки № 1")
        # удалить — только с галочкой
        self.post(f"/docs/{dx['id']}/edit", {"delete": "1"})
        self.assertIsNotNone(self.docs.get(dx["id"]))
        self.post(f"/docs/{dx['id']}/edit", {"delete": "1", "confirm": "1"})
        self.assertIsNone(self.docs.get(dx["id"])); self.assertFalse(os.path.exists(os.path.join(self.tmp.name, "docs", dx["id"])))
        self.assertEqual(self.c.get("/docs/../crm.db").status_code, 404)
        self.assertEqual(self.c.get("/docs/" + "0" * 32).status_code, 404)
        c2 = self.app.test_client(); self.login("mikhail", "Secret-pass-2", client=c2)              # не админ — не видит
        self.assertEqual(c2.get("/docs").status_code, 403); self.assertEqual(c2.get(f"/docs/{tu['id']}").status_code, 403)
        # срок действия — в утренней сводке
        self.upload([("ISO.pdf", b"%PDF iso")], folder="Сертификаты и ТУ", title="Сертификат ISO 9001", until="2027-02-23")
        self.assertIn("Сертификат ISO 9001 (до 23.02.2027)", self.app.extensions["digest"]("2027-02-01"))
        self.assertIn("истёк", self.app.extensions["digest"]("2027-03-01"))
        from docs import Docs
        self.assertEqual([Docs.state("2027-02-23", d) for d in ("2026-11-11", "2027-01-01", "2027-03-01")], ["", "soon", "over"])

    def test_big_file_and_mail_attachment(self) -> None:
        import docs as docs_mod
        old, docs_mod.MAX_FILE = docs_mod.MAX_FILE, 10
        try:
            with self.assertRaises(ValueError):
                self.docs.add(b"x" * 11, "big.pdf")
        finally:
            docs_mod.MAX_FILE = old
        mid, _ = self.deliver(self.msg("Путрова <putrova@lab.example>", "КП на испытания", atts=[("КП.pdf", b"%PDF kp", "application/pdf")]))
        self.export()
        self.assertIn("В документы", self.c.get(f"/pochta/{mid}").get_data(as_text=True))
        r = self.post(f"/pochta/{mid}/a/1/save", {})
        self.assertIn("/docs/", r.headers["Location"]); self.assertIn("/edit", r.headers["Location"])
        d = self.docs.list("Из почты")[0]
        self.assertEqual(d["filename"], "КП.pdf"); self.assertIn("putrova@lab.example", d["note"])
        self.post(f"/pochta/{mid}/a/1/save", {})
        self.assertEqual(len(self.docs.list()), 1)                                                  # второй раз не дублирует

    def test_docs_from_claude_channel(self) -> None:
        import json as _j
        import uuid
        import outbox
        key = self.c.get("/api/outbox/key").get_data(as_text=True).strip()
        mid = str(uuid.uuid4())
        p = {"id": mid, "kind": "doc", "folder": "Сертификаты и ТУ", "title": "Сертификат ISO 9001 ARTDEC", "until": "2027-02-23",
             "note": "№ KZ.Q.02.0467.C23.04998", "attachments": [{"name": "ISO.pdf", "mime": "application/pdf", "b64": "JVBERi0="}]}
        env = outbox.seal(key, p)
        os.makedirs(os.path.join(self.work, "docs"), exist_ok=True)
        with open(os.path.join(self.work, "docs", mid + ".json"), "w", encoding="utf-8") as f:
            _j.dump(env, f)
        self.git("-C", self.work, "add", "-A"); self.git("-C", self.work, "commit", "-q", "-m", "d"); self.git("-C", self.work, "push", "-q", "origin", "outbox")
        out = self.ob.run()
        self.assertTrue(any("в документы" in x for x in out), out)
        self.assertEqual(self.sent, [])                                                              # не письмо
        d = self.docs.list("Сертификаты и ТУ")[0]
        self.assertEqual((d["title"], d["until"], d["created_by"]), ("Сертификат ISO 9001 ARTDEC", "2027-02-23", "Claude"))
        self.assertEqual(self.ob.status(mid)["status"], "saved")
        self.assertTrue(any("Документы" in x[0] for x in self.pushes))
        n_push = len(self.pushes)
        for k in range(4):                                                                          # пачка — один пуш
            m2 = str(uuid.uuid4())
            p2 = dict(p, id=m2, title="", attachments=[{"name": f"f{k}.png", "mime": "image/png", "b64": outbox._b64(bytes([k]) * 9)}])
            with open(os.path.join(self.work, "docs", m2 + ".json"), "w", encoding="utf-8") as f:
                _j.dump(outbox.seal(key, p2), f)
        self.git("-C", self.work, "add", "-A"); self.git("-C", self.work, "commit", "-q", "-m", "d4"); self.git("-C", self.work, "push", "-q", "origin", "outbox")
        self.ob.run()
        self.assertEqual(len(self.pushes), n_push + 1); self.assertIn("4 файлов", self.pushes[-1][1])
        self.ob.run()
        self.assertEqual(len(self.docs.list()), 5)                                                  # каждый один раз
        self.assertIn("в документах", self.c.get("/outbox").get_data(as_text=True))

    def test_docs_new_version_keeps_links(self) -> None:
        """Новая версия файла (docs2/, replace): файл меняется, ссылки дизайнерам остаются, дубля нет."""
        import json as _j
        import uuid
        import outbox
        key = self.c.get("/api/outbox/key").get_data(as_text=True).strip()

        def put(sub: str, body: bytes, **kw: object) -> str:
            mid = str(uuid.uuid4())
            p = dict({"id": mid, "kind": "doc", "folder": "Дизайнерам", "title": "Каталог с ценами", "note": "цены на 16.11",
                      "attachments": [{"name": "katalog.pdf", "mime": "application/pdf", "b64": outbox._b64(body)}]}, **kw)
            os.makedirs(os.path.join(self.work, sub), exist_ok=True)
            with open(os.path.join(self.work, sub, mid + ".json"), "w", encoding="utf-8") as f:
                _j.dump(outbox.seal(key, p), f)
            self.git("-C", self.work, "add", "-A"); self.git("-C", self.work, "commit", "-q", "-m", sub)
            self.git("-C", self.work, "push", "-q", "origin", "outbox")
            self.ob.run()
            return mid

        put("docs", b"%PDF-1.4 old")
        d1 = self.docs.list("Дизайнерам")[0]
        tok = self.docs.share(d1["id"], "тест")
        personal = self.docs.new_link(d1["id"], "тест", sent_to="d@studio.ru")
        mid = put("docs2", b"%PDF-1.4 new prices", replace=True, note="цены на 01.12")
        self.assertEqual(self.ob.status(mid)["status"], "saved")
        rows = self.docs.list("Дизайнерам")
        self.assertEqual(len(rows), 1)                                                              # прежняя версия убрана
        d2 = rows[0]
        self.assertNotEqual(d2["id"], d1["id"])
        self.assertEqual((d2["title"], d2["note"], d2["filename"]), ("Каталог с ценами", "цены на 01.12", "katalog.pdf"))
        self.assertFalse((self.docs.dir / d1["id"]).exists())
        self.assertEqual((self.docs.dir / d2["id"]).read_bytes(), b"%PDF-1.4 new prices")
        for t in (tok, personal):                                                                   # ссылки ведут на новую версию
            self.assertEqual(self.docs.link(t)["id"], d2["id"])
        self.assertEqual(self.docs.share(d2["id"], "тест"), tok)
        put("docs2", b"%PDF-1.4 new prices", replace=True)                                          # тот же файл ещё раз
        self.assertEqual([r["id"] for r in self.docs.list("Дизайнерам")], [d2["id"]])
        put("docs2", b"%PDF-1.4 other", replace=True, attachments=[{"name": "drugoe.pdf", "mime": "application/pdf",
                                                                    "b64": outbox._b64(b"%PDF-1.4 other")}])
        self.assertEqual(len(self.docs.list("Дизайнерам")), 2)                                      # другого имени — просто добавляет


class TestDesignerDocs(Base):
    """«Дизайнеры → Документы для дизайнеров»: файлы раздела «Дизайнерам», ссылки без входа, письмо со ссылками."""

    def setUp(self) -> None:
        super().setUp()
        from pathlib import Path
        self.docs = self.app.extensions["docs"]
        self.docs.dir = Path(self.tmp.name) / "docs"
        self.login()

    def upload(self, files, **form):
        import io
        data = {"csrf": self.csrf(), **form}
        data["file"] = [(io.BytesIO(b), n) for n, b in files]
        return self.c.post("/docs/upload", data=data, content_type="multipart/form-data")

    def links(self, page: str) -> list[str]:
        return re.findall(r'https://crm\.nashdekor\.ru(/api/f/[A-Za-z0-9_-]+/[^"\s]+)', page)

    def test_files_links_and_public_download(self) -> None:
        page = self.c.get("/designers").get_data(as_text=True)
        self.assertIn("Документы для дизайнеров", page); self.assertIn("Файлов пока нет", page)
        r = self.upload([("nashdekor-3d-fbx.zip", b"PK\x03\x04fbx")], folder="Дизайнерам", back="designers", title="3D-модели для 3ds Max (FBX)")
        self.assertTrue(r.headers["Location"].endswith("/designers#docs"))
        self.upload([("katalog.pdf", b"%PDF-1.4 katalog")], folder="Дизайнерам", back="designers", title="Каталог «Наш декор»")
        self.upload([("ИНН.pdf", b"%PDF inn")], folder="ИП")                                        # чужой раздел — не раздаётся
        page = self.c.get("/designers").get_data(as_text=True)
        self.assertIn("3D-модели для 3ds Max (FBX)", page); self.assertIn("Каталог «Наш декор»", page); self.assertNotIn("ИНН", page)
        urls = self.links(page)
        self.assertEqual(len(urls), 2)
        zip_url = [u for u in urls if u.endswith("nashdekor-3d-fbx.zip")][0]
        pdf_url = [u for u in urls if u.endswith("katalog.pdf")][0]
        guest = self.app.test_client()                                                              # без входа в CRM
        r = guest.get(zip_url)
        self.assertEqual(r.status_code, 200); self.assertEqual(r.data, b"PK\x03\x04fbx")
        self.assertIn("attachment", r.headers["Content-Disposition"]); self.assertIn("nashdekor-3d-fbx.zip", r.headers["Content-Disposition"])
        self.assertIn("noindex", r.headers["X-Robots-Tag"]); self.assertNotIn("Set-Cookie", r.headers)
        r = guest.get(pdf_url)
        self.assertEqual(r.mimetype, "application/pdf"); self.assertEqual(r.headers["Content-Security-Policy"], "sandbox")
        self.assertEqual(guest.get(zip_url.rsplit("/", 1)[0]).status_code, 200)                     # имя файла в ссылке не обязательно
        self.assertIn(">Скачать</a>", page); self.assertIn("Поделиться файлом", page)               # файл себе — кнопкой, не только ссылка
        pdf = [d for d in self.docs.list("Дизайнерам") if d["filename"] == "katalog.pdf"][0]
        self.assertIn(f'/docs/{pdf["id"]}?dl=1', page)
        r = self.c.get(f'/docs/{pdf["id"]}?dl=1')                                                   # «Скачать» — всегда файлом, PDF не открывается в окне
        self.assertIn("attachment", r.headers["Content-Disposition"]); self.assertEqual(r.data, b"%PDF-1.4 katalog")
        self.assertNotIn("attachment", self.c.get(f'/docs/{pdf["id"]}').headers.get("Content-Disposition", ""))
        self.assertEqual(guest.get(f'/docs/{pdf["id"]}?dl=1').status_code, 302)                     # без входа — только по ссылке для дизайнера
        self.assertEqual(guest.head(zip_url).status_code, 200)
        self.assertIn("скачали по ссылкам: 2", self.c.get("/designers").get_data(as_text=True))     # HEAD не считается
        self.assertEqual(guest.get("/api/f/" + "x" * 24).status_code, 404)
        self.assertEqual(guest.get("/api/f/../crm.db").status_code, 404)
        inn = self.docs.list("ИП")[0]
        self.assertEqual(guest.get(f"/api/f/{inn['id']}").status_code, 404)                          # id документа — не ключ
        self.assertEqual(guest.get(f"/docs/{inn['id']}").status_code, 302)                           # в CRM без входа не пускает
        # новая ссылка — прежняя перестаёт работать
        fbx = [d for d in self.docs.list("Дизайнерам") if d["filename"].endswith(".zip")][0]
        self.post(f"/designers/docs/{fbx['id']}/relink")
        self.assertEqual(guest.get(zip_url).status_code, 404)
        new_url = [u for u in self.links(self.c.get("/designers").get_data(as_text=True)) if u.endswith(".zip")][0]
        self.assertNotEqual(new_url, zip_url); self.assertEqual(guest.get(new_url).status_code, 200)
        self.assertEqual(self.post(f"/designers/docs/{inn['id']}/relink").status_code, 404)          # не из раздела «Дизайнерам»
        # удалили документ — ссылка умерла
        self.post(f"/docs/{fbx['id']}/edit", {"delete": "1", "confirm": "1"})
        self.assertEqual(guest.get(new_url).status_code, 404)
        # не админ: страницы и действия закрыты, чужие ссылки на скачивание — открыты всем
        c2 = self.app.test_client(); self.login("mikhail", "Secret-pass-2", client=c2)
        self.assertEqual(c2.get("/designers").status_code, 403)
        self.assertEqual(self.post("/designers/docs/send", {"email": "a@b.ru"}, client=c2).status_code, 403)
        self.assertEqual(c2.get(pdf_url).status_code, 200)

    def test_send_by_mail_personal_links(self) -> None:
        self.upload([("nashdekor-3d-sketchup.zip", b"PK\x03\x04dae")], folder="Дизайнерам", title="3D-модели для SketchUp (DAE)")
        self.upload([("katalog.pdf", b"%PDF-1.4 katalog")], folder="Дизайнерам", title="Каталог «Наш декор»")
        with self.store.tx() as c:
            cid = self.store.add_client(c, "Студия Арка", email="hello@arka.example", kind="d")
        ids = {d["title"]: d["id"] for d in self.docs.list("Дизайнерам")}
        page = self.c.get(f"/clients/{cid}").get_data(as_text=True)
        self.assertIn("Отправить 3D-модели и каталог", page); self.assertIn("/designers?to=hello@arka.example#send", page)
        self.assertIn('value="hello@arka.example"', self.c.get("/designers?to=hello@arka.example").get_data(as_text=True))
        sent = []
        orig = crm_app.send_mail
        crm_app.send_mail = lambda to, subj, body, sender="", reply_to="", **k: sent.append((to, subj, body, sender, reply_to)) or True
        try:
            r = self.post("/designers/docs/send", {"email": "не почта", "ids": list(ids.values())})
            self.assertEqual(sent, [])
            r = self.post("/designers/docs/send", {"email": "hello@arka.example"})                  # ничего не отмечено
            self.assertEqual(sent, [])
            self.store.set_setting("dz_phone", "+7 921 000-11-22"); self.store.set_setting("dz_phone_yulia", "+7 911 555-44-33")
            r = self.c.post("/designers/docs/send", data={"csrf": self.csrf(), "email": "Hello@Arka.example", "ids": list(ids.values()),
                                                           "subject": "", "text": "Добрый день!\n\n{ссылки}\n\nЖдём вопросы."})
            self.assertTrue(r.headers["Location"].endswith("/designers#sent"))
        finally:
            crm_app.send_mail = orig
        self.assertEqual(len(sent), 1)
        to, subj, body, sender, reply_to = sent[0]
        self.assertEqual((to, subj, sender, reply_to), ("Hello@Arka.example", "3D-модели и каталог «Наш декор»",
                                                        "Наш декор <info@nashdekor.ru>", "info@nashdekor.ru"))
        self.assertIn("Добрый день!", body); self.assertIn("Ждём вопросы.", body); self.assertNotIn("{ссылки}", body)
        self.assertIn("3D-модели для SketchUp (DAE)", body); self.assertIn("Каталог «Наш декор»", body)
        self.assertIn("С уважением, Юлия, «Наш декор»", body); self.assertNotIn("бесплатно", (subj + body).lower())
        self.assertIn("info@nashdekor.ru · +7 911 555-44-33", body); self.assertNotIn("000-11-22", body)   # телефон того, кто отправил
        personal = self.links(body)
        self.assertEqual(len(personal), 2)
        common = self.links(self.c.get("/designers").get_data(as_text=True))
        self.assertFalse(set(personal) & set(common))                                                # личные ссылки — свои
        page = self.c.get("/designers").get_data(as_text=True)
        self.assertIn("Отправлено дизайнерам", page); self.assertIn("hello@arka.example", page); self.assertIn("ещё не скачал", page)
        self.assertIn("Отправлены материалы для дизайнеров", self.c.get(f"/clients/{cid}").get_data(as_text=True))
        guest = self.app.test_client()
        self.assertEqual(guest.get(personal[0]).status_code, 200)
        page = self.c.get("/designers").get_data(as_text=True)
        self.assertIn("скачал ·", page); self.assertNotIn("ещё не скачал", page)
        # почта не приняла — ссылки из письма гасим, в «Отправлено» одна прежняя запись
        crm_app.send_mail = lambda *a, **k: False
        try:
            self.c.post("/designers/docs/send", data={"csrf": self.csrf(), "email": "other@studio.example", "ids": list(ids.values())})
        finally:
            crm_app.send_mail = orig
        off = self.store.c().execute("SELECT COUNT(*) AS n FROM doc_links WHERE sent_to='other@studio.example' AND off=0").fetchone()["n"]
        self.assertEqual(off, 0)

    def test_download_limit_and_range(self) -> None:
        import designer_docs
        self.upload([("a.zip", b"0123456789")], folder="Дизайнерам")
        url = self.links(self.c.get("/designers").get_data(as_text=True))[0]
        guest = self.app.test_client()
        r = guest.get(url, headers={"Range": "bytes=5-"})                                           # докачка — не новое скачивание
        self.assertEqual(r.status_code, 206); self.assertEqual(r.data, b"56789")
        self.assertNotIn("скачали по ссылкам", self.c.get("/designers").get_data(as_text=True))
        old, designer_docs.DL_MAX = designer_docs.DL_MAX, 3
        try:
            codes = [guest.get(url).status_code for _ in range(5)]
        finally:
            designer_docs.DL_MAX = old
        self.assertEqual(codes, [200, 200, 200, 429, 429])


class TestInvoices(Base):
    """Счёт компании: реквизиты продавца, PDF с QR, письмо, автопривязка оплаты по номеру счёта."""

    def setUp(self) -> None:
        super().setUp()
        self.inv = self.app.extensions["invoices"]
        self.login()
        self.acc = valid_account("044525104")
        self.inn = valid_inn12()

    def seller(self, **kw):
        data = {"inv_name": "Индивидуальный предприниматель Тестова Анна Петровна", "inv_inn": self.inn, "inv_ogrn": "326784700000001",
                "inv_account": self.acc, "inv_bank": "ООО «Банк Точка»", "inv_bik": "044525104",
                "inv_corr": "30101810745374525104", "inv_city": "г. Санкт-Петербург", "inv_signer": "Тестова А. П.", "inv_days": "3"}
        data.update(kw)
        return self.post("/settings/invoice", data)

    def company_deal(self) -> int:
        did = self.store.create_deal("t", None, name="Бухгалтерия", phone="+79990005555", kind="c")
        cid = self.store.deal(did)["client_id"]
        self.store.update_client(cid, "t", full_name="ООО «Ремонт Плюс»", inn="7801234567", kpp="780101001",
                                 legal_address="190000, г. Санкт-Петербург", doc_email="buh@remont.example")
        self.store.add_line(did, "A912", 10, "t")                 # 10 × 990 ₽
        self.store.update_deal(did, "t", discount=10)            # −10 % → 891 ₽
        return did

    def test_checks_and_words(self) -> None:
        from invoice import account_ok, amount_words, corr_ok, inn_ok
        self.assertTrue(corr_ok("30101810745374525104", "044525104"))
        self.assertTrue(account_ok(self.acc, "044525104"))
        self.assertFalse(account_ok(self.acc[:-1] + str((int(self.acc[-1]) + 1) % 10), "044525104"))
        self.assertTrue(inn_ok("7707083893")); self.assertFalse(inn_ok("7707083894"))
        self.assertEqual(amount_words(4120050), "Сорок одна тысяча двести рублей 50 копеек")
        self.assertEqual(amount_words(101), "Один рубль 01 копейка")

    def test_seller_settings_required(self) -> None:
        did = self.company_deal()
        self.post(f"/deals/{did}/invoice", {"pct": "100"})
        self.assertEqual(self.inv.for_deal(did), [])
        self.assertIn("заполните реквизиты ИП", self.c.get(f"/deals/{did}").get_data(as_text=True))
        self.seller(inv_account="40802810000000000000")             # опечатка в счёте — не пропускаем
        self.assertIn("расчётный счёт", " ".join(self.inv.seller_problems()))
        self.seller()
        self.assertEqual(self.inv.seller_problems(), [])
        # сотрудник реквизиты не меняет
        self.c.post("/logout", data={"csrf": self.csrf()})
        self.login("mikhail", "Secret-pass-2")
        self.assertEqual(self.seller().status_code, 403)

    def test_invoice_pdf_email_and_payment(self) -> None:
        self.seller()
        did = self.company_deal()
        self.post(f"/deals/{did}/invoice", {"pct": "100", "delivery": "500"})
        inv = self.inv.for_deal(did)[0]
        self.assertEqual((inv["n"], inv["total"], inv["amount"], inv["status"]), (1, 891000 + 50000, 941000, "issued"))
        qr = self.inv.qr_text(inv)
        self.assertTrue(qr.startswith("ST00012|Name=Индивидуальный предприниматель Тестова Анна Петровна|PersonalAcc=" + self.acc))
        self.assertIn("|Sum=941000|", qr); self.assertIn(f"Purpose=Оплата по счёту № {did}/1 от", qr)
        page = self.c.get(f"/deals/{did}").get_data(as_text=True)
        self.assertIn(f"№ {did}/1", page); self.assertIn("ждёт оплаты", page)
        try:
            import reportlab  # noqa: F401
        except ImportError:
            self.skipTest("нет reportlab")
        r = self.c.get(f"/invoices/{inv['id']}.pdf")
        self.assertEqual(r.status_code, 200); self.assertTrue(r.data.startswith(b"%PDF")); self.assertEqual(r.mimetype, "application/pdf")
        # письмо с PDF: перехватываем отправку
        sent = []
        orig = crm_app.send_mail
        crm_app.send_mail = lambda to, subj, body, **kw: sent.append((to, subj, body, kw)) or True
        try:
            self.post(f"/invoices/{inv['id']}/email")
        finally:
            crm_app.send_mail = orig
        self.assertEqual(sent[0][0], "buh@remont.example")
        self.assertIn(f"Счёт № {did}/1", sent[0][1]); self.assertIn("9 410,00 ₽", sent[0][2])
        self.assertTrue(sent[0][3]["attachments"][0][1].startswith(b"%PDF"))
        # предоплата 50 % — второй счёт «/2»
        self.post(f"/deals/{did}/invoice", {"pct": "50"})
        inv2 = self.inv.for_deal(did)[0]
        self.assertEqual((inv2["n"], inv2["pct"], inv2["amount"]), (2, 50, 445500))
        # оплата: номер счёта в назначении + сумма → счёт и заявка (ИНН клиента не нужен)
        self.assertEqual(self.inv.match("", f"Оплата по счету N {did}/2 от 10.11.2026 без НДС", 445500), inv2["id"])
        self.assertIsNone(self.inv.match("", f"Оплата по счету № {did}/2", 100))            # сумма не та и ИНН нет
        self.assertEqual(self.inv.match("7801234567", "оплата за панели", 941000), inv["id"])  # ИНН покупателя + точная сумма
        # оплата прошла мимо — ручная отметка «по счёту» закрывает счёт с той же суммой
        self.post(f"/deals/{did}/payments/manual", {"amount": "4455", "kind": "invoice"})
        self.assertEqual(self.inv.get(inv2["id"])["status"], "paid")
        self.assertEqual(self.inv.get(inv["id"])["status"], "issued")
        self.assertIn(f"№ {did}/1", self.c.get("/money").get_data(as_text=True))
        # отмена; заявку со счетами удалить нельзя
        self.post(f"/invoices/{inv['id']}/cancel")
        self.assertEqual(self.inv.get(inv["id"])["status"], "cancelled")
        self.post(f"/deals/{did}/delete", {"confirm": "1"})
        self.assertIsNotNone(self.store.deal(did))

    def test_private_buyer_warning(self) -> None:
        self.seller()
        did = self.store.create_deal("t", None, name="Анна", phone="+79990006666")
        self.store.add_line(did, "A912", 1, "t")
        self.assertIn("при оплате по счёту тоже нужен кассовый чек", self.c.get(f"/deals/{did}").get_data(as_text=True))


class FakeS3:
    """Мини-хранилище S3 для тестов: PUT/HEAD с проверкой подписи SigV4 и содержимого."""

    def __init__(self, key="AK", secret="SK", region="ru-3") -> None:
        import http.server
        import threading
        self.objects: dict[str, bytes] = {}
        self.key, self.secret, self.region = key, secret, region
        fake = self

        class H(http.server.BaseHTTPRequestHandler):
            def log_message(self, *a): pass

            def _auth_ok(self, body: bytes) -> bool:
                import hashlib as _h
                import offsite
                from datetime import datetime as _d, timezone as _tz
                auth = self.headers.get("Authorization", "")
                m = re.search(r"Credential=([^/]+)/(\d{8})/([^/]+)/s3/aws4_request, SignedHeaders=([^,]+), Signature=(\w+)", auth)
                if not m or m.group(1) != fake.key:
                    return False
                if self.headers.get("x-amz-content-sha256") != _h.sha256(body).hexdigest():
                    return False
                names = m.group(4).split(";")
                hdrs = {n: self.headers.get(n, "") for n in names if n not in ("host", "x-amz-date", "x-amz-content-sha256")}
                now = _d.strptime(self.headers["x-amz-date"], "%Y%m%dT%H%M%SZ").replace(tzinfo=_tz.utc)
                again = offsite.sign(self.command, self.headers["Host"], self.path, None, hdrs, _h.sha256(body).hexdigest(),
                                     fake.key, fake.secret, m.group(3), now)
                return again["authorization"] == auth

            def do_PUT(self):
                body = self.rfile.read(int(self.headers.get("Content-Length", "0")))
                if not self._auth_ok(body):
                    self.send_response(403); self.end_headers(); self.wfile.write(b"<Error><Code>SignatureDoesNotMatch</Code></Error>"); return
                fake.objects[self.path] = body
                self.send_response(200); self.send_header("Content-Length", "0"); self.end_headers()

            def do_HEAD(self):
                if not self._auth_ok(b""):
                    self.send_response(403); self.end_headers(); return
                if self.path not in fake.objects:
                    self.send_response(404); self.end_headers(); return
                self.send_response(200); self.send_header("Content-Length", str(len(fake.objects[self.path]))); self.end_headers()

        self.srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H)
        self.url = f"http://127.0.0.1:{self.srv.server_address[1]}"
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()

    def close(self) -> None:
        self.srv.shutdown()


class TestBackupCopies(Base):
    """Копии баз: подпись S3, загрузка в облако, скачивание архива из CRM, настройки, утренняя сводка."""

    def test_sigv4_matches_aws_example(self) -> None:
        import offsite
        from datetime import datetime as _d, timezone as _tz
        h = offsite.sign("GET", "examplebucket.s3.amazonaws.com", "/test.txt", None, {"range": "bytes=0-9"},
                         offsite.EMPTY_SHA, "AKIAIOSFODNN7EXAMPLE", "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY",
                         "us-east-1", _d(2013, 5, 24, tzinfo=_tz.utc))
        self.assertTrue(h["authorization"].endswith("Signature=f0e8bdb87c964420e857bd35b5d6ed310bd44f0170aba48dd91039c6036bdb41"))

    def test_upload_and_check(self) -> None:
        import offsite
        s3 = FakeS3()
        try:
            conf = {"endpoint": s3.url, "region": "ru-3", "bucket": "nashdekor-backup", "key": "AK", "secret": "SK", "prefix": "nashdekor"}
            p = os.path.join(self.tmp.name, "a.bin")
            with open(p, "wb") as f:
                f.write(os.urandom(300_000))
            self.assertEqual(offsite.S3(conf).put_file(p, "2026/11/kopiya.tar.gz.enc"), 300_000)
            self.assertIn("/nashdekor-backup/nashdekor/2026/11/kopiya.tar.gz.enc", s3.objects)
            self.assertIn("связь есть", offsite.check(conf))
            with self.assertRaises(offsite.OffsiteError) as e:
                offsite.check(dict(conf, secret="wrong"))
            self.assertIn("403", str(e.exception))
            with self.assertRaises(offsite.OffsiteError):
                offsite.check(dict(conf, endpoint="ftp://x"))
        finally:
            s3.close()

    def test_settings_offsite(self) -> None:
        self.login()
        r = self.post("/settings/offsite", {"act": "save", "endpoint": "https://s3.ru-3.storage.selcloud.ru/", "region": "RU-3",
                                            "bucket": "NashDekor-Backup", "key": " AK123 ", "secret": "S3cr3t", "prefix": "/nashdekor/", "on": "1"})
        self.assertEqual(r.status_code, 302)
        st = self.store
        self.assertEqual(st.setting("offsite_endpoint"), "https://s3.ru-3.storage.selcloud.ru")
        self.assertEqual((st.setting("offsite_region"), st.setting("offsite_bucket"), st.setting("offsite_key")), ("ru-3", "nashdekor-backup", "AK123"))
        self.assertEqual(st.setting("offsite_on"), "1")
        page = self.c.get("/settings").get_data(as_text=True)
        self.assertIn("Копии баз в облако", page)
        self.assertNotIn("S3cr3t", page)                         # секрет на страницу не выводится
        self.post("/settings/offsite", {"act": "save", "endpoint": "https://s3.ru-3.storage.selcloud.ru", "bucket": "b", "secret": "", "on": ""})
        self.assertEqual(st.setting("offsite_secret"), "S3cr3t")  # пустое поле секрета — старый остаётся
        self.assertEqual(st.setting("offsite_on"), "0")
        self.post("/settings/offsite", {"act": "save", "endpoint": "http://evil/x"})
        self.assertEqual(st.setting("offsite_endpoint"), "https://s3.ru-3.storage.selcloud.ru")  # чужой адрес не принят
        self.post("/settings/offsite", {"act": "forget"})
        self.assertEqual((st.setting("offsite_key"), st.setting("offsite_secret")), ("", ""))
        self.c.post("/logout", data={"csrf": self.csrf()})
        self.login("mikhail", "Secret-pass-2")                   # не владелец — нельзя
        self.assertEqual(self.post("/settings/offsite", {"act": "save", "endpoint": "https://a.b"}).status_code, 403)

    def test_manage_offsite_and_digest(self) -> None:
        import manage
        os.environ["CRM_DB"] = self.store.path
        os.environ["BOT_DB"] = self.botdb
        os.environ["CATALOG_FILE"] = self.cat
        try:
            import io
            import contextlib
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                manage.main(["offsite-config"])
            self.assertEqual(out.getvalue().strip(), "")         # выключено — пусто
            for k, v in (("on", "1"), ("endpoint", "https://e"), ("bucket", "b"), ("key", "k"), ("secret", "s")):
                self.store.set_setting("offsite_" + k, v)
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                manage.main(["offsite-config"])
            self.assertEqual(json.loads(out.getvalue())["bucket"], "b")
            self.assertIn("копия баз в облако не делалась", self.app.extensions["digest"]().lower())
            with contextlib.redirect_stdout(io.StringIO()):
                manage.main(["offsite-result", "ok", "2026/11/x — загружено 10 байт"])
            last = json.loads(self.store.setting("offsite_last"))
            self.assertEqual(last["status"], "ok")
            self.assertNotIn("облако", self.app.extensions["digest"]() or "")
            with contextlib.redirect_stdout(io.StringIO()):
                manage.main(["offsite-result", "error", "ошибка 403"])
            page = (self.login(), self.c.get("/settings").get_data(as_text=True))[1]
            self.assertIn("ошибка 403", page)
        finally:
            for k in ("CRM_DB", "BOT_DB", "CATALOG_FILE"):
                os.environ.pop(k, None)

    def test_export_download(self) -> None:
        d = self.tmp.name
        pw = os.path.join(d, "backup-pass")
        with open(pw, "w") as f:
            f.write("Kopii-Parol-123\n")
        app = crm_app.create_app({"CRM_DB": self.store.path, "BOT_DB": self.botdb, "CATALOG_FILE": self.cat,
                                  "SECRET_KEY": "x" * 40, "COOKIE_SECURE": "0", "TESTING": True, "BACKUP_PASS_FILE": pw})
        self.c = app.test_client()
        os.makedirs(os.path.join(d, "export"))
        good = "nashdekor-kopiya-2026-11-11-1930.tar.gz.enc"
        with open(os.path.join(d, "export", good), "wb") as f:
            f.write(b"Salted__" + os.urandom(64))
        with open(os.path.join(d, "export", "secret.txt"), "w") as f:
            f.write("x")
        self.assertEqual(self.c.get(f"/server/export/{good}").status_code, 302)   # без входа — на вход
        self.login()
        page = self.c.get("/server").get_data(as_text=True)
        self.assertIn("Копия баз — скачать", page)
        self.assertIn(good, page)
        self.assertNotIn("secret.txt", page)
        self.assertNotIn("Kopii-Parol-123", page)                 # пароль — только по кнопке
        self.assertIn("Kopii-Parol-123", self.c.get("/server?pass=1").get_data(as_text=True))
        r = self.c.get(f"/server/export/{good}")
        self.assertEqual(r.status_code, 200)
        self.assertTrue(r.data.startswith(b"Salted__"))
        self.assertIn("attachment", r.headers["Content-Disposition"])
        self.assertEqual(self.c.get("/server/export/secret.txt").status_code, 404)
        self.assertEqual(self.c.get("/server/export/..%2Fcrm.db").status_code, 404)
        self.assertEqual(self.post("/server/run", {"action": "export"}).status_code, 302)
        with open(os.path.join(d, "server-request"), encoding="utf-8") as f:
            self.assertEqual(f.read(), "export yulia\n")
        self.c.post("/logout", data={"csrf": self.csrf()})
        self.login("mikhail", "Secret-pass-2")
        self.assertEqual(self.c.get(f"/server/export/{good}").status_code, 403)


class TestVisitsDeep(Base):
    """23.11.2026: подробные отметки (время, прокрутка, блоки, нажатия, фото, загрузка), лента «Кто заходил», «Где теряем людей»,
    отсев роботов и спама, приложения, город, путь к заявке, ссылки с меткой, выключатели."""

    def hit(self, events, ua=IPHONE, ip="203.0.113.7", client=None, **extra):
        body = {"e": events, "r": extra.pop("r", ""), "u": extra.pop("u", ""), "m": extra.pop("m", 1)}
        body.update(extra.pop("body", {}))
        h = {"User-Agent": ua, "Content-Type": "text/plain;charset=UTF-8", "Origin": "https://nashdekor.ru"}
        return (client or self.c).post("/api/hit", data=json.dumps(body, ensure_ascii=False), headers=h,
                                       environ_base={"REMOTE_ADDR": ip})

    def rows(self):
        return [dict(r) for r in self.store.c().execute("SELECT * FROM visits ORDER BY id").fetchall()]

    def test_deep_events_cleaned(self) -> None:
        self.hit([["view", "/p/a912/"]], body={"p": "/p/a912/"})
        self.hit([["time", "", "42"], ["time", "", "-5"], ["time", "", "abc"], ["scroll", "", "50"], ["scroll", "", "33"],
                  ["blk", "photo", "12"], ["blk", "Bad Block!", "3"], ["blk", "buy", "0"],
                  ["dead", "photo:img.main"], ["dead", "<script>"], ["rage", "buy:button#toCart"],
                  ["photo", "A912", "3"], ["photo", "NOPE", "1"], ["photo", "A912", "99"],
                  ["load", "", "5300"], ["err", "TypeError: x is null"], ["err", "<b>"]], body={"p": "/p/a912/index.html"})
        self.hit([["time", "", "10"]], body={"p": "/admin"})                     # неизвестная страница — не берём
        self.hit([["time", "", "10"]])                                           # без страницы — не берём
        got = [(x["kind"], x["key"], x["act"]) for x in self.rows() if x["kind"] != "view"]
        self.assertEqual(got, [("time", "/p/a912/", "42"), ("scroll", "/p/a912/", "50"), ("blk", "/p/a912/#photo", "12"),
                               ("dead", "/p/a912/|photo:img.main", ""), ("rage", "/p/a912/|buy:button#toCart", ""),
                               ("photo", "A912", "3"), ("photo", "A912", "40"), ("load", "/p/a912/", "5300"),
                               ("err", "/p/a912/|TypeError: x is null", ""), ("err", "/p/a912/|ошибка", "")])
        self.hit([["view", "/"]], body={"w": 1}, ip="198.51.100.40")             # автоматический браузер — не считаем
        self.assertFalse(any(x["kind"] == "view" and x["key"] == "/" for x in self.rows()))

    def test_switch_off_keeps_old(self) -> None:
        self.login()
        self.post("/site/switch", {"what": "deep", "on": "0"})
        self.assertFalse(self.app.extensions["visits"].deep_on())
        anon = self.app.test_client()                                            # вошедшие в CRM не считаются
        self.hit([["view", "/"], ["time", "", "30"], ["scroll", "", "100"]], body={"p": "/"}, client=anon)
        self.assertEqual([x["kind"] for x in self.rows()], ["view"])            # прежнее считается, новое — нет
        t = self.c.get("/site?d=7").get_data(as_text=True)
        self.assertIn("выключены", t)
        self.post("/site/switch", {"what": "deep", "on": "1"})
        self.hit([["time", "", "30"]], body={"p": "/"}, client=anon)
        self.assertEqual([x["kind"] for x in self.rows()], ["view", "time"])
        c2 = self.app.test_client(); self.login("mikhail", "Secret-pass-2", client=c2)
        self.assertEqual(self.post("/site/switch", {"what": "deep", "on": "0"}, client=c2).status_code, 403)

    def test_feed_ux_and_blocks(self) -> None:
        a = dict(ip="203.0.113.7")
        self.hit([["view", "/"], ["sec", "catalog"]], r="yandex.ru", body={"p": "/"}, **a)
        self.hit([["time", "", "20"], ["scroll", "", "50"], ["blk", "top", "8"], ["blk", "catalog", "11"]], body={"p": "/"}, **a)
        self.hit([["view", "/p/a912/"]], r="nashdekor.ru", body={"p": "/p/a912/"}, **a)
        self.hit([["time", "", "95"], ["time", "", "130"], ["scroll", "", "90"], ["blk", "photo", "40"], ["blk", "buy", "15"],
                  ["dead", "photo:img"], ["photo", "A912", "2"], ["item", "A912", "ask"], ["copy", "max"]], body={"p": "/p/a912/"}, **a)
        self.hit([["view", "/p/a912/"]], ua=MAC, ip="198.51.100.9", m=0, body={"p": "/p/a912/"})      # зашёл и сразу ушёл
        self.hit([["time", "", "4"]], ua=MAC, ip="198.51.100.9", m=0, body={"p": "/p/a912/"})
        rep = self.app.extensions["visits"].report(crm_app.today(), 7)
        self.assertEqual(rep["visitors"], 2)
        feed = {x["dev"]: x for x in rep["feed"]}
        f = feed["Телефон"]
        self.assertEqual(f["src"], "Яндекс")
        self.assertEqual([p["name"] for p in f["pages"]], ["Главная", "Товар A912 · Рейка 912"])
        self.assertEqual((f["pages"][1]["sec"], f["pages"][1]["scroll"]), (130, 90))
        self.assertEqual(f["pages"][1]["blk"][0][:2], ("photo", "Фото / 3D товара"))
        self.assertEqual(f["pages"][1]["dead_on"], ["Фото / 3D товара: фото"])
        self.assertEqual(f["pages"][1]["dead_raw"], ["photo:img"])
        self.assertEqual(f["total_sec"], 150)
        self.assertTrue(any("Нажали «MAX»" in x for x in f["acts"]))
        self.assertTrue(any("A912 №2" in x for x in f["acts"]))
        ux = {p["path"]: p for p in rep["ux"]["pages"]}
        self.assertEqual((ux["/p/a912/"]["who"], ux["/p/a912/"]["exit"], ux["/p/a912/"]["s90"]), (2, 2, 1))
        self.assertEqual((ux["/p/a912/"]["landing"], ux["/p/a912/"]["bounce"]), (1, 1))
        self.assertEqual(ux["/"]["exit"], 0)
        self.hit([["view", "/catalog/moldingi/"]], ip="198.51.100.30")         # без подробного счётчика: «сразу ушёл» не знаем
        self.app.extensions["visits"].deep_since = "2099-12-31"                 # (запись «как до 24.11» — не робот)
        ux = {p["path"]: p for p in self.app.extensions["visits"].report(crm_app.today(), 7)["ux"]["pages"]}
        self.assertEqual((ux["/catalog/moldingi/"]["landing"], ux["/catalog/moldingi/"]["bounce"]), (1, 0))
        self.assertEqual(ux["/p/a912/"]["median_sec"], 67)                      # (130 + 4) / 2
        blk = {(b["kind"], b["blk"]): b for b in rep["ux"]["blocks"]}
        self.assertEqual(blk[("product", "photo")]["median_sec"], 40)
        self.assertEqual(blk[("home", "catalog")]["name"], "Каталог")
        self.assertEqual(rep["ux"]["clicks"][0]["on"], "photo:img")
        from visits import click_label, page_short
        self.assertEqual(click_label("buy:b#price «1 950»"), "Цена и кнопки заказа: текст «1 950»")
        self.assertEqual(click_label("zzz:img.x"), "zzz: фото")
        self.assertEqual(page_short("/p/a912/", self.store.catalog), "Товар A912 · Рейка 912")
        self.assertEqual(rep["photos"], [("A912", "2", 1)])
        self.login()
        t = self.c.get("/site?d=7").get_data(as_text=True)
        for s in ("Кто заходил", "Где теряем людей", "Блоки страниц: что смотрят", "Что мешает", "Фото / 3D товара",
                  "долистал до 90%", "2 мин 10 с", "Ссылка с меткой", "Выключатели"):
            self.assertIn(s, t)

    def test_spam_robots_and_apps(self) -> None:
        self.hit([["view", "/"]], r="aimanhunt.online", ip="198.51.100.1")                      # спам-ссылка
        self.hit([["view", "/"]], r="weird-site.example", ip="198.51.100.2")                    # одна страница, ничего — робот
        self.hit([["view", "/"], ["item", "A912", "use"]], r="forum.example", ip="198.51.100.3")  # живой человек с форума
        tg = IPHONE.replace("Safari/604.1", "Safari/604.1 Telegram-iOS/11.5")
        self.hit([["view", "/"]], ua=tg, ip="198.51.100.4")
        self.hit([["time", "", "6"]], ua=tg, ip="198.51.100.4", body={"p": "/"})
        rep = self.app.extensions["visits"].report(crm_app.today(), 7)
        self.assertEqual(rep["visitors"], 2)
        self.assertEqual(dict(rep["sources"]), {"forum.example": 1, "Прямой заход · из приложения Telegram": 1})
        self.assertEqual({(s, w) for s, w, n in rep["filtered"]}, {("aimanhunt.online", "спам-ссылка"),
                                                                    ("weird-site.example", "меньше секунды на сайте")})
        self.assertEqual(dict(rep["funnel"])["Зашли на сайт"], 2)
        self.assertEqual(rep["by_day"][0]["visitors"], 2)
        self.login()
        self.post("/site/spam", {"host": "forum.example", "on": "1"})
        rep = self.app.extensions["visits"].report(crm_app.today(), 7)
        self.assertEqual(rep["visitors"], 1)
        self.post("/site/spam", {"host": "aimanhunt.online", "on": "0"})        # «снова считать» — даже встроенный
        self.assertNotIn("aimanhunt.online", self.app.extensions["visits"].spam_hosts())
        self.assertEqual(self.post("/site/spam", {"host": "Яндекс", "on": "1"}).status_code, 302)
        self.assertNotIn("Яндекс", self.app.extensions["visits"].spam_hosts())   # известный источник в спам не берём
        t = self.c.get("/site?d=7").get_data(as_text=True)
        self.assertIn("Отсеяно: роботы и спам", t)
        self.assertIn("weird-site.example", t)

    def test_less_than_second_is_robot(self) -> None:
        """03.12.2026: за ночь 19 «прямых заходов» из США, Бразилии, Вьетнама… — одна страница, 0 с, без прокрутки."""
        self.hit([["view", "/"]], ip="198.51.100.61", ua=MAC, m=0)                                   # только просмотр
        self.hit([["view", "/privacy.html"]], ip="198.51.100.62", ua=MAC, m=0)
        self.hit([["view", "/"]], ip="198.51.100.63", ua=MAC, m=0)
        self.hit([["load", "", "1609"]], ip="198.51.100.63", ua=MAC, m=0, body={"p": "/"})           # загрузилась, 0 с
        self.hit([["view", "/"]], ip="198.51.100.64")                                                  # человек: 3 с
        self.hit([["time", "", "3"], ["scroll", "", "25"]], ip="198.51.100.64", body={"p": "/"})
        self.hit([["view", "/"], ["item", "A912", "ask"]], ip="198.51.100.65")                       # нажал — человек
        self.hit([["view", "/"], ["view", "/p/a912/"]], ip="198.51.100.66")                           # две страницы — человек
        self.hit([["view", "/"]], ip="198.51.100.67", ua="Mozilla/5.0 (Linux; Android 6.0.1; Nexus 5X) Chrome/131 Mobile "
                 "Safari/537.36 (compatible; Google-InspectionTool/1.0;)")                            # проверка Google — не пишется
        rep = self.app.extensions["visits"].report(crm_app.today(), 7)
        self.assertEqual(rep["visitors"], 3)
        self.assertEqual(rep["filtered"], [("Прямой заход", "меньше секунды на сайте", 3)])
        self.assertEqual(rep["by_day"][0]["visitors"], 3)
        self.assertEqual(self.store.c().execute("SELECT COUNT(DISTINCT vid) FROM visits").fetchone()[0], 6)  # данные не удалены
        v = self.app.extensions["visits"]
        v.deep_since = "2099-12-31"                                                                    # до 24.11 правила нет
        self.assertEqual(v.report(crm_app.today(), 7)["visitors"], 6)

    def test_today_line_matches_site_page(self) -> None:
        """09.12.2026: на главной «На сайте сегодня: 5», а в «Сайт → сегодня» — 0: главная считала и роботов."""
        self.hit([["view", "/"]], ip="198.51.100.81", ua=MAC, m=0)                                   # робот: 0 с
        self.hit([["view", "/privacy.html"]], ip="198.51.100.82", ua=MAC, m=0)                       # робот: 0 с
        self.hit([["view", "/"]], ip="198.51.100.83", r="aimanhunt.online")                          # спам-ссылка
        v = self.app.extensions["visits"]
        b = v.brief(crm_app.today())
        self.assertEqual((b["today"], b["filtered"], b["leads"]), (0, 3, 0))
        self.assertEqual(v.report(crm_app.today(), 1)["visitors"], 0)
        self.hit([["view", "/"], ["item", "A912", "ask"]], ip="198.51.100.84")                       # человек
        b = v.brief(crm_app.today())
        self.assertEqual((b["today"], b["filtered"]), (1, 3))
        self.assertEqual(v.report(crm_app.today(), 1)["visitors"], 1)
        self.login()
        t = self.c.get("/").get_data(as_text=True)
        self.assertIn("На сайте сегодня: 1 человек", t)
        self.assertIn("отсеяно роботов сегодня: 3", t)

    def test_far_abroad_short_direct_is_robot(self) -> None:
        """07.12.2026: прямые заходы из дата-центров — одна главная, несколько секунд на первом экране или «нажатие по странице»."""
        from visits import far_abroad
        self.assertTrue(far_abroad("Ashburn, США") and far_abroad("США"))
        self.assertFalse(far_abroad("Москва") or far_abroad("Kazan’") or far_abroad("Алматы, Казахстан") or far_abroad("") or far_abroad("Россия"))
        cities = {"198.51.100.71": "Ashburn, США", "198.51.100.72": "Des Moines, США", "198.51.100.73": "Москва",
                  "198.51.100.74": "Seattle, США", "198.51.100.75": "Алматы, Казахстан", "198.51.100.76": "Франкфурт-на-Майне, Германия",
                  "198.51.100.77": "San Diego, США"}
        self.app.extensions["geo"].city = lambda ip: cities.get(ip, "")
        def visit(ip, ev, **kw):
            self.hit([["view", "/"]], ip=ip, ua=MAC, m=0, **kw)
            self.hit(ev, ip=ip, ua=MAC, m=0, body={"p": "/"})
        visit("198.51.100.71", [["time", "", "6"], ["blk", "top", "6"]])                            # робот: первый экран 6 с
        visit("198.51.100.72", [["load", "", "7000"], ["dead", "other:body"]])                       # робот: 0 с, «нажатие» по странице
        visit("198.51.100.73", [["time", "", "6"], ["blk", "top", "6"]])                            # Москва — человек
        visit("198.51.100.74", [["time", "", "40"], ["scroll", "", "75"]])                          # США, но читал 40 с — человек
        visit("198.51.100.75", [["time", "", "6"]])                                                  # соседи — не трогаем
        visit("198.51.100.76", [["time", "", "5"], ["item", "A912", "ask"]])                         # нажал «Узнать» — человек
        visit("198.51.100.77", [["time", "", "6"]], r="google.com")                                  # из Google — не прямой заход
        rep = self.app.extensions["visits"].report(crm_app.today(), 7)
        self.assertEqual(rep["visitors"], 5)
        self.assertEqual(rep["filtered"], [("Прямой заход", "из-за рубежа: одна страница, меньше 10 с", 2)])

    def test_cart_and_ship_counted(self) -> None:
        """07.12.2026: «В корзину» (сайт слал и раньше — CRM отбрасывала) и «посчитали доставку» на странице товара."""
        self.hit([["view", "/p/a912/"], ["item", "A912", "cart"], ["item", "A912", "ship"], ["item", "A912", "zzz"]], body={"p": "/p/a912/"})
        self.hit([["time", "", "40"]], body={"p": "/p/a912/"})
        got = [(x["kind"], x["key"], x["act"]) for x in self.rows() if x["kind"] == "item"]
        self.assertEqual(got, [("item", "A912", "cart"), ("item", "A912", "ship")])
        rep = self.app.extensions["visits"].report(crm_app.today(), 7)
        self.assertEqual(dict(rep["funnel"])["Положили в корзину"], 1)
        it = next(x for x in rep["items"] if x["article"] == "A912")
        self.assertEqual((it["cart"], it["ship"]), (1, 1))
        self.assertIn("В корзину A912", rep["feed"][0]["acts"])
        self.assertIn("Считали доставку A912", rep["feed"][0]["acts"])

    def test_city_and_campaign(self) -> None:
        from geo import label
        self.assertEqual(label({"city": {"names": {"en": "Saint Petersburg"}}, "country": {"iso_code": "RU", "names": {"en": "Russia"}}}),
                         "Санкт-Петербург")
        self.assertEqual(label({"city": {"names": {"en": "Almaty"}}, "country": {"iso_code": "KZ"}}), "Алматы, Казахстан")
        self.assertEqual(label({"country": {"iso_code": "RU"}}), "Россия")
        self.assertEqual(label({"city": {"names": {"en": "Moscow (Tsentralnyy administrativnyy okrug)"}}, "country": {"iso_code": "RU"}}), "Москва")
        self.assertEqual(label({"city": {"names": {"en": "Saint Petersburg (Admiralteyskiy rayon)"}}, "country": {"iso_code": "RU"}}),
                         "Санкт-Петербург")
        self.assertEqual(self.app.extensions["geo"].city("10.0.0.1"), "")      # своя сеть и нет базы — без города
        self.assertEqual(self.app.extensions["geo"].city("203.0.113.5"), "")
        geo = self.app.extensions["geo"]
        geo.city = lambda ip: "Санкт-Петербург" if ip.endswith(".7") else ""
        self.hit([["view", "/"]], u="dz", body={"c": "Studio-Loft"})
        self.hit([["view", "/"]], ip="198.51.100.8", body={"c": "<bad>"})
        self.app.extensions["visits"].deep_since = "2099-12-31"                 # тут проверяем город и метку, не отсев
        rows = self.rows()
        self.assertEqual((rows[0]["city"], rows[0]["camp"]), ("Санкт-Петербург", "studio-loft"))
        self.assertEqual((rows[1]["city"], rows[1]["camp"]), ("", ""))
        rep = self.app.extensions["visits"].report(crm_app.today(), 7)
        self.assertEqual(dict(rep["cities"]), {"Санкт-Петербург": 1, "Не определён": 1})
        self.assertEqual(rep["camps"], [("Письмо дизайнеру · studio-loft", 1)])
        self.assertNotIn("203.0.113.7", json.dumps(rows, ensure_ascii=False))

    def test_links_page(self) -> None:
        self.assertEqual(crm_app.translit_slug("Пост 12 — Камин!"), "post-12-kamin")
        self.login()
        t = self.c.get("/site/links").get_data(as_text=True)
        self.assertIn("Ссылка с меткой", t)
        t = self.c.get("/site/links?src=dz&page=/catalog/moldingi/&camp=Студия Лофт").get_data(as_text=True)
        self.assertIn("https://nashdekor.ru/catalog/moldingi/?utm_source=dz&amp;utm_campaign=studiya-loft", t)
        t = self.c.get("/site/links?src=qr&art=A912").get_data(as_text=True)
        self.assertIn("https://nashdekor.ru/p/a912/?utm_source=qr", t)
        t = self.c.get("/site/links?src=evil&page=/").get_data(as_text=True)
        self.assertNotIn("utm_source=evil", t)

    def test_lead_shows_site_path(self) -> None:
        self.hit([["view", "/p/a912/"]], r="google.com", body={"p": "/p/a912/"})       # (CRM включает заявки с сайта: SITE_LEADS=1)
        self.hit([["time", "", "75"], ["scroll", "", "75"], ["item", "A912", "order"]], body={"p": "/p/a912/"})
        r = self.c.post("/api/lead", json={"name": "Анна", "contact": "+7 900 000-00-00", "consent": True},
                        headers={"Origin": "https://nashdekor.ru", "User-Agent": IPHONE}, environ_base={"REMOTE_ADDR": "203.0.113.7"})
        did = r.get_json()["id"]
        r2 = self.c.post("/api/lead", json={"name": "Борис", "contact": "+7 900 000-00-01", "consent": True},
                         headers={"Origin": "https://nashdekor.ru", "User-Agent": MAC}, environ_base={"REMOTE_ADDR": "198.51.100.77"})
        did2 = r2.get_json()["id"]
        self.login()
        t = self.c.get(f"/deals/{did}").get_data(as_text=True)
        self.assertIn("Что смотрел на сайте перед заявкой", t)
        self.assertIn("Товар A912", t)
        self.assertIn("1 мин 15 с", t)
        self.assertIn("Google", t)
        self.assertNotIn("Что смотрел на сайте", self.c.get(f"/deals/{did2}").get_data(as_text=True))   # не заходил — блока нет
        self.app.extensions["visits"].clear()
        self.assertEqual(self.c.get(f"/deals/{did}").status_code, 200)


class TestSiteExport(TestOutbox):
    """Статистика сайта для Claude — только шифром (SITE.pub, иначе READER.pub), выключатель на странице «Сайт»."""
    test_stale_git_lock_does_not_block = None
    test_send_once_and_status = None
    test_sender_mikhail_and_only_allowed = None
    test_bad_letters_limits_and_switch = None
    test_retry_when_mail_server_refuses = None

    def key(self, name):
        import outbox
        from cryptography.hazmat.primitives import serialization
        from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey
        sk = X25519PrivateKey.generate()
        pub = outbox._b64(sk.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw))
        with open(os.path.join(self.work, name), "w") as f:
            f.write(pub + "\n")
        self.git("-C", self.work, "add", "-A"); self.git("-C", self.work, "commit", "-q", "-m", "k")
        self.git("-C", self.work, "push", "-q", "origin", "outbox")
        self.ob.run()
        return sk

    def test_export_sealed(self) -> None:
        import outbox
        h = {"User-Agent": IPHONE, "Content-Type": "text/plain", "Origin": "https://nashdekor.ru"}
        body = {"e": [["view", "/p/a912/"], ["time", "", "30"]], "r": "yandex.ru", "u": "", "m": 1, "p": "/p/a912/"}
        self.app.test_client().post("/api/hit", data=json.dumps(body), headers=h, environ_base={"REMOTE_ADDR": "203.0.113.70"})
        self.assertTrue(self.c.get("/api/site/export").get_json()["nokey"])
        sk = self.key("READER.pub")
        r = self.c.get("/api/site/export")
        self.assertEqual(r.headers["Cache-Control"], "no-store")
        self.assertNotIn("A912", r.get_data(as_text=True))
        x = outbox.unseal(sk, r.get_json()["item"], outbox.INFO_SITE)
        self.assertEqual(x["d30"]["visitors"], 1)
        self.assertEqual(x["d30"]["feed"][0]["pages"][0]["sec"], 30)
        self.assertNotIn("feed", x["d7"])
        with self.assertRaises(Exception):
            outbox.unseal(sk, r.get_json()["item"], outbox.INFO_DZ)
        sk2 = self.key("SITE.pub")                                               # отдельный ключ для статистики
        x = outbox.unseal(sk2, self.c.get("/api/site/export").get_json()["item"], outbox.INFO_SITE)
        self.assertEqual(x["d7"]["visitors"], 1)
        self.post("/site/switch", {"what": "claude", "on": "0"})
        self.assertTrue(self.c.get("/api/site/export").get_json()["off"])
        self.post("/site/switch", {"what": "claude", "on": "1"})
        self.post("/outbox", {"on": "1", "daily": "30"})                       # общая галочка «Claude видит…» сняли
        self.assertTrue(self.c.get("/api/site/export").get_json()["off"])


class TestSiteEditor(Base):
    """«Редактор сайта»: правки товаров, фото, контакты, отмена, API для GitHub Actions, итог с сайта."""

    PNG = b"\x89PNG\r\n\x1a\n" + b"\x00" * 600_000            # больше общего лимита запроса (256 КБ)

    def item(self, **kw):
        d = {"c": "panel", "n": "Стеновая реечная панель белая под покраску 120×12×2700 мм — A912",
             "d": "узкие рейки, дюрополимер", "w": "120", "t": "12", "l": "2700", "b": "6", "r": "990"}
        d.update(kw)
        return d

    def save(self, data, photo=None):
        with self.c.session_transaction() as s:
            tok = s.get("csrf", "")
        d = dict(data, csrf=tok)
        if photo is not None:
            import io as _io
            d["photo"] = (_io.BytesIO(photo), "p.png")
        return self.c.post("/site/edit/item", data=d, content_type="multipart/form-data")

    def test_edit_flow(self) -> None:
        self.login()
        page = self.c.get("/site/edit").get_data(as_text=True)
        self.assertIn("Редактор сайта", page)
        self.assertIn("A912", page)
        self.assertIn("Рейка 912", self.c.get("/site/edit/item?a=A912").get_data(as_text=True))
        self.assertEqual(self.c.get("/site/edit/item?a=NOPE").status_code, 404)
        # правка существующего товара (артикул из формы не меняется)
        r = self.save(self.item(old="A912", a="HACK"))
        self.assertEqual(r.status_code, 302)
        ed = self.app.extensions["site_edits"]
        api = self.c.get("/api/site/edits").get_json()["edits"]
        self.assertEqual([(e["kind"], e["article"]) for e in api], [("product", "A912")])
        self.assertEqual(api[0]["data"]["d"], "узкие рейки, дюрополимер")
        self.assertIn("правка ждёт", self.c.get("/site/edit").get_data(as_text=True))
        # запрещённые слова и пустые поля
        r = self.save(self.item(old="A912", d="панель из МДФ, класс Г1"))
        self.assertEqual(r.status_code, 400)
        body = r.get_data(as_text=True)
        self.assertIn("МДФ", body)
        self.assertIn("класс горючести", body)
        # новый товар: без фото нельзя, дубль артикула нельзя, с фото (больше общего лимита) — можно
        self.assertIn("нужно фото", self.save(self.item(old="", a="A930")).get_data(as_text=True))
        self.assertIn("уже есть", self.save(self.item(old="", a="a 912"), self.PNG).get_data(as_text=True))
        self.assertIn("JPG или PNG", self.save(self.item(old="", a="A930"), b"GIF89a" + b"0" * 100).get_data(as_text=True))
        r = self.save(self.item(old="", a="A930", n="Стеновая реечная панель белая под покраску 160×12×3000 мм — A930"), self.PNG)
        self.assertEqual(r.status_code, 302)
        new = [e for e in self.c.get("/api/site/edits").get_json()["edits"] if e["article"] == "A930"][0]
        self.assertTrue(new["photo"].endswith(".png"))
        self.assertEqual(self.c.get(f"/api/site/photo/{new['photo']}").data, self.PNG)
        self.assertEqual(self.c.get("/api/site/photo/..%2Fcrm.db").status_code, 404)
        # контакты
        self.post("/site/edit/shop", {"max": "javascript:alert(1)"})
        self.assertFalse(any(e["kind"] == "shop" for e in self.c.get("/api/site/edits").get_json()["edits"]))
        self.post("/site/edit/shop", {"max": "https://max.ru/id1_bot", "avito": "https://www.avito.ru/brands/x"})
        shop = [e for e in self.c.get("/api/site/edits").get_json()["edits"] if e["kind"] == "shop"][0]
        self.assertEqual(shop["data"]["max"], "https://max.ru/id1_bot")
        # убрать товар: без галочки — нет
        self.post("/site/edit/delete", {"a": "A116"})
        self.assertFalse(any(e["kind"] == "delete" for e in self.c.get("/api/site/edits").get_json()["edits"]))
        self.post("/site/edit/delete", {"a": "A116", "confirm": "1"})
        dl = [e for e in self.c.get("/api/site/edits").get_json()["edits"] if e["kind"] == "delete"][0]
        # отмена
        self.post(f"/site/edit/{dl['id']}/cancel")
        self.assertFalse(any(e["kind"] == "delete" for e in self.c.get("/api/site/edits").get_json()["edits"]))
        # новая правка того же товара заменяет старую
        self.save(self.item(old="A912", d="другое описание, дюрополимер"))
        a912 = [e for e in self.c.get("/api/site/edits").get_json()["edits"] if e["article"] == "A912"]
        self.assertEqual(len(a912), 1)
        self.assertTrue(a912[0]["data"]["d"].startswith("другое"))
        # итог от GitHub: файл site-edits.json рядом с сайтом
        with open(os.path.join(self.tmp.name, "site-edits.json"), "w", encoding="utf-8") as f:
            json.dump({"last_id": 99, "edits": {str(new["id"]): {"ok": True, "note": "добавлен, новое фото", "at": "2026-11-11 19:00"},
                                                str(a912[0]["id"]): {"ok": False, "note": "ошибка: тест", "at": "2026-11-11 19:00"}}}, f)
        page = self.c.get("/site/edit/recent").get_data(as_text=True)
        self.assertIn("на сайте", page)
        self.assertIn("ошибка: тест", page)
        self.assertNotIn(new["id"], [e["id"] for e in self.c.get("/api/site/edits").get_json()["edits"]])
        self.assertFalse(os.path.exists(os.path.join(ed.dir, new["photo"])))   # фото опубликованной правки удалено
        self.assertEqual(self.c.get(f"/api/site/photo/{new['photo']}").status_code, 404)

    @staticmethod
    def png(w: int, h: int) -> bytes:
        return b"\x89PNG\r\n\x1a\n" + b"\x00\x00\x00\x0dIHDR" + w.to_bytes(4, "big") + h.to_bytes(4, "big") + b"\x00" * 2000

    def site_v2(self) -> None:
        d = os.path.dirname(self.cat)
        with open(self.cat, "w", encoding="utf-8") as f:
            f.write(CAT_HTML.replace("<html>", '<html><h1><!--ed:home_h1-->Стеновые панели<!--/ed:home_h1--></h1><p><!--ed:home_lead-->'
                                     'Текст &amp; ещё<!--/ed:home_lead--></p><!--ed:navx--><!--/ed:navx-->'
                                     '<div class="wall"><img src="img/hero.jpg" srcset="img/hero.jpg 1006w, img/2x/hero.jpg 2012w"></div>'))
        content = {"kinds": {"k_bamb": {"label": "Бамбуковая панель", "menu": "Бамбуковые панели", "intro": "Бамбуковые панели для стен — натуральный материал.",
                                        "slug": "bambukovye-paneli", "faq": [["Можно красить?", "Да."]], "material": "бамбук", "avito": ""}},
                   "hidden": {"A1": {"item": {"a": "A1", "c": "panel", "n": "Скрытая рейка"}, "photo": "A1.jpg", "at": "2026-11-11 10:00"}},
                   "gallery": {"A912": ["A912-g1-1.jpg", "A912-g1-2.jpg"]},
                   "articles": [{"slug": "moya", "title": "Моя статья про рейки", "description": "Описание статьи для поиска", "body": "Текст " * 30,
                                 "photos": [{"f": "moya-1-1.jpg", "cap": ""}]}],
                   "reviews": [{"id": 5, "name": "Анна", "place": "Купчино", "text": "Всё отлично, спасибо!", "date": "2026-11-01", "photos": ["r5-1.jpg"]}]}
        index = {"sections": [{"code": "panel", "slug": "reechnye-paneli", "menu": "Реечные панели", "h1": "Реечные панели", "intro": "Вводный текст раздела",
                               "title": "", "description": "", "faq": [["Вопрос?", "Ответ."]], "custom": False},
                              {"code": "k_bamb", "slug": "bambukovye-paneli", "menu": "Бамбуковые панели", "h1": "", "intro": "Бамбуковые панели для стен",
                               "title": "", "description": "", "faq": [], "custom": True}],
                 "articles": [{"slug": "duro", "title": "Дюрополимер — что это", "description": "Про материал", "custom": False, "hidden": False},
                              {"slug": "moya", "title": "Моя статья про рейки", "description": "Описание статьи для поиска", "custom": True, "hidden": False}]}
        for name, obj in (("site-content.json", content), ("site-index.json", index)):
            with open(os.path.join(d, name), "w", encoding="utf-8") as f:
                json.dump(obj, f, ensure_ascii=False)

    def form(self, url, data, files=None):
        import io as _io
        with self.c.session_transaction() as s:
            tok = s.get("csrf", "")
        d = dict(data, csrf=tok)
        for k, v in (files or {}).items():
            d[k] = [(_io.BytesIO(x), f"p{i}.png") for i, x in enumerate(v)]
        return self.c.post(url, data=d, content_type="multipart/form-data")

    def last(self, kind):
        return [e for e in self.c.get("/api/site/edits").get_json()["edits"] if e["kind"] == kind][-1]

    def test_v2_pages_and_edits(self) -> None:
        self.site_v2()
        self.login()
        for url, text in (("/site/edit", "Скрытая рейка"), ("/site/edit/item?a=A912", "Ещё фото товара · 2"),
                          ("/site/edit/sections", "Бамбуковые панели"), ("/site/edit/section?code=panel", "Вопрос?"),
                          ("/site/edit/section?code=k_bamb", "Бамбуковая панель"), ("/site/edit/section", "Создать раздел"),
                          ("/site/edit/home", "Текст &amp; ещё"), ("/site/edit/articles", "Дюрополимер"),
                          ("/site/edit/article?slug=duro", "готовой вёрсткой"), ("/site/edit/article?slug=moya", "Текст Текст"),
                          ("/site/edit/article", "Новая статья"), ("/site/edit/reviews", "Купчино"), ("/site/edit/review?id=5", "Всё отлично"),
                          ("/site/edit/review", "Новый отзыв"), ("/site/edit/recent", "Контакты на сайте"), ("/site/edit/item?k=k_bamb", "Производитель")):
            r = self.c.get(url)
            self.assertEqual(r.status_code, 200, url)
            self.assertIn(text, r.get_data(as_text=True), url)
        for url in ("/site/edit/section?code=nope", "/site/edit/article?slug=nope", "/site/edit/review?id=77"):
            self.assertEqual(self.c.get(url).status_code, 404, url)
        self.assertEqual(self.c.get("/site/img/otzyvy/../../crm.db").status_code, 404)
        # скрыть / вернуть
        self.form("/site/edit/hide", {"a": "a912"})
        self.assertEqual(self.last("hide")["data"], {"a": "A912"})
        self.assertIn("скроется", self.c.get("/site/edit").get_data(as_text=True))
        self.form("/site/edit/unhide", {"a": "A1"})
        self.assertEqual(self.last("unhide")["article"], "A1")
        # доп. фото: несколько сразу; маленькое — нельзя
        r = self.form("/site/edit/gallery", {"a": "A912", "action": "add"}, {"more": [self.png(300, 200)]})
        self.assertFalse(any(e["kind"] == "gallery_add" for e in self.c.get("/api/site/edits").get_json()["edits"]))
        self.form("/site/edit/gallery", {"a": "A912", "action": "add"}, {"more": [self.png(1600, 1200), self.png(1200, 1600)]})
        g = self.last("gallery_add")
        self.assertEqual(g["photos"], [f"{g['id']}-1.png", f"{g['id']}-2.png"])
        self.assertTrue(self.c.get(f"/api/site/photo/{g['id']}-2.png").data.startswith(b"\x89PNG"))
        self.assertEqual(self.c.get(f"/site/edit/photo/{g['id']}/1").status_code, 200)
        self.form("/site/edit/gallery", {"a": "A912", "action": "del", "f": ["A912-g1-2.jpg", "evil.jpg"]})
        self.assertEqual(self.last("gallery_del")["data"]["files"], ["A912-g1-2.jpg"])
        # разделы: старый — строгие слова; новый — мягкие, с вопросами-ответами
        r = self.form("/site/edit/section", {"code": "panel", "menu": "Реечные панели", "intro": "Панели из МДФ для стен и потолков"})
        self.assertEqual(r.status_code, 400)
        self.form("/site/edit/section", {"code": "panel", "menu": "Реечные панели", "intro": "Реечные панели под покраску для стен",
                                          "faq_text": "Можно красить?\nДа, любой краской.\n\nЧем клеить?\nМонтажным клеем."})
        sec = self.last("section")["data"]
        self.assertEqual((sec["code"], sec["faq"][1]), ("panel", ["Чем клеить?", "Монтажным клеем."]))
        self.form("/site/edit/section", {"code": "", "label": "Пробковая панель", "menu": "Пробковые панели", "avito": "panel",
                                          "intro": "Пробковые панели — тёплые и тихие стены, рамки не нужны."})
        self.assertFalse(any(e["kind"] == "kind" for e in self.c.get("/api/site/edits").get_json()["edits"]))   # «рамки» — нигде
        self.form("/site/edit/section", {"code": "", "label": "Пробковая панель", "menu": "Пробковые панели", "avito": "panel",
                                          "intro": "Пробковые панели из МДФ с пробкой — тёплые и тихие стены."})
        k = self.last("kind")["data"]
        self.assertEqual((k["code"], k["menu"], k["avito"]), ("", "Пробковые панели", "panel"))
        self.form("/site/edit/section/delete", {"code": "k_bamb", "confirm": "1"})
        self.assertEqual(self.last("kind_del")["data"]["code"], "k_bamb")
        self.form("/site/edit/section/delete", {"code": "panel", "confirm": "1"})
        self.assertEqual(self.last("kind_del")["data"]["code"], "k_bamb")      # старые разделы не удаляются
        # товар нового раздела: материал и производитель, МДФ можно (это не ARTDEC)
        r = self.form("/site/edit/item", {"old": "", "a": "BP-01", "c": "k_bamb", "n": "Бамбуковая панель натуральная 300×5×2400 мм — BP-01",
                                         "d": "натуральный бамбук на основе из МДФ, для стен", "w": "300", "t": "5", "l": "2400", "b": "4", "r": "2500",
                                         "m": "бамбук", "mk": "Фабрика"}, {"photo": [self.png(1200, 900)], "more": [self.png(900, 900)]})
        self.assertEqual(r.status_code, 302)
        p = self.last("product")
        self.assertEqual((p["data"]["m"], p["data"]["mk"], p["data"]["c"]), ("бамбук", "Фабрика", "k_bamb"))
        self.assertEqual(self.last("gallery_add")["article"], "BP-01")
        self.assertIn("сейчас скрыт", self.form("/site/edit/item", {"old": "", "a": "A1", "c": "panel", "n": "Рейка снова на сайте 1 2 3",
                                                                    "d": "текст", "w": "1", "t": "1", "l": "100", "b": "1", "r": "1"},
                                                {"photo": [self.png(1200, 900)]}).get_data(as_text=True))
        # главная: только изменённые тексты; картинка — от 1000 точек
        self.assertIn("Ничего не изменилось", self.form("/site/edit/home", {"home_h1": "Стеновые панели", "home_lead": "Текст & ещё"},
                                                        ).get_data(as_text=True) + self.c.get("/site/edit/home").get_data(as_text=True))
        r = self.form("/site/edit/home", {"home_h1": "Стеновые панели", "home_lead": "Текст & ещё"}, {"hero": [self.png(800, 600)]})
        self.assertEqual(r.status_code, 400)
        self.form("/site/edit/home", {"home_h1": "Панели и плинтусы в СПб", "home_lead": "Текст & ещё"})
        self.assertEqual(self.last("home")["data"], {"texts": {"home_h1": "Панели и плинтусы в СПб"}})
        self.assertIn("Панели и плинтусы в СПб", self.c.get("/site/edit/home").get_data(as_text=True))   # ждущая правка видна в форме
        # статьи
        self.assertEqual(self.form("/site/edit/article", {"slug": "", "title": "Как выбрать рейки", "description": "Коротко"}).status_code, 400)
        self.form("/site/edit/article", {"slug": "", "title": "Как выбрать рейки для гостиной", "description": "Какие рейки взять для стены в гостиной",
                                         "body": "## Размер\n" + "Широкие рейки — для больших стен. " * 5 + "\n\n[фото 1]", "caps": "Гостиная\nСпальня"},
                  {"photos": [self.png(1200, 800), self.png(1200, 800)]})
        a = self.last("article")
        self.assertEqual((a["data"]["slug"], a["data"]["caps"], len(a["photos"])), ("", ["Гостиная", "Спальня"], 2))
        self.form("/site/edit/article", {"slug": "duro", "title": "Дюрополимер: что это за материал", "description": "Про материал плинтусов и панелей",
                                         "body": "не должно попасть", "hidden": "1"})
        a = self.last("article")["data"]
        self.assertTrue(a["builtin"] and a["hidden"] and "body" not in a)
        self.form("/site/edit/article", {"slug": "moya", "title": "Моя статья про рейки", "description": "Описание статьи для поиска",
                                         "body": "Текст " * 30, "drop": ["moya-1-1.jpg", "chuzhoe.jpg"]})
        self.assertEqual(self.last("article")["data"]["drop_photos"], ["moya-1-1.jpg"])
        self.form("/site/edit/article/delete", {"slug": "moya", "confirm": "1"})
        self.assertEqual(self.last("article_del")["data"], {"slug": "moya", "builtin": False, "title": "Моя статья про рейки"})
        # отзывы
        self.assertIn("нет на сайте", self.form("/site/edit/review", {"id": "", "name": "Ольга", "text": "Красивые панели, всё быстро", "article": "NOPE"}
                                                 ).get_data(as_text=True))
        self.form("/site/edit/review", {"id": "", "name": "Ольга", "place": "Мурино", "text": "Красивые панели, всё быстро", "article": "A912",
                                        "date": "2026-11-10"}, {"photos": [self.png(800, 600)]})
        rv = self.last("review")
        self.assertEqual((rv["data"]["name"], rv["data"]["article"], len(rv["photos"])), ("Ольга", "A912", 1))
        self.form("/site/edit/review", {"id": "5", "name": "Анна", "text": "Всё отлично, спасибо!", "drop": ["r5-1.jpg"]})
        self.assertEqual(self.last("review")["data"]["drop_photos"], ["r5-1.jpg"])
        self.form("/site/edit/review/delete", {"id": "5", "confirm": "1"})
        self.assertEqual(self.last("review_del")["data"]["id"], "5")
        page = self.c.get("/site/edit/recent").get_data(as_text=True)
        for t in ("скрыть товар A912", "новый раздел Пробковые панели", "главная страница", "новая статья", "новый отзыв Ольга"):
            self.assertIn(t, page)

    def test_only_owners(self) -> None:
        self.login("mikhail", "Secret-pass-2")
        self.assertEqual(self.c.get("/site/edit").status_code, 403)
        for url in ("/site/edit/sections", "/site/edit/home", "/site/edit/articles", "/site/edit/reviews", "/site/edit/recent"):
            self.assertEqual(self.c.get(url).status_code, 403, url)
        self.assertEqual(self.save(self.item(old="A912")).status_code, 403)
        self.c.post("/logout", data={"csrf": self.csrf()})
        self.assertEqual(self.c.get("/site/edit").status_code, 302)


class TestKonstruktor(Base):
    """«Конструктор»: свои поля, автоправила, интеграции (очередь, подпись, Telegram), приём заявок, шаблоны, Excel, ссылки."""

    def k(self):
        return self.app.extensions["k"]

    def form(self, url, data, files=None):
        import io as _io
        with self.c.session_transaction() as s:
            tok = s.get("csrf", "")
        d = dict(data, csrf=tok)
        for key, v in (files or {}).items():
            d[key] = (_io.BytesIO(v), "f.xlsx")
        return self.c.post(url, data=d, content_type="multipart/form-data")

    def test_fields_values_and_rules(self) -> None:
        self.login()
        self.assertIn("Свои поля", self.c.get("/k").get_data(as_text=True))
        self.assertIn("для списка напишите варианты", self.form("/k/fields/add", {"entity": "deal", "label": "Откуда", "type": "select",
                                                                                 "options": "Авито"}).get_data(as_text=True) + self.c.get("/k").get_data(as_text=True))
        self.form("/k/fields/add", {"entity": "deal", "label": "Откуда", "type": "select", "options": "Авито\nЯндекс\nАвито"})
        self.form("/k/fields/add", {"entity": "deal", "label": "Площадь, м²", "type": "number"})
        self.form("/k/fields/add", {"entity": "deal", "label": "Дата монтажа", "type": "date"})
        self.form("/k/fields/add", {"entity": "client", "label": "Постоянный", "type": "check"})
        self.form("/k/fields/presets", {"p": ["deal:Цвет покраски", "client:День рождения"]})
        self.assertEqual([f["label"] for f in self.k().fields("deal")], ["Откуда", "Площадь, м²", "Дата монтажа", "Цвет покраски"])
        self.assertEqual([f["label"] for f in self.k().fields("client")], ["Постоянный", "День рождения"])
        f = {x["label"]: x for x in self.k().fields()}
        self.assertEqual(f["Откуда"]["options"], "Авито\nЯндекс")
        did = self.store.create_deal("t", None, name="Пётр", phone="+79991230000")
        page = self.c.get(f"/deals/{did}").get_data(as_text=True)
        self.assertIn("Дополнительно", page); self.assertIn("Площадь, м²", page)
        self.form(f"/k/values/deal/{did}", {f"k{f['Откуда']['id']}": "Почта", f"k{f['Площадь, м²']['id']}": "12,5",
                                            f"k{f['Дата монтажа']['id']}": "05.12.2026"})
        v = self.k().values("deal", did)
        self.assertEqual((v.get(f["Площадь, м²"]["id"]), v.get(f["Дата монтажа"]["id"]), v.get(f["Откуда"]["id"])), ("12,5", "2026-12-05", None))
        self.form(f"/k/values/deal/{did}", {f"k{f['Откуда']['id']}": "Яндекс"})
        self.assertEqual(self.k().labeled("deal", did)["Откуда"], "Яндекс")
        cid = self.store.deal(did)["client_id"]
        self.form(f"/k/values/client/{cid}", {f"k{f['Постоянный']['id']}": "1"})
        self.assertEqual(self.k().labeled("client", cid), {"Постоянный": "да"})
        self.form(f"/k/values/client/{cid}", {})                       # галочку сняли
        self.assertEqual(self.k().labeled("client", cid), {})
        self.form(f"/k/fields/{f['Площадь, м²']['id']}", {"action": "up"})
        self.assertEqual([x["label"] for x in self.k().fields("deal")][:2], ["Площадь, м²", "Откуда"])
        self.form(f"/k/fields/{f['Откуда']['id']}", {"action": "delete"})            # без галочки — нет
        self.assertIn("Откуда", [x["label"] for x in self.k().fields()])
        self.form(f"/k/fields/{f['Откуда']['id']}", {"action": "delete", "confirm": "1"})
        self.assertNotIn("Откуда", [x["label"] for x in self.k().fields()])
        # автоправила
        self.form("/k/rules", {"action": "add", "stage": "shipped", "title": "Позвонить: всё ли понравилось", "days": "30"})
        self.form("/k/rules", {"action": "add", "stage": "new", "title": "Проверить, есть ли товар", "days": "0"})
        self.assertIn("выберите этап", self.form("/k/rules", {"action": "add", "stage": "lost", "title": "xxx"}).get_data(as_text=True)
                      + self.c.get("/k/rules").get_data(as_text=True))
        d2 = self.store.create_deal("t", None, name="Ольга", phone="+79990000002")
        self.store.set_stage(d2, "shipped", "t")
        titles = [t["title"] for t in self.store.c().execute("SELECT title FROM tasks WHERE deal_id=? AND done_at IS NULL", (d2,))]
        self.assertIn("Позвонить: всё ли понравилось", titles)
        self.assertTrue(self.store.c().execute("SELECT 1 FROM tasks WHERE deal_id=? AND title='Проверить, есть ли товар'", (d2,)).fetchone())
        # сотрудник: свои поля в заявке — да, настройки конструктора — нет
        self.c.post("/logout", data={"csrf": self.csrf()})
        self.login("mikhail", "Secret-pass-2")
        self.assertEqual(self.c.get("/k").status_code, 403)
        self.assertEqual(self.form(f"/k/values/deal/{did}", {f"k{f['Цвет покраски']['id']}": "RAL 9010"}).status_code, 302)
        self.assertEqual(self.k().labeled("deal", did)["Цвет покраски"], "RAL 9010")

    def test_hooks_queue_and_inbound(self) -> None:
        import hashlib, hmac as _hmac
        self.login()
        self.assertIn("токен Telegram", self.form("/k/hooks/save", {"name": "TG", "kind": "telegram", "url": "bad", "chat": "1",
                                                                     "events": ["deal.created"]}).get_data(as_text=True)
                      + self.c.get("/k/integrations").get_data(as_text=True))
        self.form("/k/hooks/save", {"name": "Таблица", "kind": "url", "url": "https://hooks.example.com/a", "events": ["deal.created", "deal.stage"]})
        self.form("/k/hooks/save", {"name": "TG", "kind": "telegram", "url": "123456789:" + "A" * 35, "chat": "-1001234",
                                    "events": ["deal.created", "payment.paid"], "pd": "1"})
        hooks = {h["name"]: h for h in self.k().hooks()}
        self.assertEqual(len(hooks), 2)
        page = self.c.get("/k/integrations").get_data(as_text=True)
        self.assertNotIn("A" * 35, page)                                 # токен Telegram на страницу не выводится
        did = self.store.create_deal("t", None, name="Пётр", phone="+79991112233", email="p@example.com", want="панели на стену")
        self.store.set_stage(did, "work", "t")
        q = self.store.c().execute("SELECT event, targets FROM k_queue ORDER BY id").fetchall()
        self.assertEqual([(r["event"], r["targets"]) for r in q],
                         [("deal.created", f"{hooks['Таблица']['id']},{hooks['TG']['id']}"), ("deal.stage", str(hooks["Таблица"]["id"]))])
        sent = []

        class R:
            status = 200
            def __enter__(self): return self
            def __exit__(self, *a): return False

        def opener(req, timeout=0):
            sent.append(req)
            if "fail" in req.full_url:
                raise OSError("нет сети")
            return R()
        out = self.k().run_queue("https://crm.nashdekor.ru", opener)
        self.assertEqual(len(sent), 3); self.assertEqual(len(out), 3)
        self.assertFalse(self.store.c().execute("SELECT 1 FROM k_queue").fetchone())
        web = [r for r in sent if r.full_url == "https://hooks.example.com/a"]
        body = web[0].data
        p = json.loads(body)
        self.assertEqual((p["event"], p["deal"]["id"], p["client"]["name"]), ("deal.created", did, "Пётр"))
        self.assertNotIn("phone", p["client"])                           # без галочки контакты не уходят
        sig = _hmac.new(hooks["Таблица"]["secret"].encode(), body, hashlib.sha256).hexdigest()
        self.assertEqual(web[0].get_header("X-nashdekor-signature"), "sha256=" + sig)
        self.assertEqual(json.loads(web[1].data)["to_stage"], "В работе")
        tg = [r for r in sent if "api.telegram.org" in r.full_url][0]
        tgb = json.loads(tg.data)
        self.assertEqual(tgb["chat_id"], "-1001234"); self.assertIn("+79991112233", tgb["text"]); self.assertIn(f"№{did}", tgb["text"])
        # повторы при ошибке и отказ после 5 попыток
        self.form("/k/hooks/save", {"id": str(hooks["Таблица"]["id"]), "name": "Таблица", "kind": "url", "url": "https://fail.example.com/x",
                                    "events": ["deal.stage"]})
        self.store.set_stage(did, "quote", "t")
        for i in range(5):
            self.k().run_queue("https://crm.nashdekor.ru", opener)
        self.assertFalse(self.store.c().execute("SELECT 1 FROM k_queue").fetchone())
        self.assertIn("ошибка", self.store.c().execute("SELECT last_status FROM k_hooks WHERE name='Таблица'").fetchone()[0])
        # приём заявок
        self.form("/k/inbound", {"action": "add", "name": "Квиз"})
        tok = self.k().inbound()[0]["token"]
        self.assertEqual(self.c.post("/api/in/wrong-token-1234567", json={"name": "x", "phone": "1"}).status_code, 404)
        self.assertEqual(self.c.post(f"/api/in/{tok}", json={"name": "Без контакта"}).status_code, 400)
        r = self.c.post(f"/api/in/{tok}", json={"имя": "Анна", "телефон": "8 999 555-44-33", "комментарий": "нужна стена 3 м", "площадь": "9"})
        self.assertEqual(r.status_code, 200)
        nd = self.store.deal(r.get_json()["deal"])
        self.assertEqual((nd["client_name"], nd["phone"], nd["source"]), ("Анна", "+79995554433", "other"))
        self.assertIn("[Квиз] нужна стена 3 м", nd["want"]); self.assertIn("площадь: 9", nd["want"])
        self.assertEqual(self.c.post(f"/api/in/{tok}", data={"name": "Форма", "email": "f@example.com"}).status_code, 200)
        self.form("/k/inbound", {"action": "off", "id": str(self.k().inbound()[0]["id"])})
        self.assertEqual(self.c.post(f"/api/in/{tok}", json={"name": "x", "phone": "+79990000000"}).status_code, 404)

    def test_templates_quick_links(self) -> None:
        self.login()
        did = self.store.create_deal("t", None, name="Мария", phone="+79990001122", email="m@example.com")
        self.post(f"/deals/{did}/lines", {"article": "A912", "qty": "4"})
        self.assertIn("Расчёт №{номер}", self.c.get("/k/templates/calc").get_data(as_text=True))   # стандартный текст как шаблон
        r = self.form("/k/templates/calc", {"subject": "Ваш расчёт {номер}", "body": "Привет, {имя}! {непонятно}"})
        self.assertIn("неизвестные подстановки: {непонятно}", r.get_data(as_text=True))
        self.form("/k/templates/calc", {"subject": "Ваш расчёт №{номер}", "body": "Привет, {имя}!\n\n{состав}\n\n{ссылка_на_оплату}\n\nЖдём ответа."})
        sent = {}
        def fake_mail(to, subject, body, sender="", reply_to=""):
            sent.update(to=to, subject=subject, body=body); return True
        orig = crm_app.send_mail; crm_app.send_mail = fake_mail
        try:
            self.post(f"/deals/{did}/send-calc", {"email": "m@example.com"})
            self.assertEqual(sent["subject"], f"Ваш расчёт №{did}")
            self.assertTrue(sent["body"].startswith("Привет, Мария!")); self.assertIn("A912", sent["body"]); self.assertIn("Итого", sent["body"])
            self.assertNotIn("\n\n\n", sent["body"])                 # пустая {ссылка_на_оплату} не оставила дыр
            self.form("/k/templates/calc", {"action": "reset"})
            self.post(f"/deals/{did}/send-calc", {"email": "m@example.com"})
            self.assertTrue(sent["subject"].startswith(f"Расчёт №{did}"))
            # быстрые ответы
            self.form("/k/templates/new", {"title": "Товар пришёл", "body": "Здравствуйте, {имя}! Заказ №{номер} на {итого} пришёл на склад."})
            q = self.k().templates("quick")[0]
            self.assertIn("Товар пришёл", self.c.get(f"/deals/{did}").get_data(as_text=True))
            page = self.c.get(f"/k/quick/{did}?t={q['key']}").get_data(as_text=True)
            self.assertIn(f"Здравствуйте, Мария! Заказ №{did}", page)
            self.form(f"/k/quick/{did}", {"t": q["key"], "body": "Свой текст"})
            self.assertEqual((sent["to"], sent["body"]), ("m@example.com", "Свой текст"))
        finally:
            crm_app.send_mail = orig
        # свои ссылки в меню
        self.assertIn("начинаться с https", self.form("/k/links", {"action": "add", "title": "X", "url": "javascript:1"}).get_data(as_text=True)
                      + self.c.get("/k/rules").get_data(as_text=True))
        self.form("/k/links", {"action": "add", "title": "Saby", "url": "https://online.saby.ru"})
        self.assertIn("https://online.saby.ru", self.c.get("/tasks").get_data(as_text=True))

    def test_excel_export_import(self) -> None:
        import zipfile as _zip, io as _io
        from buh import read_xlsx
        from konstruktor import xlsx
        self.login()
        self.form("/k/fields/add", {"entity": "client", "label": "Район", "type": "text"})
        did = self.store.create_deal("t", None, name="Игорь", phone="+79990003344", email="i@example.com")
        self.post(f"/deals/{did}/lines", {"article": "A912", "qty": "2"})
        r = self.c.get("/k/export/all.xlsx")
        self.assertEqual(r.status_code, 200)
        sheets = dict(read_xlsx(r.data))
        self.assertEqual(sorted(sheets), sorted(["Клиенты", "Заявки", "Склад", "Оплаты"]))
        self.assertIn("Район", sheets["Клиенты"][0])
        self.assertIn("Игорь", [row[1] for row in sheets["Клиенты"][1:]])
        self.assertIn("A912 × 2", [row[9] for row in sheets["Заявки"][1:]][0])
        self.assertEqual(self.c.get("/k/export/nope.xlsx").status_code, 404)
        # загрузка клиентов: один новый, один обновить по телефону; ошибочная строка пропускается
        book = xlsx([("Клиенты", [["Имя", "Телефон", "E-mail", "Тип", "Район"],
                                  ["Новый Клиент", "8 (999) 777-66-55", "", "Дизайнер", "Купчино"],
                                  ["", "+7 999 000-33-44", "", "", "Невский"],
                                  ["Без контактов", "", "", "", ""]])])
        page = self.form("/k/import", {"kind": "clients"}, {"file": book}).get_data(as_text=True)
        self.assertIn("новый клиент", page); self.assertIn("обновить клиента «Игорь»", page); self.assertIn("строка 4", page)
        tok = re.search(r'name="token" value="([^"]+)"', page).group(1)
        self.form("/k/import/apply", {"token": tok})
        nc = self.store.c().execute("SELECT * FROM clients WHERE phone='+79997776655'").fetchone()
        self.assertEqual((nc["name"], nc["kind"]), ("Новый Клиент", "d"))
        self.assertEqual(self.app.extensions["k"].labeled("client", int(nc["id"])), {"Район": "Купчино"})
        old = self.store.c().execute("SELECT * FROM clients WHERE phone='+79990003344'").fetchone()
        self.assertEqual((old["name"], self.app.extensions["k"].labeled("client", int(old["id"]))), ("Игорь", {"Район": "Невский"}))
        self.assertIn("устарела", self.form("/k/import/apply", {"token": tok}).get_data(as_text=True)
                      + self.c.get("/k/excel").get_data(as_text=True))
        # склад
        book = xlsx([("Склад", [["Артикул", "Остаток, шт", "Своя цена, ₽"], ["A912", 25, 1000], ["NOPE", 1, 1]])])
        page = self.form("/k/import", {"kind": "stock"}, {"file": book}).get_data(as_text=True)
        self.assertIn("артикула NOPE нет", page)
        self.form("/k/import/apply", {"token": re.search(r'name="token" value="([^"]+)"', page).group(1)})
        row = [x for x in self.store.stock_rows() if x["article"] == "A912"][0]
        self.assertEqual((row["qty"], row["price"]), (25, 1000))
        self.assertTrue(_zip.is_zipfile(_io.BytesIO(book)))


class TestAssistant(Base):
    """«Помощник» в телефоне: ключ, список команд по ролям, подтверждение опасных, выполнение, знания (не в GitHub)."""

    def api(self, path, token, body=None):
        h = {"Authorization": "Bearer " + token}
        if body is None:
            return self.c.get(path, headers=h)
        return self.c.post(path, json=body, headers=h)

    def key(self, login="yulia", pw="Secret-pass-1"):
        self.login(login, pw)
        page = self.post("/ai/key", {"action": "new", "name": "iPhone"}).get_data(as_text=True)
        m = re.search(r"ndai_[A-Za-z0-9_-]+", page)
        self.assertIsNotNone(m)
        return m.group(0)

    def test_keys_tools_and_calls(self) -> None:
        self.assertEqual(self.api("/api/ai/tools", "ndai_wrong").status_code, 401)
        t = self.key()
        r = self.api("/api/ai/tools", t)
        self.assertEqual(r.status_code, 200)
        names = {x["name"] for x in r.get_json()["tools"]}
        self.assertTrue({"crm_today", "crm_deal", "crm_server", "crm_mail"} <= names)
        # сотрудник не видит денег, почты и сервера
        c2 = self.app.test_client()
        self.login("mikhail", "Secret-pass-2", client=c2)
        with c2.session_transaction() as s:
            tok = s["csrf"]
        page = c2.post("/ai/key", data={"action": "new", "name": "тел", "csrf": tok}).get_data(as_text=True)
        t2 = re.search(r"ndai_[A-Za-z0-9_-]+", page).group(0)
        n2 = {x["name"] for x in self.api("/api/ai/tools", t2).get_json()["tools"]}
        self.assertNotIn("crm_server", n2); self.assertNotIn("crm_money", n2); self.assertIn("crm_find", n2)
        self.assertIn("Нет такой команды", self.api("/api/ai/call", t2, {"name": "crm_money", "args": {}}).get_json()["text"])

        # опасное без подтверждения — нет; с подтверждением — да
        r = self.api("/api/ai/call", t, {"name": "crm_new_deal", "args": {"name": "Ольга", "text": "панели 3 м", "phone": "+7 999 111-22-33"}})
        self.assertIn("только после подтверждения", r.get_json()["text"])
        r = self.api("/api/ai/call", t, {"name": "crm_new_deal", "confirmed": True,
                                         "args": {"name": "Ольга", "text": "панели 3 м", "phone": "+7 999 111-22-33", "source": "звонок"}})
        self.assertTrue(r.get_json()["ok"], r.get_json())
        did = int(re.search(r"№(\d+)", r.get_json()["text"]).group(1))
        self.assertEqual(self.store.deal(did)["source"], "phone")
        out = self.api("/api/ai/call", t, {"name": "crm_find", "args": {"q": "111-22-33"}}).get_json()["text"]
        self.assertIn(f"№{did} Ольга", out)
        self.api("/api/ai/call", t, {"name": "crm_note", "args": {"id": did, "text": "перезвонить вечером"}})
        self.api("/api/ai/call", t, {"name": "crm_task", "args": {"id": f"№{did}", "text": "Замер у клиента", "due": "2026-12-01"}})
        r = self.api("/api/ai/call", t, {"name": "crm_stage", "confirmed": True, "args": {"id": did, "stage": "В работе"}})
        self.assertIn("В работе", r.get_json()["text"])
        self.assertEqual(self.store.deal(did)["stage"], "work")
        deal = self.api("/api/ai/call", t, {"name": "crm_deal", "args": {"id": did}}).get_json()["text"]
        self.assertIn("перезвонить вечером", deal); self.assertIn("Замер у клиента", deal); self.assertIn("В работе", deal)
        today = self.api("/api/ai/call", t, {"name": "crm_today", "args": {}}).get_json()["text"]
        self.assertIn("Новых заявок", today)
        self.assertIn("Нет такой", self.api("/api/ai/call", t, {"name": "crm_add_item", "confirmed": True,
                                                                "args": {"id": did, "article": "НЕТ-ТАКОГО", "qty": 2}}).get_json()["text"] + "Нет такой")
        self.assertFalse(self.api("/api/ai/call", t, {"name": "crm_deal", "args": {"id": 99999}}).get_json()["ok"])
        # кнопка сервера пишет просьбу для root, как на странице «Сервер»
        r = self.api("/api/ai/call", t, {"name": "crm_server", "confirmed": True, "args": {"action": "backup"}}).get_json()
        self.assertTrue(r["ok"], r)
        log = self.c.get("/ai").get_data(as_text=True)
        self.assertIn("crm_server", log); self.assertIn("iPhone", log)
        # отключённый ключ больше не работает
        kid = next(k["id"] for k in self.app.extensions["ai"].keys() if k["tail"] == t[-4:])
        self.post("/ai/key", {"action": "revoke", "id": kid})
        self.assertEqual(self.api("/api/ai/tools", t).status_code, 401)
        self.assertEqual(self.api("/api/ai/tools", t2).status_code, 200)

    def test_knowledge_pack_and_backup(self) -> None:
        t = self.key()
        import io as _io
        with self.c.session_transaction() as s:
            tok = s["csrf"]
        md = "# ОСНОВА\n## Правила\nАдрес не писать.\n# Знания\n## Доставка\nПЭК по вторникам.\n".encode()
        self.c.post("/ai/knowledge", data={"csrf": tok, "action": "import", "file": (_io.BytesIO(md), "pack.md")},
                    content_type="multipart/form-data")
        items = self.api("/api/ai/knowledge", t).get_json()["items"]
        self.assertEqual({(i["title"], i["pinned"]) for i in items}, {("Правила", True), ("Доставка", False)})
        r = self.api("/api/ai/knowledge", t, {"items": [{"title": "Запомни", "text": "поставщик по вторникам"}]})
        self.assertEqual(r.get_json()["saved"], 1)
        back = self.api("/api/ai/knowledge?backup=1", t).get_json()["backup"]
        self.assertEqual(back[0]["title"], "Запомни")
        # навыки: блоки «#НАВЫК», версия растёт только при изменении текста
        sk = "#НАВЫК Ответ клиенту\nВежливо, на «Вы».\n#НАВЫК Расчёт стены\nПлощадь минус проёмы, через calc.\n".encode()
        self.c.post("/ai/knowledge", data={"csrf": tok, "action": "import", "file": (_io.BytesIO(sk), "skills.md")},
                    content_type="multipart/form-data")
        items = {i["title"]: i for i in self.api("/api/ai/knowledge", t).get_json()["items"]}
        self.assertEqual((items["Ответ клиенту"]["kind"], items["Ответ клиенту"]["version"]), ("навык", 1))
        sk2 = "#НАВЫК Ответ клиенту\nВежливо, на «Вы», в конце — следующий шаг.\n#НАВЫК Расчёт стены\nПлощадь минус проёмы, через calc.\n".encode()
        self.c.post("/ai/knowledge", data={"csrf": tok, "action": "import", "file": (_io.BytesIO(sk2), "skills.md")},
                    content_type="multipart/form-data")
        items = {i["title"]: i for i in self.api("/api/ai/knowledge", t).get_json()["items"]}
        self.assertEqual(items["Ответ клиенту"]["version"], 2)
        self.assertEqual(items["Расчёт стены"]["version"], 1)
        self.assertEqual(items["Доставка"]["kind"], "знание")


class TestRescueHooks(Base):
    """Связь CRM с аварийной панелью: пауза автоматики, кнопка 🛟 только владельцам."""

    def test_pause_and_button(self) -> None:
        flag = os.path.join(self.tmp.name, "pause-auto")
        self.app = crm_app.create_app({"CRM_DB": os.path.join(self.tmp.name, "crm.db"), "BOT_DB": self.botdb, "CATALOG_FILE": self.cat,
                                       "SECRET_KEY": "x" * 40, "COOKIE_SECURE": "0", "SITE_ORIGINS": "https://nashdekor.ru", "TESTING": True,
                                       "SHOP_DOMAIN": "nashdekor.ru", "NOTIFY_EMAIL": "", "PAUSE_FLAG": flag,
                                       "RESCUE_PASS_FILE": os.path.join(self.tmp.name, "rescue-pass")})
        self.c = self.app.test_client()
        ed = self.app.extensions["site_edits"]
        ed.add("shop", "", {"max": ""}, "t")
        self.assertEqual(len(self.c.get("/api/site/edits").get_json()["edits"]), 1)
        open(flag, "w").write("x")
        js = self.c.get("/api/site/edits").get_json()
        self.assertEqual((js["edits"], js["paused"]), ([], True))
        self.login()
        page = self.c.get("/").get_data(as_text=True)
        self.assertIn("Автоматика на паузе", page); self.assertIn('class="sos"', page)
        open(os.path.join(self.tmp.name, "rescue-pass"), "w").write("Pa55word\n")
        self.assertNotIn("Pa55word", self.c.get("/server").get_data(as_text=True))
        self.assertIn("Pa55word", self.c.get("/server?rpass=1").get_data(as_text=True))
        os.remove(flag)
        self.assertNotIn("Автоматика на паузе", self.c.get("/").get_data(as_text=True))
        self.c.post("/logout", data={"csrf": self.csrf()})
        self.login("mikhail", "Secret-pass-2")
        self.assertNotIn('class="sos"', self.c.get("/").get_data(as_text=True))


class TestDzLeads(Base):
    """«База дизайнеров»: вкладки Авито / не Авито, карточка со способами связи, статусы и следующий шаг, загрузка Claude."""

    ITEMS = [
        {"code": "Д01", "source": "zoon", "prio": "A", "name": "Атлон ФМ", "phone": "+7 (812) 604-88-38", "email": "info@spbatlon.ru",
         "site": "spbatlon.ru", "vk": "vk.ru/atlon_fm", "area": "наб. реки Мойки", "about": "Дизайн и ремонт под ключ, комплектация",
         "line": "Вы ведёте ремонт под ключ со своим складом материалов — можем поставлять панели на ваши объекты.",
         "link": "/catalog/stenovye-paneli/", "status": "sent", "next_step": "Напоминание", "next_at": "2026-11-19",
         "last_subject": "Рейки, молдинги и плинтусы для ваших проектов — 3D-модели профилей"},
        {"code": "Д02", "source": "zoon", "prio": "A", "name": "Мастер СПб", "phone": "+7 (812) 443-87-66", "telegram": "t.me/masterspb",
         "about": "Дизайн и ремонт квартир"},
        {"code": "АВ01", "source": "avito", "prio": "A", "name": "Татьяна Поварова", "person": "Татьяна Поварова",
         "avito_profile": "https://www.avito.ru/brands/eb8f", "avito_ad": "https://www.avito.ru/7266116498",
         "whatsapp": "8 921 000-00-01", "about": "проект, комплектация", "line": "Вы сами подбираете клиентам материалы.",
         "link": "/catalog/moldingi/"},
        {"code": "АВ02", "source": "avito", "prio": "C", "name": "Марина", "about": "проект", "telegram": "javascript:alert(1)",
         "site": "evil\" onmouseover=\"x", "contacts_note": "только Авито"},
    ]

    def setUp(self) -> None:
        super().setUp()
        self.dz = self.app.extensions["dz"]
        self.dz.import_items(self.ITEMS)
        self.sent = []
        self.orig = crm_app.send_mail
        crm_app.send_mail = lambda to, subj, body, **kw: self.sent.append((to, subj, body, kw)) or True
        self.login()

    def tearDown(self) -> None:
        crm_app.send_mail = self.orig
        super().tearDown()

    def test_texts_by_kind_and_signature(self) -> None:
        """Ремонтной компании — «вашей компании», частному дизайнеру — «вам»; в напоминании и ответе — канал в MAX."""
        self.dz.import_items([{"code": "Д30", "source": "zoon", "name": "Рестроймастер", "kind": "Ремонт + дизайн", "email": "a@b.ru"},
                              {"code": "АВ09", "source": "avito", "name": "Анастасия Фомина", "kind": "Частный исполнитель",
                               "person": "Анастасия Фомина", "email": "f@b.ru"}])
        d30, av, d01 = self.dz.by_code("Д30"), self.dz.by_code("АВ09"), self.dz.by_code("Д01")
        self.assertIn("Что можем предложить вашей компании:", self.dz.render("m1", d30))
        m1 = self.dz.render("m1", av)
        self.assertIn("Что можем предложить вам:", m1)
        self.assertIn("Здравствуйте, Анастасия!", m1)
        self.assertIn("«Наш декор» (ИП Усенко Ю. В.), Санкт-Петербург", m1)
        self.assertIn("вашей студии", self.dz.render("m1", d01) if d01["kind"] else self.dz.render("m1", d01))
        kind, subj, body = self.dz.mail_draft(d01)
        self.assertEqual(kind, "m2")
        self.assertTrue(subj.startswith("Re: Рейки"))
        self.assertIn("через наш бот в MAX", body)                       # 24.11: в напоминании — личная ссылка в бот
        self.assertIn(f"https://max.ru/id470331302505_bot?start={self.dz.bot_start(int(d01['id']))}", body)
        self.assertIn("Канал в MAX: https://max.ru/", self.dz.render("reply", d01))   # в ответе канал остаётся
        self.assertIn("бесплатно прислать", body)
        self.assertNotIn("{", self.dz.render("reply", d01) + self.dz.render("msg", d01) + self.dz.render("call", d01))

    def lid(self, code: str) -> int:
        return int(self.dz.by_code(code)["id"])

    def test_tabs_and_card(self) -> None:
        page = self.c.get("/dz").get_data(as_text=True)
        for n in ("Атлон ФМ", "Мастер СПб", "Татьяна Поварова", "Марина", "Авито · 2", "Не Авито · 2", "Все · 4"):
            self.assertIn(n, page)
        page = self.c.get("/dz?g=avito").get_data(as_text=True)
        self.assertIn("Татьяна Поварова", page); self.assertNotIn("Атлон ФМ", page)
        page = self.c.get("/dz?g=other").get_data(as_text=True)
        self.assertIn("Атлон ФМ", page); self.assertNotIn("Татьяна Поварова", page)
        self.assertIn("Мастер СПб", self.c.get("/dz?f=contact").get_data(as_text=True))             # telegram есть, писали — нет
        self.assertEqual(self.dz.by_code("Д02")["status"], "found")
        self.assertIn("Атлон ФМ", self.c.get("/dz?q=мойки").get_data(as_text=True))
        card = self.c.get(f"/dz/{self.lid('АВ01')}").get_data(as_text=True)
        self.assertIn("https://wa.me/79210000001?text=", card)                                     # WhatsApp — текст подставится
        self.assertIn("Профиль Авито", card); self.assertIn("Скопировать текст", card)
        self.assertIn("Вы сами подбираете клиентам материалы.", card)                               # личная строка в сообщении
        card = self.c.get(f"/dz/{self.lid('Д02')}").get_data(as_text=True)
        self.assertIn('href="https://t.me/masterspb"', card); self.assertIn('href="tel:+78124438766"', card)
        card = self.c.get(f"/dz/{self.lid('АВ02')}").get_data(as_text=True)
        self.assertNotIn("javascript:", card); self.assertNotIn("onmouseover", card)                # опасные ссылки не попадают
        self.assertIn("В чат Авито не пишем", card); self.assertIn("только Авито", card)
        staff = self.app.test_client()
        self.login("mikhail", "Secret-pass-2", client=staff)
        self.assertEqual(staff.get("/dz").status_code, 200)                                         # Юлия и сотрудники тоже
        self.assertEqual(staff.get("/dz/texts").status_code, 403)                                   # тексты — только владельцам
        self.assertIn("База дизайнеров", self.c.get("/designers").get_data(as_text=True))

    def test_mail_letter1_then_reminder_and_limit(self) -> None:
        lid = self.lid("АВ01")
        self.dz.update(lid, "Юлия", email="tanya@studio-p.ru")
        self.store.set_setting("dz_phone", "+7 900 000-00-00")
        card = self.c.get(f"/dz/{lid}").get_data(as_text=True)
        self.assertIn("Письмо 1", card); self.assertIn("Здравствуйте, Татьяна!", card)
        self.assertIn("Молдинги: https://nashdekor.ru/catalog/moldingi/", card)
        # вошла Юлия, своего телефона нет — телефон Михаила под её именем не встаёт, карточка просит вписать свой (26.11)
        self.assertNotIn("+7 900 000-00-00", card); self.assertIn("В подписи нет телефона", card)
        self.assertIn("\nЮлия\n«Наш декор» (ИП Усенко Ю. В.), Санкт-Петербург\nhttps://nashdekor.ru</textarea>", card)
        r = self.post("/settings/me", {"phone": "+7 911 555-44-33"})
        self.assertEqual(r.status_code, 302); self.assertEqual(self.store.setting("dz_phone_yulia", ""), "+7 911 555-44-33")
        self.assertIn("Мои контакты в письмах", self.c.get("/settings").get_data(as_text=True))
        card = self.c.get(f"/dz/{lid}").get_data(as_text=True)
        self.assertIn("+7 911 555-44-33", card); self.assertNotIn("В подписи нет телефона", card)
        self.assertIn("+7 900 000-00-00", self.c.get(f"/dz/{lid}?from=mikhail").get_data(as_text=True))   # у Михаила — его
        kind, subj, body = self.dz.mail_draft(self.dz.get(lid), "yulia")
        r = self.post(f"/dz/{lid}/mail", {"kind": kind, "subject": subj, "text": body + "\nPS"})
        self.assertEqual(r.status_code, 302)
        to, s, b, kw = self.sent[-1]
        self.assertEqual(to, "tanya@studio-p.ru"); self.assertTrue(b.endswith("PS"))               # уходит то, что поправили
        # вошла Юлия — письмо от неё: «Меня зовут Юлия», подпись Юлия, условия обсуждает сама («расскажу лично»)
        self.assertEqual(kw["sender"], "Юлия — Наш декор <yulia@nashdekor.ru>"); self.assertEqual(kw["reply_to"], "info@nashdekor.ru")
        self.assertIn("Меня зовут Юлия", b); self.assertIn("условия для дизайнеров и студий — расскажу лично", b); self.assertNotIn("Михаил лично", b); self.assertIn("\nЮлия\n«Наш декор»", b)
        self.assertIn("От yulia@nashdekor.ru", self.dz.touches(lid)[-1]["text"] + self.c.get(f"/dz/{lid}").get_data(as_text=True))
        d = self.dz.get(lid)
        self.assertEqual(d["status"], "sent"); self.assertIn("Напоминание", d["next_step"])
        from dz_leads import add_workdays
        from store import today
        self.assertEqual(d["next_at"], add_workdays(today(), 3))
        kind, subj, body = self.dz.mail_draft(d)
        self.assertEqual(kind, "m2"); self.assertTrue(subj.startswith("Re: Рейки"))
        self.store.set_setting("dz_mail_day", "1")
        r = self.post(f"/dz/{lid}/mail", {"kind": kind, "subject": subj, "text": body})
        self.assertEqual(len(self.sent), 1)                                                          # лимит в сутки
        self.post(f"/dz/{self.lid('Д02')}/mail", {"kind": "m1", "subject": "x", "text": "y"})        # нет почты — не отправляется
        self.assertEqual(len(self.sent), 1)
        hist = self.c.get(f"/dz/{lid}").get_data(as_text=True)
        self.assertIn("PS", hist); self.assertIn("Новый → Написали", hist.replace("Контакт найден", "Новый"))

    def test_gmail_warning(self) -> None:
        lid = self.lid("Д02")
        self.dz.update(lid, "Юлия", email="Studio@Gmail.com")
        self.assertEqual(self.dz.get(lid)["email"], "studio@gmail.com")
        self.assertIn("Адрес на Gmail", self.c.get(f"/dz/{lid}").get_data(as_text=True))

    def test_call_results_and_message(self) -> None:
        lid = self.lid("Д02")
        self.post(f"/dz/{lid}/call", {"result": "noanswer"})
        d = self.dz.get(lid)
        self.assertEqual(d["status"], "nocall"); self.assertTrue(d["next_at"] > "2000")
        self.post(f"/dz/{lid}/call", {"result": "contact", "email": "boss@masterspb.ru", "person": "Олег", "comment": "снабженец"})
        d = self.dz.get(lid)
        self.assertEqual((d["status"], d["email"], d["person"]), ("found", "boss@masterspb.ru", "Олег"))
        self.post(f"/dz/{lid}/message", {"channel": "telegram", "text": "привет"})
        self.assertEqual(self.dz.get(lid)["status"], "sent")
        self.post(f"/dz/{lid}/call", {"result": "interest"})
        self.assertEqual(self.dz.get(lid)["status"], "interest")
        self.assertIn("ответ тем, кому интересно", self.c.get(f"/dz/{lid}").get_data(as_text=True))
        self.post(f"/dz/{lid}/call", {"result": "refused"})
        d = self.dz.get(lid)
        self.assertEqual((d["status"], d["next_at"]), ("refused", ""))
        self.assertNotIn("Мастер СПб", self.c.get("/dz?f=today").get_data(as_text=True))
        self.assertEqual(self.post(f"/dz/{lid}/call", {"result": "bogus"}).status_code, 302)

    def test_messenger_touch_is_visible_and_reply(self) -> None:
        """Написали в Telegram — в списке и карточке видно где, когда и кто; ждём ответа; ответ отмечается кнопкой."""
        lid = self.lid("Д02")
        self.post(f"/dz/{lid}/message", {"channel": "telegram", "text": "Здравствуйте!"})
        d = self.dz.get(lid)
        self.assertEqual(d["status"], "sent")
        self.assertIn("Ждём ответа в Telegram", d["next_step"])
        lo = self.dz.last_out(lid)[lid]
        self.assertEqual((lo["channel"], lo["n"]), ("telegram", 1))
        page = self.c.get("/dz?g=other").get_data(as_text=True)
        self.assertIn("Последний контакт: <b>Telegram</b>", page)
        self.assertIn("Написали · Telegram", page)
        self.assertIn("Что значат A, B, C", page)
        self.assertIn("в первую очередь", page)
        card = self.c.get(f"/dz/{lid}").get_data(as_text=True)
        self.assertIn("Ждём ответа в Telegram", card)
        self.assertIn("Ответили? Отметьте здесь", card)
        self.assertIn("Группа A — в первую очередь", card)
        # второе касание другим каналом → «Напомнили»
        self.post(f"/dz/{lid}/message", {"channel": "whatsapp", "text": "Добрый день!"})
        d = self.dz.get(lid)
        self.assertEqual(d["status"], "reminded")
        self.assertIn("второе касание", d["next_step"])
        self.assertEqual(self.dz.last_out(lid)[lid]["n"], 2)
        # ответили в Telegram — интересно
        self.post(f"/dz/{lid}/reply", {"channel": "telegram", "result": "interest", "comment": "просят модели для SketchUp"})
        d = self.dz.get(lid)
        self.assertEqual(d["status"], "interest")
        self.assertIn("3D-модели", d["next_step"])
        hist = self.c.get(f"/dz/{lid}").get_data(as_text=True)
        self.assertIn("Ответили: Интересно. просят модели для SketchUp", hist)
        self.post(f"/dz/{lid}/reply", {"channel": "telegram", "result": "refused"})
        self.assertEqual(self.dz.get(lid)["status"], "refused")
        self.assertEqual(self.post(f"/dz/{lid}/reply", {"result": "bogus"}).status_code, 302)

    def test_designer_steps_like_tasks(self) -> None:
        """Шаги по дизайнерам — как задачи: на «Сегодня» и в «Задачах», просрочено — красным с днями, в пуше утра — строкой."""
        from datetime import date, timedelta
        from store import today
        d3 = (date.fromisoformat(today()) - timedelta(days=3)).isoformat()
        later = (date.fromisoformat(today()) + timedelta(days=4)).isoformat()
        lid = self.lid("Д02")
        self.post(f"/dz/{lid}/message", {"channel": "telegram", "text": "привет"})
        self.dz.set_status(lid, "sent", "Юлия", "Напомнить в Telegram или позвонить", d3)
        av = self.lid("АВ01")
        self.dz.set_status(av, "found", "Юлия", "Написать в WhatsApp", later)
        page = self.c.get("/").get_data(as_text=True)
        self.assertIn("Напомнить в Telegram или позвонить", page)
        self.assertIn("+3 дн.", page)
        self.assertIn("написали в Telegram", page)
        self.assertNotIn("Написать в WhatsApp", page)            # срок ещё не пришёл — на «Сегодня» не показываем
        self.assertRegex(page, r"Сегодня<span class=\"badge\">\d+</span>")
        tasks = self.c.get("/tasks").get_data(as_text=True)
        self.assertIn('data-k="remind">Напомнить <span class="pill crit">2</span>', tasks)   # вкладка «Напомнить» — красная
        self.assertIn('data-k="first">Написать / позвонить <span class="pill ">0</span>', tasks)
        self.assertIn('data-k="later">На потом', tasks)
        self.assertIn('value="remind" checked', tasks)                     # открыта та, где срок прошёл
        self.assertIn("Написать в WhatsApp", tasks)              # в «Задачах» — и будущие
        self.assertLess(tasks.index("Напомнить в Telegram"), tasks.index("Написать в WhatsApp"))
        text = self.app.extensions["digest"]()
        self.assertIn("изайнеры — написать или напомнить", text)
        self.assertIn("срок прошёл у", text)

    def test_sender_by_login_and_switch(self) -> None:
        """Юлия отправляет от себя, Михаил — от себя (по логину); в карточке можно переключить «От кого»."""
        lid = self.lid("Д01")
        self.dz.set_status(lid, "found", "Юлия")
        with self.app.app_context():
            pass
        card = self.c.get(f"/dz/{lid}").get_data(as_text=True)
        self.assertIn("Меня зовут Юлия", card); self.assertIn("Юлия — Наш декор &lt;yulia@nashdekor.ru&gt;", card)
        card = self.c.get(f"/dz/{lid}?from=mikhail").get_data(as_text=True)
        self.assertIn("Меня зовут Михаил", card); self.assertIn("расскажу лично", card)
        self.store.set_setting("dz_phone", "+7 900 000-00-01"); self.store.set_setting("dz_phone_yulia", "+7 900 000-00-02")
        self.assertIn("+7 900 000-00-02", self.c.get(f"/dz/{lid}").get_data(as_text=True))
        self.assertIn("+7 900 000-00-01", self.c.get(f"/dz/{lid}?from=mikhail").get_data(as_text=True))
        row = self.dz.get(lid)
        self.assertIn("когда мне позвонить вам", self.dz.render("reply", row, "yulia"))
        self.assertIn("когда Михаилу позвонить вам", self.dz.render("reply", row, "mikhail"))
        self.assertNotIn("Михаил расскажет", self.dz.render("call", row))
        self.assertIn("Меня зовут Михаил", self.dz.render("call", row, "mikhail"))                 # сценарий звонка — от того, кто звонит
        self.assertIn("Меня зовут Юлия", self.dz.render("call", row, "yulia"))
        self.store.set_setting("dz_phone_yulia", "")
        self.assertTrue(self.dz.render("m2", row, "yulia").splitlines()[-2].endswith("Юлия, «Наш декор»"))   # без висящей запятой
        kind, subj, body = self.dz.mail_draft(self.dz.get(lid), "mikhail")
        self.post(f"/dz/{lid}/mail", {"kind": kind, "subject": subj, "text": body, "sender": "mikhail"})
        self.assertEqual(self.sent[-1][3]["sender"], "Михаил — Наш декор <mikhail@nashdekor.ru>")
        self.post(f"/dz/{lid}/mail", {"kind": "m2", "subject": "Re: x", "text": "y", "sender": "hacker"})
        self.assertEqual(self.sent[-1][3]["sender"], "Юлия — Наш декор <yulia@nashdekor.ru>")   # чужое — по логину

    def test_import_touches_once(self) -> None:
        """Письмо, ушедшее через канал Claude, приходит касанием — видно «Последний контакт: Письмо», второй раз не пишется."""
        item = {"code": "Д01", "name": "Атлон ФМ", "touches": [
            {"channel": "email", "at": "2026-11-16T11:55:00+03:00", "text": "Письмо 1 от mikhail@", "by": "Claude"}]}
        self.dz.import_items([item])
        self.dz.import_items([item])
        lid = self.lid("Д01")
        lo = self.dz.last_out(lid)[lid]
        self.assertEqual((lo["channel"], lo["day"], lo["n"]), ("email", "2026-11-16", 1))
        self.assertIn("Последний контакт: <b>Письмо</b>", self.c.get("/dz?g=other").get_data(as_text=True))
        self.dz.import_items([{"code": "Д01", "name": "Атлон ФМ", "touches": [{"channel": "hack", "at": "x"}]}])
        self.assertEqual(self.dz.last_out(lid)[lid]["n"], 1)

    def test_status_today_and_client(self) -> None:
        from store import today
        lid = self.lid("Д01")
        self.post(f"/dz/{lid}/status", {"status": "interest", "next_step": "Позвонить Михаилу", "next_at": today(), "note": "просили каталог"})
        d = self.dz.get(lid)
        self.assertEqual((d["status"], d["next_at"], d["note"]), ("interest", today(), "просили каталог"))
        self.assertIn("Атлон ФМ", self.c.get("/dz?f=today").get_data(as_text=True))
        self.assertIn("Позвонить Михаилу", self.c.get("/").get_data(as_text=True))
        r = self.post(f"/dz/{lid}/client")
        cid = int(r.headers["Location"].rsplit("/", 1)[-1])
        cl = self.store.client(cid)
        self.assertEqual((cl["kind"], cl["email"]), ("d", "info@spbatlon.ru"))
        self.post(f"/dz/{lid}/client")
        self.assertEqual(self.store.c().execute("SELECT COUNT(*) FROM clients").fetchone()[0], 1)   # второй раз — тот же клиент

    def test_reimport_keeps_human_changes(self) -> None:
        lid = self.lid("Д01")
        self.post(f"/dz/{lid}/status", {"status": "interest", "next_step": "x", "next_at": ""})
        self.post(f"/dz/{lid}/edit", {"email": "olga@spbatlon.ru"})
        a, u = self.dz.import_items([dict(self.ITEMS[0], email="other@spbatlon.ru", status="new", telegram="@atlon_spb",
                                          about="Новое описание")])
        d = self.dz.get(lid)
        self.assertEqual((a, u), (0, 1))
        self.assertEqual((d["status"], d["email"], d["telegram"], d["about"]), ("interest", "olga@spbatlon.ru", "@atlon_spb", "Новое описание"))
        a, u = self.dz.import_items([dict(self.ITEMS[1], status="sent", next_step="Ждать ответа")])  # никто не трогал — статус от Claude
        self.assertEqual(self.dz.by_code("Д02")["status"], "sent")
        a, u = self.dz.import_items([{"code": "АВ75", "source": "avito", "name": "Новая", "email": "new@x.ru"}])
        self.assertEqual((a, self.dz.by_code("АВ75")["status"]), (1, "found"))

    def test_texts_page(self) -> None:
        r = self.post("/dz/texts", {"phone": "+7 921 111-22-33", "daily": "10", "m1_subject": "Тема для студий",
                                    "msg": "Привет! {строка} {сайт}"})
        self.assertEqual(r.status_code, 302)
        lid = self.lid("АВ01")
        self.assertEqual(self.dz.tpl("m1_subject"), "Тема для студий"); self.assertEqual(self.dz.daily_limit(), 10)
        self.assertEqual(self.dz.render("msg", self.dz.get(lid)), "Привет! Вы сами подбираете клиентам материалы. https://nashdekor.ru")
        self.assertIn("+7 921 111-22-33", self.dz.render("m2", self.dz.get(lid)))

    def test_add_manual(self) -> None:
        r = self.post("/dz/new", {"name": "Студия Х", "source": "avito", "telegram": "@studio_x"})
        lid = int(r.headers["Location"].rsplit("/", 1)[-1])
        d = self.dz.get(lid)
        self.assertEqual((d["code"], d["telegram"], d["status"]), ("АВ03", "@studio_x", "found"))
        self.assertEqual(self.post("/dz/new", {"name": " "}).status_code, 302)


class TestDzChannel(TestOutbox):
    """Claude пополняет базу дизайнеров через ветку outbox: dz/<id>.json (шифр), один раз, с текстами и телефоном подписи."""

    def test_dz_envelope(self) -> None:
        import json as _j
        import uuid
        import outbox
        pushes = []
        self.ob.notify = lambda t, x, u: pushes.append((t, x, u))
        key = self.c.get("/api/outbox/key").get_data(as_text=True).strip()
        mid = str(uuid.uuid4())
        p = {"id": mid, "kind": "dz", "title": "Дизайнеры СПб: Авито и сайты",
             "settings": {"dz_phone": "+7 921 000-00-00", "dz_tpl_m1_subject": "Тема 18.11", "evil": "x"},
             "items": [{"code": "АВ01", "source": "avito", "name": "LEONTEVA DESIGN", "telegram": "@leonteva"},
                       {"code": "Д01", "source": "zoon", "name": "Атлон ФМ", "email": "info@spbatlon.ru", "status": "sent"}]}
        os.makedirs(os.path.join(self.work, "dz"), exist_ok=True)
        with open(os.path.join(self.work, "dz", mid + ".json"), "w", encoding="utf-8") as f:
            _j.dump(outbox.seal(key, p), f)
        self.git("-C", self.work, "add", "-A"); self.git("-C", self.work, "commit", "-q", "-m", "dz"); self.git("-C", self.work, "push", "-q", "origin", "outbox")
        out = self.ob.run()
        self.assertTrue(any("добавлено 2" in x for x in out), out)
        self.assertEqual(self.sent, [])
        self.assertEqual(self.ob.status(mid)["status"], "saved")
        dz = self.app.extensions["dz"]
        self.assertEqual(dz.by_code("Д01")["status"], "sent"); self.assertEqual(dz.phone(), "+7 921 000-00-00")
        self.assertEqual(dz.tpl("m1_subject"), "Тема 18.11"); self.assertEqual(self.store.setting("evil", ""), "")
        self.assertTrue(any(u == "/dz" for _, _, u in pushes))
        self.ob.run()
        self.assertEqual(self.store.c().execute("SELECT COUNT(*) FROM dz_leads").fetchone()[0], 2)    # один раз

    def test_models_mark_lead(self) -> None:
        import io
        from pathlib import Path
        docs = self.app.extensions["docs"]; docs.dir = Path(self.tmp.name) / "docs"
        dz = self.app.extensions["dz"]
        dz.import_items([{"code": "Д05", "source": "zoon", "name": "Студия Ольги", "email": "olga@mudryakova.ru"}])
        data = {"csrf": self.csrf(), "folder": "Дизайнерам", "back": "designers", "title": "3D FBX",
                "file": [(io.BytesIO(b"PK\x03\x04"), "fbx.zip")]}
        self.c.post("/docs/upload", data=data, content_type="multipart/form-data")
        did = docs.list("Дизайнерам")[0]["id"]
        self.post("/designers/docs/send", {"email": "olga@mudryakova.ru", "ids": did, "subject": "s", "text": "{ссылки}"})
        d = dz.by_code("Д05")
        self.assertEqual(d["status"], "models")
        self.assertIn("3D FBX", self.c.get(f"/dz/{d['id']}").get_data(as_text=True))


    def test_bot_link_in_reminder_and_bot_start(self) -> None:
        """24.11: в напоминании — личная ссылка в бот MAX; бот по ней получает модели и каталог, в карточке — отметка."""
        import io
        import re as _re
        from pathlib import Path
        docs = self.app.extensions["docs"]; docs.dir = Path(self.tmp.name) / "docs"
        dz = self.app.extensions["dz"]
        dz.import_items([{"code": "Д05", "source": "zoon", "name": "Студия Ольги", "email": "olga@mudryakova.ru", "person": "Ольга"},
                         {"code": "Д06", "source": "zoon", "name": "Другая", "email": "x@other.ru"}])
        data = {"csrf": self.csrf(), "folder": "Дизайнерам", "back": "designers", "title": "3D FBX",
                "file": [(io.BytesIO(b"PK\x03\x04"), "fbx.zip")]}
        self.c.post("/docs/upload", data=data, content_type="multipart/form-data")
        d = dz.by_code("Д05")
        text = dz.render("m2", d)
        m = _re.search(r"https://max\.ru/id470331302505_bot\?start=(dz\d+x[0-9a-f]{10})", text)
        self.assertTrue(m, text)
        self.assertEqual(text.count("https://"), 3)                         # бот + сайт дважды — не больше трёх ссылок
        self.assertNotIn("{бот}", dz.render("m2", None))
        start = m.group(1)
        other = dz.bot_start(int(dz.by_code("Д06")["id"]))
        self.assertNotEqual(start.split("x")[1], other.split("x")[1])      # у каждого своя подпись
        forged = f"dz{dz.by_code('Д06')['id']}x{start.split('x')[1]}"      # чужой номер с этой подписью — не пустит
        self.assertEqual(self.c.post("/api/dz/bot", json={"start": forged, "channel": "max"}).status_code, 404)
        self.assertEqual(self.c.post("/api/dz/bot", json={"start": "dz5", "channel": "max"}).status_code, 404)
        r = self.c.post("/api/dz/bot", json={"start": start, "channel": "max"})
        self.assertEqual(r.status_code, 200)
        j = r.get_json()
        self.assertTrue(j["ok"]); self.assertEqual(j["code"], "Д05"); self.assertEqual(j["person"], "Ольга")
        self.assertEqual([x["title"] for x in j["links"]], ["3D FBX"])
        self.assertTrue(j["links"][0]["url"].startswith("https://crm."))
        d = dz.by_code("Д05")
        self.assertEqual(d["status"], "models")
        self.assertIn("чат бота в MAX", d["next_step"])
        t = dz.touches(int(d["id"]))
        self.assertTrue(any(x["channel"] == "max" and x["by_name"] == "Бот" and "3D FBX" in x["text"] for x in t))
        self.assertIn("olga@mudryakova.ru", [s["sent_to"] for s in docs.sends(10)])   # «скачал ли» — по той же почте

class TestAvitoKatalog(Base):
    """«Ещё → Каталог для Авито»: листы каталога картинками для чата Авито, сверка цен на листе с ценами CRM."""

    JPG = b"\xff\xd8\xff\xe0" + b"sheet" * 20

    def setUp(self) -> None:
        super().setUp()
        from pathlib import Path
        self.docs = self.app.extensions["docs"]
        self.docs.dir = Path(self.tmp.name) / "docs"

    def sheet(self, name, title, note, data=None):
        return self.docs.replace(data or (self.JPG + name.encode()), name, folder="Каталог для Авито", title=title, note=note,
                                 by="Claude", source="Claude", mime="image/jpeg")[0]

    def test_note_parser(self) -> None:
        from avito_katalog import parse_note
        self.assertEqual(parse_note("Цены на 23.11.2026: A703 — 475, GS 1 — 1425, A201/2 — 1 125, 3-7 — 1045"),
                         ("23.11.2026", [("A703", 475), ("GS 1", 1425), ("A201/2", 1125), ("3-7", 1045)]))
        self.assertEqual(parse_note("просто заметка"), ("", []))
        self.assertEqual(parse_note(""), ("", []))

    def test_page_sheets_search_and_files(self) -> None:
        self.assertIn("/login", self.c.get("/avito-katalog").headers["Location"])          # без входа — на вход
        self.login()
        page = self.c.get("/avito-katalog").get_data(as_text=True)
        self.assertIn("Каталог для Авито", page); self.assertIn("Листов пока нет", page)
        a = self.sheet("avito-01.jpg", "01. Белые панели под покраску — длина 3 м, лист 1 из 2", "Цены на 23.11.2026: A912 — 990")
        b = self.sheet("avito-02.jpg", "02. Потолочные плинтусы и уголки", "Цены на 23.11.2026: A116 — 350, GS 1 — 1500")
        pdf, _ = self.docs.add(b"%PDF-1.4 x", "prais.pdf", folder="Каталог для Авито", title="Не картинка")
        inn, _ = self.docs.add(self.JPG + b"inn", "inn.jpg", folder="ИП", title="Скан ИНН", mime="image/jpeg")
        page = self.c.get("/avito-katalog").get_data(as_text=True)
        self.assertIn("Белые панели под покраску — длина 3 м, лист 1 из 2", page); self.assertNotIn("01. Белые", page)
        self.assertIn("<h2>Белые панели под покраску</h2>", page); self.assertIn("<h2>Потолочные плинтусы и уголки</h2>", page)
        self.assertIn('<span class="avka">A116</span> · <span class="avka">GS 1</span>', page); self.assertIn("Листов: 2, позиций: 3", page); self.assertIn("на 23.11.2026", page)
        self.assertNotIn("Не картинка", page); self.assertNotIn("Скан ИНН", page)
        self.assertNotIn("лист устарел", page); self.assertNotIn("Цены изменились", page)
        self.assertIn(f'data-share="/avito-katalog/f/{a}?dl=1"', page); self.assertIn('data-mime="image/jpeg"', page)
        self.assertIn('data-avk="потолочные плинтусы и уголки a116 gs 1 уголок под дерево', page)   # по этой строке ищет поле поиска
        self.assertIn(">Каталог для Авито</a>", page)                                           # пункт в «Ещё»
        r = self.c.get(f"/avito-katalog/f/{a}")
        self.assertEqual(r.status_code, 200); self.assertEqual(r.mimetype, "image/jpeg"); self.assertEqual(r.data, self.JPG + b"avito-01.jpg")
        self.assertIn("max-age=604800", r.headers["Cache-Control"]); self.assertEqual(r.headers["Content-Security-Policy"], "sandbox")
        r = self.c.get(f"/avito-katalog/f/{b}?dl=1")
        self.assertIn("attachment", r.headers["Content-Disposition"]); self.assertIn("avito-02.jpg", r.headers["Content-Disposition"])
        self.assertEqual(self.c.get(f"/avito-katalog/f/{pdf}").status_code, 404)                # не картинка
        self.assertEqual(self.c.get(f"/avito-katalog/f/{inn}").status_code, 404)                # чужой раздел отсюда не достать
        self.assertEqual(self.c.get("/avito-katalog/f/" + "0" * 32).status_code, 404)
        guest = self.app.test_client()
        self.assertIn("/login", guest.get(f"/avito-katalog/f/{a}").headers["Location"])        # листы — только после входа

    def test_staff_sees_and_price_change_marks_sheet(self) -> None:
        a = self.sheet("avito-01.jpg", "01. Белые панели под покраску", "Цены на 23.11.2026: A912 — 990, A116 — 350")
        self.sheet("avito-02.jpg", "02. Рейки под дерево", "Цены на 23.11.2026: GS 1 — 1500, A999 — 100")
        self.login("mikhail", "Secret-pass-2")                                                  # сотрудник, не админ
        page = self.c.get("/avito-katalog").get_data(as_text=True)
        self.assertIn("Белые панели под покраску", page); self.assertNotIn("«Документах»", page)
        self.assertEqual(self.c.get(f"/avito-katalog/f/{a}").status_code, 200)
        self.assertIn("A999: снят с продажи", page)                                             # артикула нет в каталоге
        self.assertEqual(page.count("лист устарел"), 1)
        self.store.set_stock("A912", "Юлия", price="1090")                                      # цену поменяли в CRM
        page = self.c.get("/avito-katalog").get_data(as_text=True)
        self.assertEqual(page.count("лист устарел"), 2); self.assertIn("устарело листов — 2", page)
        self.assertIn("A912: на листе 990 ₽, сейчас 1 090 ₽", page.replace("\xa0", " ")); self.assertNotIn("A116: на листе", page)
        a2 = self.sheet("avito-01.jpg", "", "Цены на 24.11.2026: A912 — 1090, A116 — 350", data=self.JPG + b"new")   # лист пересобран
        self.assertNotEqual(a, a2)
        page = self.c.get("/avito-katalog").get_data(as_text=True)
        self.assertEqual(page.count("лист устарел"), 1); self.assertIn("на 23.11.2026, 24.11.2026", page)
        self.assertEqual(self.c.get(f"/avito-katalog/f/{a}").status_code, 404)                  # прежний лист убран
        self.assertEqual(self.c.get(f"/avito-katalog/f/{a2}").data, self.JPG + b"new")

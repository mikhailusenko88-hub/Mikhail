"""Расчёт стены с главной сайта → бот (30.11.2026): кнопки «Получить расчёт в MAX / Telegram» под расчётом.

Сайт открывает бота с меткой site_lw_<панель hex>_<ширина мм>_<высота мм>_<окна и двери дм²>_<запас %>[_<плинтус>_<карниз>],
бот показывает тот же расчёт, что клиент видел на сайте, и кнопку «Отправить расчёт менеджеру»."""
from __future__ import annotations

import asyncio

import calc
import core
from catalog import Catalog, CatalogStore, parse_catalog
from config import Config
from conftest import SAMPLE_HTML
from db import Database


class _Stub:
    channel = "tg"

    def __init__(self):
        self.sent = []

    async def send(self, user_id, text, kb=None, reply_to=""):
        self.sent.append((user_id, text, kb))
        return str(len(self.sent))

    async def link(self):
        return ""


def _engine(tmp_path, channel="tg", collect=True):
    cfg = Config(bot_token="", site_url="https://nashdekor.ru", db_path=str(tmp_path / "bot.db"),
                 telegram_collect_contacts=collect)
    db = Database(cfg.db_path)
    store = CatalogStore("", "", "", 60)
    store.set(Catalog(parse_catalog(SAMPLE_HTML), source="тест"))
    t = _Stub()
    t.channel = channel
    return core.Engine(cfg, db, store, t), db, t


def _buttons(kb):
    return [b for row in (kb.rows if kb else []) if row for b in row]


def test_calc_area_with_openings_like_site():
    # A907: 180 мм, 3 м; стена 3,2 × 2,7 → 18 в ряд; запас 10 % → 20 (сайт: ceil(18 × 1,1) = 20)
    r = calc.calc_area(3200, 2700, 180, 3000, 12, 950, 10)
    assert (r.base_pieces, r.pieces, r.boxes, r.rest, r.total_price) == (18, 20, 1, 8, 19000)
    # окна и двери 1,5 м²: 18 × 7,14 / 8,64 × 1,1 = 16,36 → 17
    r = calc.calc_area(3200, 2700, 180, 3000, 12, 950, 10, open_mm2=1_500_000)
    assert r.pieces == 17 and str(r.open_m2) == "1.50" and str(r.net_m2) == "7.14"
    # 50 панелей + 10 % = ровно 55 (в JS 50 × 1,1 = 55,00000000000001 → 56 — на сайте исправлено тем же целым счётом)
    assert calc.calc_area(6000, 2700, 120, 3000, 14, 490, 10).pieces == 55
    # без проёмов — как раньше (add_reserve)
    assert calc.calc_area(3000, 2700, 180, 3000, 12, 950, 7).pieces == calc.add_reserve(17, 7)
    # проёмы больше стены — 0 шт, без ошибки
    assert calc.calc_area(1000, 1000, 100, 3000, 10, 1, 10, open_mm2=5_000_000).pieces == 0


def test_wall_payload_fits_telegram_start():
    p = core.wall_link_payload("A907", 3200, 2700, 150, 10)
    assert p == "lw_41393037_3200_2700_150_10"
    assert core.split_source("site_" + p) == ("site", p)
    p = core.wall_link_payload("A907", 3200, 2700, 0, 10, "", "A38")
    assert p.endswith("_0_413338")
    # самые длинные артикулы, стена 12 × 3,5 м, проёмы 25 м² — укладывается в 64 знака Telegram
    big = "site_" + core.wall_link_payload("A201/2", 12000, 3500, 2500, 10, "A11-100", "A503")
    assert len(big) <= 64
    assert core._WALL_LINK_RE.match(big[5:])
    # совсем огромная стена с плинтусом и карнизом может не влезть (65) — сайт тогда шлёт расчёт без них
    # (index.html, wallPayload), а бот такую метку всё равно понимает
    huge = core.wall_link_payload("A201/2", 30000, 10000, 10000, 10, "A11-100", "A503")
    assert len("site_" + huge) > 64 and core._WALL_LINK_RE.match(huge)


def test_start_with_site_wall_shows_same_calc_and_send_button(tmp_path):
    eng, db, t = _engine(tmp_path)

    async def scenario():
        await db.init()
        payload = "site_" + core.wall_link_payload("A907", 3200, 2700, 150, 10, "A703", "A38")
        await eng.cmd_start(core.Incoming(user_id=700, text="/start " + payload), None, payload)
        _, txt, kb = t.sent[-1]
        assert "Ваш расчёт с сайта" in txt
        assert "окна и двери 1,5 м² → под панели 7,14 м²" in txt
        assert "Итого: 17 шт" in txt and "Запас 10% на подрезку" in txt
        assert "Плинтус: A703" in txt and "Потолочный плинтус: A38" in txt
        # 17 × 950 + 2 × 290 + 2 × 240 = 17 210
        assert "Всего ориентировочно: 17 210 ₽" in txt
        assert "ARTDEC" not in txt
        send = [b for b in _buttons(kb) if b.text == core.texts.BTN_SEND_CALC]
        assert send and send[0].data == "lw|A907|3200|2700|150|10|A703|A38"
        summary = eng._summary_from_callback(send[0].data)
        assert summary.startswith("С сайта: A907") and "17 шт с запасом 10%" in summary
        assert "окна и двери 1,5 м² вычтены" in summary and "всего ≈ 17 210 ₽" in summary
        # без плинтуса и карниза, без запаса
        payload = "site_" + core.wall_link_payload("GS 1", 1200, 2700, 0, 0)
        await eng.cmd_start(core.Incoming(user_id=701), None, payload)
        _, txt, kb = t.sent[-1]
        assert "Без запаса на подрезку" in txt and "Итого: 10 шт" in txt and "Всего" not in txt
        assert [b.data for b in _buttons(kb) if b.text == core.texts.BTN_SEND_CALC] == ["lw|GS 1|1200|2700|0|0||"]
        assert eng._summary_from_callback("lw|GS 1|1200|2700|0|0||").startswith("С сайта: GS 1")
        # чужое и битое — просто приветствие, без расчёта и без ошибки
        n = len(t.sent)
        for bad in ("site_lw_41393037_0_2700_0_10", "site_lw_zz_3200_2700_0_10", "site_lw_41373033_3200_2700_0_10",
                    "site_lw_41393037_3200_2700_0_99"):
            await eng.cmd_start(core.Incoming(user_id=702), None, bad)
        assert len(t.sent) == n + 4 and all("Ваш расчёт" not in x[1] for x in t.sent[n:])
        assert eng._summary_from_callback("lw|A907|3200|x|0|10||") is None
        assert eng._summary_from_callback("lw|A703|3200|2700|0|10||") is None      # плинтус — не панель
        # плинтуса больше нет в каталоге — панель всё равно посчитана
        payload = "site_" + core.wall_link_payload("A907", 3200, 2700, 0, 10, "Z999", "")
        await eng.cmd_start(core.Incoming(user_id=703), None, payload)
        assert "Итого: 20 шт" in t.sent[-1][1] and "Плинтус" not in t.sent[-1][1]
        st = await db.stats()
        assert st.starts_week_by_src.get("site") == 4     # 4 человека (повторный вход не считается)
        db.close()

    asyncio.run(scenario())


def test_wall_from_telegram_without_contacts_links_to_max(tmp_path):
    eng, db, t = _engine(tmp_path, collect=False)

    async def bot_link(ch):
        return "https://max.ru/id000000000000_bot"
    eng.bot_link = bot_link

    async def scenario():
        await db.init()
        payload = "site_" + core.wall_link_payload("A907", 3200, 2700, 150, 10, "A703", "")
        await eng.cmd_start(core.Incoming(user_id=710), None, payload)
        urls = [b.url for b in _buttons(t.sent[-1][2]) if getattr(b, "url", None)]
        assert "https://max.ru/id000000000000_bot?start=lw_41393037_3200_2700_150_10_41373033_0" in urls
        db.close()

    asyncio.run(scenario())

"""Канал «Наш декор» — в бесплатные каталоги каналов MAX. Задание: maxcat/job.json.
mode "inspect": снять форму (поля, кнопки, скриншот). mode "submit": заполнить, отметить согласие, отправить, снять ответ."""
import json, os, re, urllib.request
from playwright.sync_api import sync_playwright

job = json.load(open("maxcat/job.json", encoding="utf-8"))
out = "status/maxcat"; os.makedirs(out, exist_ok=True)
log = []
def L(*a):
    s = " ".join(str(x) for x in a); print(s); log.append(s)

img = "/tmp/avatar.png"
try:
    urllib.request.urlretrieve(job["image"], img); L("картинка:", os.path.getsize(img), "байт")
except Exception as e:
    L("картинка не скачалась:", e); img = None

FIELDS_JS = """() => [...document.querySelectorAll('input,textarea,select,button,[role=checkbox],label')].map(e => ({
  tag: e.tagName, type: e.type||'', name: e.name||'', id: e.id||'', ph: e.placeholder||'',
  text: (e.innerText||e.value||'').trim().slice(0,80), cls: (e.className||'').toString().slice(0,80)}))"""

with sync_playwright() as p:
    br = p.chromium.launch()
    for t in job["targets"]:
        site = re.sub(r"\\W+", "_", t["url"].split("//")[1].split("/")[0])
        ctx = br.new_context(viewport={"width": 1280, "height": 900}, locale="ru-RU")
        pg = ctx.new_page()
        resp_log = []
        pg.on("response", lambda r: resp_log.append(f"{r.request.method} {r.status} {r.url}") if r.request.method != "GET" else None)
        L("====", t["url"])
        pg.goto(t["url"], wait_until="networkidle", timeout=60000)
        if job["mode"] == "inspect":
            pg.screenshot(path=f"{out}/{site}_form.png", full_page=True)
            fields = pg.evaluate(FIELDS_JS)
            with open(f"{out}/{site}_fields.txt", "w", encoding="utf-8") as f:
                for x in fields: f.write(json.dumps(x, ensure_ascii=False) + "\\n")
            html = pg.evaluate("() => (document.querySelector('form')||document.querySelector('main')||document.body).outerHTML")
            open(f"{out}/{site}_form.html", "w", encoding="utf-8").write(html)
            L("полей:", len(fields))
            ctx.close(); continue
        # --- submit ---
        try:
            pg.get_by_text("Публичный канал с контентом").first.click(); L("тип: канал")
        except Exception as e: L("тип: не нажал", e)
        if img:
            try: pg.locator("input[type=file]").first.set_input_files(img); L("картинка загружена")
            except Exception as e: L("картинка: ошибка", e)
        for sel, val in t["fill"]:
            try: pg.locator(sel).first.fill(val); L("заполнено", sel)
            except Exception as e: L("НЕ заполнено", sel, e)
        for cat in t["categories"]:
            try: pg.get_by_text(cat, exact=True).first.click(); L("категория", cat)
            except Exception as e: L("категория НЕ выбрана", cat, e)
        try:
            cb = pg.locator("input[type=checkbox]").last; cb.check(force=True); L("согласие отмечено")
        except Exception as e: L("согласие: ошибка", e)
        pg.screenshot(path=f"{out}/{site}_filled.png", full_page=True)
        if job.get("submit"):
            pg.get_by_text("Отправить на модерацию").first.click(); L("отправлено, жду ответ")
            pg.wait_for_timeout(6000)
            pg.screenshot(path=f"{out}/{site}_result.png", full_page=True)
            body = pg.evaluate("() => document.body.innerText")
            m = [ln for ln in body.splitlines() if re.search(r"(спасиб|заявк|модерац|ошибк|обязател|принят|отправлен)", ln, re.I)]
            L("ответ страницы:", " | ".join(m[:12]))
        L("POST-запросы:", "; ".join(resp_log[-8:]) or "нет")
        ctx.close()
    br.close()
open(f"{out}/log.txt", "w", encoding="utf-8").write("\\n".join(log) + "\\n")

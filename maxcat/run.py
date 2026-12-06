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
        site = re.sub(r"\W+", "_", t["url"].split("//")[1].split("/")[0])
        ctx = br.new_context(viewport={"width": 1280, "height": 900}, locale="ru-RU")
        pg = ctx.new_page()
        resp_log = []
        def on_resp(r):
            if r.request.method != "GET":
                try: b = r.text()[:300]
                except Exception: b = ""
                resp_log.append(f"{r.request.method} {r.status} {r.url} {b}")
        pg.on("response", on_resp)
        L("====", t["url"])
        pg.goto(t["url"], wait_until="networkidle", timeout=60000)
        if job["mode"] == "inspect":
            pg.screenshot(path=f"{out}/{site}_form.png", full_page=True)
            fields = pg.evaluate(FIELDS_JS)
            with open(f"{out}/{site}_fields.txt", "w", encoding="utf-8") as f:
                for x in fields: f.write(json.dumps(x, ensure_ascii=False) + "\n")
            html = pg.evaluate("() => (document.querySelector('form')||document.querySelector('main')||document.body).outerHTML")
            open(f"{out}/{site}_form.html", "w", encoding="utf-8").write(html)
            L("полей:", len(fields))
            ctx.close(); continue
        # --- submit ---
        for txt in ("Отклонить",):
            try: pg.locator("button.cookie-decline").first.click(timeout=3000); L("cookie: отклонено")
            except Exception: pass
        try: pg.locator("input[name=resource_type][value=channel]").check(force=True); L("тип: канал")
        except Exception as e: L("тип: ошибка", e)
        if img:
            try: pg.locator("input#resource_image").set_input_files(img); L("картинка загружена")
            except Exception as e: L("картинка: ошибка", e)
        for sel, val in t["fill"]:
            try: pg.locator(sel).first.fill(val); L("заполнено", sel, len(val))
            except Exception as e: L("НЕ заполнено", sel, e)
        for cat in t["categories"]:
            try:
                inp = pg.locator('input[name="resource_categories[]"][value="%s"]' % cat)
                lab = pg.locator('label:has(input[name="resource_categories[]"][value="%s"])' % cat)
                if lab.count(): lab.first.click()
                else: inp.evaluate("e => { e.checked = true; e.dispatchEvent(new Event('change', {bubbles: true})); }")
                L("категория", cat, "отмечена:", inp.is_checked())
            except Exception as e: L("категория НЕ выбрана", cat, e)
        try: pg.locator("input[name=agreement]").check(force=True); L("согласие отмечено")
        except Exception as e: L("согласие: ошибка", e)
        pg.screenshot(path=f"{out}/{site}_filled.png", full_page=True)
        if job.get("submit"):
            pg.locator("button.btn-submit").first.click(); L("отправлено, жду ответ")
            pg.wait_for_timeout(6000)
            pg.screenshot(path=f"{out}/{site}_result.png", full_page=True)
            body = pg.evaluate("() => document.body.innerText")
            m = [ln for ln in body.splitlines() if re.search(r"(спасиб|заявк|модерац|ошибк|обязател|принят|отправлен)", ln, re.I)]
            L("ответ страницы:", " | ".join(m[:12]))
            open(f"{out}/{site}_result.txt", "w", encoding="utf-8").write(body)
        L("POST-запросы:", "; ".join(resp_log[-8:]) or "нет")
        ctx.close()
    br.close()
open(f"{out}/log.txt", "w", encoding="utf-8").write("\n".join(log) + "\n")

#!/usr/bin/env python3
"""Фид товаров для ВКонтакте из фида сайта (yml.xml -> vk.xml).

Зачем отдельный файл (справка ВК vk.ru/faq21697, проверено 13.12.2026):
- у товара не больше 2 свойств (param) — в yml.xml их 5;
- обязательны id, name, description, picture, price; без фото товар пропускается; без HTML;
- название товара в ВК — до 100 знаков (у части панелей и плинтусов длиннее);
- available="false" ВК показывает как «Нет в наличии», а у нас правило: нет остатка — «Под заказ, 3–4 недели».
Поэтому: все товары available="true", а наличие пишется первой фразой описания
(«В наличии.» / «Под заказ, 3–4 недели.»); свойства — «Размер, мм» и «В коробке, шт»;
бренд поставщика (vendor) не выводится.
Дата фида берётся из yml.xml: файл меняется только когда меняется yml.xml (без лишних коммитов каждый час).

Запуск: python3 feed_vk.py <путь к yml.xml> <куда записать vk.xml>
"""
import re
import sys
import datetime
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

MAX_NAME = 100
# Сокращения длинных названий — по очереди, пока не влезет в 100 знаков.
SHORT = [(", готовый декор", ""), ("Стеновая реечная панель", "Реечная панель"), (", 2 рейки", ""),
         (", 3 рейки", ""), (" под покраску", ""), (", ударопрочный влагостойкий", ", ударопрочный")]
# Слова, которых не должно быть в материалах магазина (правила Михаила).
BAD = ["г1", "г2", "плотност", "artdec", "артдек", "мдф", "пвх", "пенопласт", "лучшие цены", "лучшая цена"]
TAIL = "Вопросы и расчёт — в сообщениях сообщества."


def short_name(name):
    for a, b in SHORT:
        if len(name) <= MAX_NAME:
            break
        name = name.replace(a, b)
    if len(name) > MAX_NAME:
        raise SystemExit("Название длиннее %d знаков, добавьте сокращение в SHORT: %s" % (MAX_NAME, name))
    return name


def text(o, tag):
    return (o.findtext(tag) or "").strip()


def feed_date(root):
    d = root.get("date") or ""
    try:
        return datetime.datetime.fromisoformat(d).strftime("%Y-%m-%d %H:%M")
    except ValueError:
        return d or datetime.datetime.now().strftime("%Y-%m-%d %H:%M")


def main(src, dst):
    root = ET.parse(src).getroot()
    cats = []
    for c in root.iter("category"):
        pid = c.get("parentId")
        cats.append('<category id="%s"%s>%s</category>' % (
            escape(c.get("id", "")), (' parentId="%s"' % escape(pid)) if pid else "", escape((c.text or "").strip())))
    offers, n_stock = [], 0
    for o in root.iter("offer"):
        oid = o.get("id", "")
        pics = [p.text.strip() for p in o.findall("picture") if p.text and p.text.strip()]
        price = text(o, "price")
        name = text(o, "name")
        if not (oid and pics and price and name):
            print("пропущен (нет id/фото/цены/названия):", oid, file=sys.stderr)
            continue
        ps = {p.get("name"): (p.text or "").strip() for p in o.findall("param")}
        stock = o.get("available") != "false"
        n_stock += stock
        desc = re.sub(r"<[^>]+>", " ", text(o, "description"))
        desc = re.sub(r"\s+", " ", desc).strip()
        desc = ("В наличии. " if stock else "Под заказ, 3–4 недели. ") + desc + " " + TAIL
        # панели: Ширина×Толщина×Длина; плинтусы и карнизы: Высота×Толщина(Вынос)×Длина
        size = "×".join(v for v in (ps.get("Ширина") or ps.get("Высота"),
                                     ps.get("Толщина") or ps.get("Глубина") or ps.get("Вынос"),
                                     ps.get("Длина")) if v)
        params = []
        if size:
            params.append('<param name="Размер, мм">%s</param>' % escape(size))
        if ps.get("В коробке"):
            params.append('<param name="В коробке, шт">%s</param>' % escape(ps["В коробке"]))
        offers.append(
            '<offer id="%s" available="true"><url>%s</url><price>%s</price><currencyId>RUR</currencyId>'
            '<categoryId>%s</categoryId>%s<name>%s</name><vendorCode>%s</vendorCode><description>%s</description>%s</offer>' % (
                escape(oid), escape(text(o, "url")), escape(price), escape(text(o, "categoryId")),
                "".join("<picture>%s</picture>" % escape(p) for p in pics), escape(short_name(name)),
                escape(text(o, "vendorCode") or oid), escape(desc), "".join(params[:2])))
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<yml_catalog date="%s"><shop><name>Наш декор</name>'
           '<company>Наш декор</company><url>https://nashdekor.ru</url><currencies><currency id="RUR" rate="1"/>'
           '</currencies><categories>\n%s\n</categories><offers>\n%s\n</offers></shop></yml_catalog>\n') % (
        feed_date(root), "\n".join(cats), "\n".join(offers))
    low = xml.lower()
    hits = [w for w in BAD if w in low]
    if hits:
        raise SystemExit("Запретные слова в фиде ВК: %s — исправить источник, файл не записан" % ", ".join(hits))
    ET.fromstring(xml.encode("utf-8"))  # проверка, что XML разбирается
    if len(xml.encode("utf-8")) > 8 * 1024 * 1024:
        raise SystemExit("Файл больше 8 МБ — ВК не примет")
    with open(dst, "w", encoding="utf-8") as f:
        f.write(xml)
    print("vk.xml: %d товаров (в наличии %d, под заказ %d), %d КБ" % (
        len(offers), n_stock, len(offers) - n_stock, len(xml.encode("utf-8")) // 1024))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2])

# -*- coding: utf-8 -*-
"""
Генератор сайта mazzur.ru.

Все данные (контакты, адрес, прайс, тексты) — в этом файле.
Поменяли что-то -> запустите:  python build.py
Готовый сайт появится в папке docs/ (её и публикуем).
"""
import json
import os
import zlib
from datetime import date
from html import escape

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "docs")

# ---------------------------------------------------------------- КОНТАКТЫ ---
SITE = "https://mazzur.ru"
NAME = "Антонина Мазур"
BRAND = "Антонина Мазур — косметолог-эстетист"
PHONE = "+7 991 773-01-20"
PHONE_RAW = "+79917730120"
WHATSAPP = "https://wa.me/79917730120?text=" + "%D0%97%D0%B4%D1%80%D0%B0%D0%B2%D1%81%D1%82%D0%B2%D1%83%D0%B9%D1%82%D0%B5!%20%D0%A5%D0%BE%D1%87%D1%83%20%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D0%B0%D1%82%D1%8C%D1%81%D1%8F"
TELEGRAM = "https://t.me/MazurAntonina"          # личные сообщения
TG_CHANNEL = "https://t.me/MazzurAntonina"       # канал «Антонина косметолог / ЭКО ЗАГАР / ОБУЧЕНИЕ»
INSTAGRAM = "https://instagram.com/mazur.antoninaa"
BOOKING = "https://n1293028.yclients.com/"
# Карточка «Mazur» на Яндекс Картах
YANDEX_MAP = "https://yandex.ru/maps/org/mazur/242368060342/"
YANDEX_REVIEWS = YANDEX_MAP + "reviews/"
YANDEX_RATING = "5,0"  # обновляйте вручную по карточке
YANDEX_VERIFICATION = "010e0078ff8e079b"  # Яндекс Вебмастер, не удалять: права на сайт слетят
GOOGLE_VERIFICATION = "7RS81Eaed1s655VkjtVNccj_Pz9YXABpeorG1TiBPUE"  # Google Search Console, не удалять
HOURS_TEXT = "Ежедневно 10:00–22:00, по предварительной записи"
HOURS = [{"@type": "OpeningHoursSpecification",
          "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
          "opens": "10:00", "closes": "22:00"}]
ADDRESS_TEXT = "ТЦ «Ривьер», 2 этаж, Колхозная ул., с33А, с. Быково (ул. Келдыша, г. Жуковский)"
ADDRESS = {
    "streetAddress": "Колхозная ул., с33А, ТЦ «Ривьер», 2 этаж",
    "addressLocality": "село Быково",
    "addressRegion": "Московская область",
    "postalCode": "140153",
    "addressCountry": "RU",
}
GEO = {"latitude": 55.607967, "longitude": 38.068015}
AREA = ["Жуковский", "Быково", "Раменское", "Кратово", "Малаховка", "Ильинский", "Белый берег"]

# ------------------------------------------------------------------- ПРАЙС ---
# Формат пункта: (название, описание или "", цена, [(подпись, цена), ...])
PRICE_TAN = [
    ("Эко загар", [
        ("Пакет «Всё включено»", "Загар + аппаратное нанесение био-пилинга для увлажнения и выравнивания кожи + финишная пудра с шиммером на всё тело (снимает липкость, сохраняет загар до первого душа, даёт красивое мерцание).", 3700, []),
        ("Пакет «Стандарт»", "Только загар.", 2900, []),
        ("Рефреш загара «Стандарт»", "Обновление загара в течение недели после процедуры.", 2000, []),
        ("Рефреш загара «Всё включено»", "Обновление загара в течение недели после процедуры.", 2700, []),
    ]),
    ("Детский эко загар (до 13 лет включительно)", [
        ("«Стандарт Юниор»", "", 2100, []),
        ("«Всё включено Юниор»", "", 2500, []),
    ]),
    ("Выезд на дом (VIP)", [
        ("Выезд по Жуковскому", "Плюс стоимость выбранного пакета. Выезд оплачивается один раз — загорать может любое количество человек по вашему адресу.", 4000, []),
        ("Выезд в Раменское, Малаховку, Кратово, Белый берег", "Плюс стоимость выбранного пакета. В другие населённые пункты — цена обсуждается.", 5000, []),
    ]),
    ("Дополнительно", [
        ("Био-пилинг", "Увлажнение и выравнивание кожи.", 600, []),
        ("Финишная пудра с шиммером", "В конце процедуры.", 500, []),
    ]),
]
TAN_NOTE = "Одноразовые расходники (тапочки, шапочка, трусики, стикини) входят в оба пакета."

PRICE_FACE = [
    ("Чистка лица", [
        ("Ультразвуковая чистка лица", "На немецкой космецевтике Janssen Cosmetics, 8 этапов.", 3800, []),
        ("Комбинированная чистка лица", "Ультразвуковая + механическая на Janssen Cosmetics, 10 этапов.", 4100, []),
        ("Комбинированная чистка + пилинг", "", 6100, []),
        ("Механическая чистка лица", "", 3800, []),
        ("«Деликатное очищение»", "Атравматическая 7-этапная чистка лица на немецкой космецевтике Janssen Cosmetics.", 3500, []),
        ("Чистка лица СИЯНИЕ, без красноты", "«Японский полиш»: атравматическая чистка «на выход» на японской космецевтике DEMAX.", 3900, []),
        ("Комбинированная чистка для мужчин", "", 4500, []),
        ("Ультразвуковая чистка для мужчин", "", 4100, []),
    ]),
    ("Комплексные уходы", [
        ("Комплекс «Омоложение»", "Три процедуры в одной: аппаратное омоложение «Наноазия» (нанесение мультипептидных сывороток), массаж лица и альгинатная маска по типу кожи. Результат — увлажнённая, сияющая кожа и ровный тон.", 3900, []),
        ("Эстетический фул-фейс", "Атравматическое очищение + микротоковая и карбокси-терапия: глубокое очищение, насыщение кожи кислородом, лифтинг и разглаживание морщин, чёткий овал лица без отёков.", 7900, []),
        ("Коллагеновая терапия", "8-этапный уход для глубокого увлажнения, лифтинга и разглаживания мелких морщин.", 3800, [("по абонементу", 2900)]),
        ("Безынъекционная биоревитализация", "Бароферез с мультипептидными сыворотками.", 3500, [("по абонементу", 3100)]),
        ("Лифтинг-уход Janssen Cosmetics «Skin Shaping»", "", 3500, []),
        ("Парафиновый СПА-уход", "Маска для лица, кистей рук и локтей.", 2800, []),
        ("Уход для зоны вокруг глаз DEMAX", "Японская космецевтика: разглаживает морщинки, осветляет и уплотняет кожу вокруг глаз.", 2500, []),
    ]),
    ("Аппаратная косметология", [
        ("Микротоковая терапия", "", 3900, [("абонемент 5 процедур, за процедуру", 3500), ("абонемент 10 процедур, за процедуру", 2900)]),
        ("Лимфодренажная микротоковая терапия", "", 2700, [("по абонементу", 2400)]),
        ("Японская карбокситерапия 3D-лифтинг DEMAX", "Неинвазивная, 6 этапов.", 4300, [("курс от 4 процедур, за процедуру", 3900)]),
        ("Японская карбокситерапия «Акне-реконструктор» DEMAX", "Неинвазивная, 6 этапов.", 4300, [("курс от 4 процедур, за процедуру", 3900)]),
        ("Комбо: карбокситерапия + пилинг для зоны вокруг глаз", "", 6200, [("курс от 4 процедур, за процедуру", 5800)]),
    ]),
    ("Массаж лица", [
        ("Классический массаж лица (45 мин)", "", 2800, [("по абонементу", 2500)]),
        ("Массаж камнем гуаша (30 мин)", "", 1900, [("по абонементу", 1500)]),
        ("Классический массаж + гуаша (60 мин)", "", 3400, [("по абонементу", 2900)]),
        ("Буккальный массаж лица (60 мин)", "", 3900, [("по абонементу", 3500)]),
    ]),
    ("Пилинги", [
        ("Химический пилинг по типу кожи (7 этапов)", "При покупке курса из 4 пилингов пятая процедура в подарок.", 4500, []),
        ("Химический пилинг TCA", "Для решения проблем с акне, глубоким постакне, гиперпигментацией и другими неровностями кожи.", 5900, []),
        ("Жёлтый пилинг", "", 6500, []),
        ("Пилинг для рук против гиперпигментации", "", 3900, []),
    ]),
    ("Дополнительно", [
        ("Парафиновое СПА для рук", "", 600, []),
        ("Маска альгинатная или кремовая", "", 800, []),
    ]),
]

PRICE_BROWS = [
    ("Ресницы", [
        ("Ламинирование ресниц", "Окрашивание ресниц входит.", 2600, []),
        ("Окрашивание ресниц", "", 600, []),
    ]),
    ("Брови", [
        ("Долговременная укладка бровей", "Коррекция бровей входит.", 2500, []),
        ("Архитектура бровей", "Коррекция + окрашивание.", 1500, []),
        ("Архитектура бровей + «Счастье для бровей»", "", 1800, []),
        ("Окрашивание бровей", "", 800, []),
        ("Коррекция бровей пинцетом", "", 700, []),
        ("Коррекция бровей воском", "", 700, []),
    ]),
    ("Комбо", [
        ("Ламинирование ресниц + ламинирование бровей", "", 4700, []),
    ]),
]

# --------------------------------------------------------------- СТРАНИЦЫ ----
NAV = [
    ("/", "Главная"),
    ("/eko-zagar/", "Эко загар"),
    ("/uhod-za-licom/", "Уходы для лица"),
    ("/brovi-i-resnicy/", "Брови и ресницы"),
    ("/obuchenie/", "Обучение"),
    ("/kontakty/", "Контакты"),
]


def rub(n):
    return f"{n:,}".replace(",", "\u202f") + "\u00a0₽"


def price_table(sections, note=""):
    out = []
    for title, items in sections:
        out.append(f'<h3>{escape(title)}</h3>\n<ul class="price">')
        for name, desc, price, subs in items:
            d = f'<span class="desc">{escape(desc)}</span>' if desc else ""
            out.append(
                f'<li><div class="row"><span class="name">{escape(name)}</span>'
                f'<span class="dots"></span><span class="cost">{rub(price)}</span></div>{d}'
            )
            for sub, sp in subs:
                out.append(
                    f'<div class="row sub"><span class="name">{escape(sub)}</span>'
                    f'<span class="dots"></span><span class="cost">{rub(sp)}</span></div>'
                )
            out.append("</li>")
        out.append("</ul>")
    if note:
        out.append(f'<p class="note">{escape(note)}</p>')
    return "\n".join(out)


def offer_catalog(name, sections):
    lists = []
    for title, items in sections:
        offers = []
        for nm, desc, price, _ in items:
            svc = {"@type": "Service", "name": nm}
            if desc:
                svc["description"] = desc
            offers.append({"@type": "Offer", "itemOffered": svc, "price": price, "priceCurrency": "RUB"})
        lists.append({"@type": "OfferCatalog", "name": title, "itemListElement": offers})
    return {"@type": "OfferCatalog", "name": name, "itemListElement": lists}


def business(catalogs=None):
    b = {
        "@context": "https://schema.org",
        "@type": "BeautySalon",
        "@id": SITE + "/#business",
        "name": BRAND,
        "alternateName": ["Mazur", "Антонина Мазур", "mazzur.ru"],
        "openingHoursSpecification": HOURS,
        "description": "Эко загар (моментальный загар), чистки и уходы для лица, ламинирование ресниц и бровей. Жуковский, выезд на дом.",
        "url": SITE + "/",
        "image": [SITE + "/img/antonina-mazur-kosmetolog-zhukovskij.jpg", SITE + "/img/og-image.jpg"],
        "logo": SITE + "/img/apple-touch-icon.png",
        "telephone": PHONE_RAW,
        "priceRange": "600–7900 ₽",
        "currenciesAccepted": "RUB",
        "address": {"@type": "PostalAddress", **ADDRESS},
        "geo": {"@type": "GeoCoordinates", **GEO},
        "areaServed": [{"@type": "City", "name": c} for c in AREA],
        "hasMap": YANDEX_MAP,
        "sameAs": [YANDEX_MAP, INSTAGRAM, TG_CHANNEL, TELEGRAM],
        "founder": {"@type": "Person", "name": NAME, "jobTitle": "Косметолог-эстетист, мастер и преподаватель эко загара"},
    }
    if catalogs:
        b["hasOfferCatalog"] = catalogs
    return b


def faq_schema(faq):
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq
        ],
    }


def faq_html(faq):
    items = "\n".join(f"<details><summary>{escape(q)}</summary><p>{escape(a)}</p></details>" for q, a in faq)
    return f'<section class="faq"><h2>Частые вопросы</h2>\n{items}\n</section>'


def crumbs_schema(path, title):
    items = [{"@type": "ListItem", "position": 1, "name": "Главная", "item": SITE + "/"}]
    if path != "/":
        items.append({"@type": "ListItem", "position": 2, "name": title, "item": SITE + path})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}


def cta(label="Записаться онлайн"):
    return (
        '<div class="cta">'
        f'<a class="btn primary" href="{BOOKING}" target="_blank" rel="noopener">{label}</a>'
        f'<a class="btn" href="{WHATSAPP}" target="_blank" rel="noopener">WhatsApp</a>'
        f'<a class="btn" href="{TELEGRAM}" target="_blank" rel="noopener">Telegram</a>'
        f'<a class="btn" href="tel:{PHONE_RAW}">{PHONE}</a>'
        "</div>"
    )


def img(src, alt, w, h, cls="", eager=False):
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    c = f' class="{cls}"' if cls else ""
    return f'<img src="/img/{src}" alt="{escape(alt)}" width="{w}" height="{h}" {load} decoding="async"{c}>'


def page(path, title, description, body, schemas, nav_title):
    cur = ' aria-current="page"'
    nav = "".join(
        f'<a href="{h}"{cur if h == path else ""}>{escape(t)}</a>' for h, t in NAV
    )
    ld = "\n".join(
        f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>'
        for s in schemas + [crumbs_schema(path, nav_title)]
    )
    crumbs = "" if path == "/" else f'<nav class="crumbs" aria-label="Навигация"><a href="/">Главная</a> / <span>{escape(nav_title)}</span></nav>'
    return f"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(description)}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:locale" content="ru_RU">
<meta property="og:site_name" content="{escape(BRAND)}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(description)}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}/img/og-image.jpg">
<meta name="yandex-verification" content="{YANDEX_VERIFICATION}">
<meta name="google-site-verification" content="{GOOGLE_VERIFICATION}">
<meta name="theme-color" content="#1a1a1a">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="stylesheet" href="/style.css">
{ld}
</head>
<body>
<header class="top">
  <a class="logo" href="/">Антонина <b>Мазур</b></a>
  <input type="checkbox" id="m" class="mtoggle" aria-label="Меню"><label for="m" class="burger" aria-hidden="true"><span></span></label>
  <nav class="menu">{nav}</nav>
  <a class="btn primary small" href="{BOOKING}" target="_blank" rel="noopener">Записаться</a>
</header>
<main>
{crumbs}
{body}
</main>
<footer class="foot">
  <div>
    <p class="logo">Антонина <b>Мазур</b></p>
    <p>Косметолог-эстетист, мастер и преподаватель эко загара.<br>Жуковский и Раменский округ, Московская область.</p>
  </div>
  <div>
    <p><a href="tel:{PHONE_RAW}">{PHONE}</a></p>
    <p>{escape(ADDRESS_TEXT)}</p>
    <p>{escape(HOURS_TEXT)}</p>
    <p><a href="{YANDEX_MAP}" target="_blank" rel="noopener">Яндекс Карты</a> · <a href="{YANDEX_REVIEWS}" target="_blank" rel="noopener">отзывы ★ {YANDEX_RATING}</a></p>
  </div>
  <div class="links">
    <a href="{BOOKING}" target="_blank" rel="noopener">Онлайн-запись</a>
    <a href="{WHATSAPP}" target="_blank" rel="noopener">WhatsApp</a>
    <a href="{TELEGRAM}" target="_blank" rel="noopener">Telegram</a>
    <a href="{TG_CHANNEL}" target="_blank" rel="noopener">Telegram-канал</a>
    <a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram</a>
  </div>
  <p class="copy">© {date.today().year} {escape(NAME)}. Цены на сайте не являются публичной офертой, точную стоимость уточняйте при записи.</p>
</footer>
</body>
</html>
"""


# ---------------------------------------------------------------- КОНТЕНТ ----
FAQ_TAN = [
    ("Что такое эко загар?", "Эко загар (моментальный загар, спрей-загар) — нанесение на кожу лосьона с DHA — сахаром растительного происхождения. Он вступает в реакцию с верхним слоем кожи, и она приобретает ровный оттенок загара без солнца и солярия."),
    ("Сколько держится моментальный загар?", "Обычно около 7–10 дней — зависит от типа кожи и ухода. Загар сходит постепенно, вместе с естественным обновлением кожи. Продлить его помогает увлажнение и отказ от скрабов и мочалок."),
    ("Как подготовиться к моментальному загару?", "За день до процедуры сделайте скраб и эпиляцию. В день процедуры не наносите крем, масло, дезодорант и макияж. Приходите в свободной тёмной одежде. Одноразовые тапочки, шапочка и бельё входят в стоимость."),
    ("Когда можно принять душ?", "Время первого душа зависит от выбранного лосьона — мастер скажет точное время после процедуры. В пакете «Всё включено» финишная пудра снимает липкость и сохраняет загар до первого душа."),
    ("Можно ли делать эко загар детям?", "Да, есть детские пакеты «Стандарт Юниор» и «Всё включено Юниор» для детей до 13 лет включительно — например, перед выступлениями и соревнованиями."),
    ("Вы выезжаете на дом?", "Да. Выезд по Жуковскому — 4000 ₽, в Раменское, Малаховку, Кратово и Белый берег — 5000 ₽ плюс выбранный пакет. Выезд оплачивается один раз, загорать может любое количество человек по вашему адресу."),
    ("Что такое рефреш загара?", "Это обновление загара в течение недели после процедуры по сниженной цене: 2000 ₽ за «Стандарт» и 2700 ₽ за «Всё включено»."),
]

FAQ_FACE = [
    ("Какую чистку лица выбрать?", "Ультразвуковая чистка — мягкий вариант для регулярного ухода. Комбинированная (ультразвук + механическая) подходит, если есть закрытые комедоны и расширенные поры. Атравматические чистки «Деликатное очищение» и СИЯНИЕ («Японский полиш») — для чувствительной кожи и «на выход», без покраснений. Точно подскажу на консультации."),
    ("На какой косметике вы работаете?", "На профессиональной немецкой космецевтике Janssen Cosmetics и японской DEMAX."),
    ("Есть ли процедуры для мужчин?", "Да: комбинированная чистка для мужчин — 4500 ₽, ультразвуковая — 4100 ₽. Остальные уходы, пилинги и массажи тоже подходят мужчинам."),
    ("Что такое карбокситерапия?", "Неинвазивная процедура насыщения кожи углекислым газом. Он запускает приток кислорода к тканям: кожа выглядит подтянутой и свежей, уходят отёки. Японская карбокситерапия DEMAX бывает в вариантах 3D-лифтинг и «Акне-реконструктор»."),
    ("Выгодно ли брать абонемент?", "Да. Многие процедуры дешевле по абонементу: например, микротоковая терапия — 2900 ₽ вместо 3900 ₽ при курсе из 10 процедур, а при покупке курса из 4 химических пилингов пятый — в подарок."),
]

FAQ_BROWS = [
    ("Что входит в ламинирование ресниц?", "Ламинирование ресниц (2600 ₽) — подкручивание, питание и укрепление натуральных ресниц. Окрашивание входит в стоимость. Эффект держится обычно 4–6 недель."),
    ("Чем долговременная укладка бровей отличается от архитектуры?", "Долговременная укладка (ламинирование бровей) фиксирует волоски в нужном направлении на несколько недель — брови выглядят густыми и аккуратными. Архитектура бровей — подбор формы, коррекция и окрашивание."),
    ("Сколько стоит ламинирование ресниц и бровей вместе?", "Комбо «ламинирование ресниц + ламинирование бровей» — 4700 ₽."),
]


def main():
    os.makedirs(OUT, exist_ok=True)
    pages = {}

    # --- Главная
    body = f"""
<section class="hero">
  <div class="hero-text">
    <p class="eyebrow">Жуковский · выезд на дом</p>
    <h1>Эко загар, уход за лицом, брови и ресницы в Жуковском</h1>
    <p class="lead">Меня зовут Антонина Мазур — я косметолог-эстетист, мастер и преподаватель моментального загара. Со мной можно пройти весь комплекс процедур: от чистки лица до ухоженных бровей и идеально ровного загара.</p>
    {cta()}
  </div>
  {img("antonina-mazur-kosmetolog-zhukovskij.jpg", "Антонина Мазур — косметолог и мастер эко загара в Жуковском", 530, 900, "hero-img", eager=True)}
</section>

<section>
  <h2>Услуги и цены</h2>
  <div class="cards">
    <a class="card" href="/eko-zagar/">
      {img("eko-zagar-do-i-posle-1.jpg", "Эко загар в Жуковском — фото до и после", 874, 645)}
      <h3>Эко загар</h3>
      <p>Моментальный загар без солнца и солярия за одну процедуру. Пакеты «Стандарт» и «Всё включено», детский загар, выезд на дом.</p>
      <span class="from">от {rub(2900)}</span>
    </a>
    <a class="card" href="/uhod-za-licom/">
      {img("kombinirovannaya-chistka-lica-do-i-posle.jpg", "Чистка лица в Жуковском — фото до и после", 872, 415)}
      <h3>Уходы для лица</h3>
      <p>Чистки лица, пилинги, карбокситерапия, микротоки, массаж лица, безынъекционная биоревитализация на Janssen Cosmetics и DEMAX.</p>
      <span class="from">от {rub(1900)}</span>
    </a>
    <a class="card" href="/brovi-i-resnicy/">
      {img("laminirovanie-resnic-i-brovej.jpg", "Ламинирование ресниц и бровей в Жуковском", 889, 420)}
      <h3>Брови и ресницы</h3>
      <p>Ламинирование ресниц, долговременная укладка и архитектура бровей, окрашивание и коррекция.</p>
      <span class="from">от {rub(600)}</span>
    </a>
  </div>
</section>

<section class="split">
  {img("antonina-mazur-master-eko-zagara.jpg", "Антонина Мазур — мастер и преподаватель моментального загара", 700, 610)}
  <div>
    <h2>Обо мне</h2>
    <p>Я несколько раз в жизни круто меняла её размеренный ход: в 23 года вышла замуж за иностранца и на 15 лет уехала из страны, а во время пандемии сменила профессию и открыла свой первый бьюти-бизнес — в чужой стране, без поддержки.</p>
    <p>Сегодня я принимаю клиентов в Жуковском, выезжаю на дом по Жуковскому, Раменскому, Кратово, Малаховке и Белому берегу, а ещё обучаю мастеров эко загара с нуля.</p>
    <p><a class="more" href="/obuchenie/">Об обучении эко загару →</a></p>
  </div>
</section>

<section>
  <h2>Как записаться</h2>
  <p>Выберите удобное время в онлайн-записи или напишите мне в WhatsApp или Telegram — подскажу, какая процедура подойдёт именно вам.</p>
  {cta()}
  <p class="addr"><b>Адрес:</b> {escape(ADDRESS_TEXT)}. <a href="{YANDEX_MAP}" target="_blank" rel="noopener">Проложить маршрут</a><br>
  <b>Время работы:</b> {escape(HOURS_TEXT)}.</p>
</section>

<section>
  <h2>Отзывы клиентов</h2>
  <p class="lead">Рейтинг <b>★ {YANDEX_RATING}</b> на Яндекс Картах и награда «Хорошее место 2026». Клиенты отмечают внимательность, компетентность и результат после первой же процедуры.</p>
  <div class="cta"><a class="btn" href="{YANDEX_REVIEWS}" target="_blank" rel="noopener">Читать отзывы на Яндекс Картах</a></div>
</section>
"""
    pages["/"] = page(
        "/",
        "Эко загар и косметолог в Жуковском — Антонина Мазур",
        "Косметолог-эстетист Антонина Мазур в Жуковском: эко загар (моментальный загар) от 2900 ₽, чистка лица, пилинги, ламинирование ресниц и бровей. Выезд на дом. Онлайн-запись.",
        body,
        [business([
            offer_catalog("Эко загар", PRICE_TAN),
            offer_catalog("Уход за лицом", PRICE_FACE),
            offer_catalog("Брови и ресницы", PRICE_BROWS),
        ])],
        "Главная",
    )

    # --- Эко загар
    body = f"""
<section class="hero small">
  <div class="hero-text">
    <h1>Моментальный эко загар в Жуковском</h1>
    <p class="lead">Моментальный загар за одну процедуру: ровный естественный оттенок без солнца, солярия и пятен. Принимаю в Жуковском и выезжаю на дом.</p>
    {cta()}
  </div>
</section>

<section>
  <h2>Цены на эко загар</h2>
  {price_table(PRICE_TAN, TAN_NOTE)}
</section>

<section>
  <h2>Фото до и после</h2>
  <div class="gallery">
    {img("eko-zagar-do-i-posle-1.jpg", "Эко загар до и после — клиентка, Жуковский", 874, 645)}
    {img("eko-zagar-do-i-posle-2.jpg", "Моментальный загар для мужчин — до и после", 877, 620)}
    {img("eko-zagar-do-i-posle-3.jpg", "Эко загар до и после — ровный естественный оттенок", 875, 657)}
  </div>
</section>

<section>
  <h2>Чем хорош эко загар</h2>
  <ul class="ticks">
    <li>Без ультрафиолета — не сушит кожу и не ускоряет её старение.</li>
    <li>Результат сразу: идеально к отпуску, свадьбе, фотосессии, выпускному или выступлению.</li>
    <li>Оттенок подбирается под ваш тип кожи — загар выглядит естественно.</li>
    <li>В пакете «Всё включено» — аппаратный био-пилинг для увлажнения и пудра с шиммером для красивого мерцания.</li>
    <li>Можно загорать всей семьёй: есть детские пакеты, а при выезде на дом выезд оплачивается один раз.</li>
  </ul>
</section>

<section>
  <h2>Эко загар вместо солярия</h2>
  <p>Если вы ищете солярий в Жуковском, попробуйте эко загар. В солярии кожа темнеет под ультрафиолетом, и загар набирается за несколько сеансов. Эко загар — это лосьон с DHA: ровный оттенок появляется после одной процедуры, без ультрафиолета и риска обгореть.</p>
  <p>Важно: эко загар не защищает от солнца, поэтому на пляже и в отпуске всё равно нужен крем с SPF.</p>
</section>

{faq_html(FAQ_TAN)}

<section>
  <h2>Записаться на эко загар</h2>
  <p>Принимаю по адресу: {escape(ADDRESS_TEXT)}. Выезд на дом — Жуковский, Раменское, Малаховка, Кратово, Белый берег и другие населённые пункты по договорённости.</p>
  {cta()}
</section>
"""
    pages["/eko-zagar/"] = page(
        "/eko-zagar/",
        "Моментальный загар в Жуковском — эко загар от 2900 ₽, выезд на дом | Антонина Мазур",
        "Моментальный эко загар в Жуковском — альтернатива солярию без ультрафиолета: «Стандарт» 2900 ₽, «Всё включено» 3700 ₽, детский загар, выезд на дом. Фото до и после.",
        body,
        [business([offer_catalog("Эко загар", PRICE_TAN)]), faq_schema(FAQ_TAN),
         {"@context": "https://schema.org", "@type": "Service", "name": "Эко загар", "serviceType": "Моментальный загар",
          "provider": {"@id": SITE + "/#business"}, "areaServed": AREA,
          "offers": {"@type": "AggregateOffer", "lowPrice": 2100, "highPrice": 3700, "priceCurrency": "RUB"}}],
        "Эко загар",
    )

    # --- Лицо
    body = f"""
<section class="hero small">
  <div class="hero-text">
    <h1>Косметолог в Жуковском: чистка и уход за лицом</h1>
    <p class="lead">Косметолог-эстетист в Жуковском: ультразвуковая, комбинированная и атравматическая чистка лица, пилинги, японская карбокситерапия, микротоки, массаж лица. Работаю на профессиональной космецевтике Janssen Cosmetics (Германия) и DEMAX (Япония).</p>
    {cta()}
  </div>
</section>

<section>
  <h2>Цены на уход за лицом</h2>
  {price_table(PRICE_FACE)}
</section>

<section>
  <h2>Результаты процедур</h2>
  <figure>{img("kombinirovannaya-chistka-lica-do-i-posle.jpg", "Комбинированная чистка лица — до и после", 872, 415)}<figcaption>Комбинированная чистка лица</figcaption></figure>
  <figure>{img("kollagenovaya-terapiya-do-i-posle.jpg", "Коллагеновая терапия — до и после", 867, 412)}<figcaption>Коллагеновая терапия</figcaption></figure>
  <figure>{img("piling-lica-do-i-posle.jpg", "Пилинг лица — до и после", 872, 553)}<figcaption>Процедура пилинга</figcaption></figure>
</section>

{faq_html(FAQ_FACE)}

<section>
  <h2>Записаться к косметологу</h2>
  <p>Если не знаете, какую процедуру выбрать, напишите мне: подберу уход по типу и состоянию кожи. Адрес: {escape(ADDRESS_TEXT)}.</p>
  {cta()}
</section>
"""
    pages["/uhod-za-licom/"] = page(
        "/uhod-za-licom/",
        "Косметолог в Жуковском — чистка и уход за лицом, цены от 3500 ₽ | Антонина Мазур",
        "Косметолог в Жуковском: чистка лица (ультразвуковая, комбинированная, атравматическая), пилинги, карбокситерапия DEMAX, микротоки, массаж лица, биоревитализация. Цены и фото до и после.",
        body,
        [business([offer_catalog("Уходы для лица", PRICE_FACE)]), faq_schema(FAQ_FACE)],
        "Уходы для лица",
    )

    # --- Брови и ресницы
    body = f"""
<section class="hero small">
  <div class="hero-text">
    <h1>Ламинирование ресниц и бровей в Жуковском</h1>
    <p class="lead">Ламинирование ресниц, долговременная укладка бровей, архитектура, окрашивание и коррекция бровей. Выразительный взгляд без ежедневного макияжа.</p>
    {cta()}
  </div>
</section>

<section>
  <h2>Цены на брови и ресницы</h2>
  {price_table(PRICE_BROWS)}
</section>

<section>
  <h2>Фото работ</h2>
  {img("laminirovanie-resnic-i-brovej.jpg", "Ламинирование ресниц и долговременная укладка бровей — фото работ", 889, 420)}
</section>

{faq_html(FAQ_BROWS)}

<section>
  <h2>Записаться</h2>
  <p>Адрес: {escape(ADDRESS_TEXT)}. Процедуры можно совместить с уходом за лицом или эко загаром в один визит.</p>
  {cta()}
</section>
"""
    pages["/brovi-i-resnicy/"] = page(
        "/brovi-i-resnicy/",
        "Ламинирование ресниц и бровей в Жуковском — цены | Антонина Мазур",
        "Ламинирование ресниц 2600 ₽, долговременная укладка бровей 2500 ₽, архитектура бровей 1500 ₽, комбо ресницы + брови 4700 ₽. Жуковский. Онлайн-запись.",
        body,
        [business([offer_catalog("Брови и ресницы", PRICE_BROWS)]), faq_schema(FAQ_BROWS)],
        "Брови и ресницы",
    )

    # --- Обучение
    wa_ind = "https://wa.me/79917730120?text=%D0%97%D0%B4%D1%80%D0%B0%D0%B2%D1%81%D1%82%D0%B2%D1%83%D0%B9%D1%82%D0%B5!%20%D0%A5%D0%BE%D1%87%D1%83%20%D1%83%D0%B7%D0%BD%D0%B0%D1%82%D1%8C%20%D0%BF%D1%80%D0%BE%20%D0%BE%D0%B1%D1%83%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%20%D1%8D%D0%BA%D0%BE%20%D0%B7%D0%B0%D0%B3%D0%B0%D1%80%D1%83"
    body = f"""
<section class="hero small">
  <div class="hero-text">
    <h1>Обучение моментальному загару в Жуковском</h1>
    <p class="lead">Влюблю вас в эко загар, расскажу всю правду о нём и научу зарабатывать в этой бьюти-нише с полного нуля.</p>
  </div>
</section>
<section class="split">
  {img("antonina-mazur-master-eko-zagara.jpg", "Антонина Мазур — преподаватель моментального загара", 700, 610)}
  <div>
    <h2>Форматы обучения</h2>
    <ul class="ticks">
      <li><b>Индивидуальное обучение</b> — программа под ваш уровень и цели, максимум практики.</li>
      <li><b>Групповое обучение</b> — для тех, кто начинает с нуля.</li>
      <li><b>Обучение для салонов красоты</b> — запуск услуги эко загара в вашем салоне.</li>
    </ul>
    <p>Стоимость, программу и ближайшие даты уточняйте в WhatsApp или Telegram.</p>
    <div class="cta"><a class="btn primary" href="{wa_ind}" target="_blank" rel="noopener">Узнать об обучении</a><a class="btn" href="{TELEGRAM}" target="_blank" rel="noopener">Telegram</a></div>
  </div>
</section>
"""
    pages["/obuchenie/"] = page(
        "/obuchenie/",
        "Обучение эко загару (моментальному загару) — Антонина Мазур, Жуковский",
        "Курсы моментального загара с нуля: индивидуальное и групповое обучение, обучение для салонов красоты. Преподаватель — Антонина Мазур, Жуковский, Московская область.",
        body,
        [business()],
        "Обучение",
    )

    # --- Контакты
    body = f"""
<section>
  <h1>Контакты</h1>
  <div class="split contacts">
    <div>
      <p><b>Адрес:</b> {escape(ADDRESS_TEXT)}</p>
      <p><b>Телефон:</b> <a href="tel:{PHONE_RAW}">{PHONE}</a></p>
      <p><b>Время работы:</b> {escape(HOURS_TEXT)}</p>
      <p><b>Выезд на дом:</b> Жуковский, Раменское, Малаховка, Кратово, Белый берег и другие населённые пункты по договорённости.</p>
      <p><b>Запись:</b> онлайн или в мессенджерах.</p>
      {cta()}
      <p><a href="{TG_CHANNEL}" target="_blank" rel="noopener">Telegram-канал</a> · <a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram</a> · <a href="{YANDEX_REVIEWS}" target="_blank" rel="noopener">Отзывы на Яндекс Картах ★ {YANDEX_RATING}</a></p>
    </div>
    <iframe class="map" title="Mazur на Яндекс Картах: как добраться" loading="lazy"
      src="https://yandex.ru/map-widget/v1/org/mazur/242368060342/"></iframe>
  </div>
</section>
"""
    pages["/kontakty/"] = page(
        "/kontakty/",
        "Контакты и адрес — Антонина Мазур, косметолог в Жуковском",
        f"Адрес: {ADDRESS_TEXT}. Телефон {PHONE}. Запись онлайн, через WhatsApp и Telegram. Выезд на дом по Жуковскому и Раменскому округу.",
        body,
        [business()],
        "Контакты",
    )

    # --- Запись файлов
    for path, html in pages.items():
        d = os.path.join(OUT, path.strip("/"))
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8", newline="\n") as f:
            f.write(html)

    today = date.today().isoformat()
    urls = "\n".join(
        f"  <url><loc>{SITE}{p}</loc><lastmod>{today}</lastmod><priority>{'1.0' if p == '/' else '0.8'}</priority></url>"
        for p in pages
    )
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n')
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    write("price.yml", price_feed())
    write("CNAME", "mazzur.ru\n")
    write(".nojekyll", "")
    write("favicon.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#1a1a1a"/><text x="32" y="44" font-family="Arial,Helvetica,sans-serif" font-size="34" fill="#fff" text-anchor="middle">А<tspan fill="#c8102e">М</tspan></text></svg>\n')
    write("404.html", page("/404.html", "Страница не найдена — Антонина Мазур", "Страница не найдена.",
                           '<section><h1>Страница не найдена</h1><p><a href="/">Перейти на главную</a></p></section>', [], "404")
          .replace('<link rel="canonical" href="https://mazzur.ru/404.html">', '<meta name="robots" content="noindex">'))
    print("Готово:", ", ".join(pages))


# ------------------------------------------------------- ПРАЙС ДЛЯ ЯНДЕКСА ---
# Яндекс Бизнес забирает https://mazzur.ru/price.yml по ссылке, цены берутся из прайса выше.
# В карточке услуга видна отдельно от раздела, поэтому коротким названиям нужна расшифровка.
FEED_NAMES = {
    "Пакет «Всё включено»": "Моментальный эко загар, пакет «Всё включено»",
    "Пакет «Стандарт»": "Моментальный эко загар, пакет «Стандарт»",
    "«Стандарт Юниор»": "Детский эко загар «Стандарт Юниор», до 13 лет включительно",
    "«Всё включено Юниор»": "Детский эко загар «Всё включено Юниор», до 13 лет включительно",
    "Выезд по Жуковскому": "Эко загар на дому: выезд по Жуковскому",
    "Выезд в Раменское, Малаховку, Кратово, Белый берег": "Эко загар на дому: выезд в Раменское, Малаховку, Кратово, Белый берег",
    "Био-пилинг": "Био-пилинг перед эко загаром",
    "Финишная пудра с шиммером": "Финишная пудра с шиммером после эко загара",
    "«Деликатное очищение»": "Чистка лица «Деликатное очищение»",
    "Комбинированная чистка для мужчин": "Комбинированная чистка лица для мужчин",
    "Ультразвуковая чистка для мужчин": "Ультразвуковая чистка лица для мужчин",
    "Комбинированная чистка + пилинг": "Комбинированная чистка лица + пилинг",
}


# Фото услуг в карточке Яндекса (файлы в docs/img)
FEED_PHOTOS = {
    "Пакет «Всё включено»": "eko-zagar-vse-vklyucheno.jpg",
    "Рефреш загара «Стандарт»": "refresh-zagara-standart.jpg",
    "Рефреш загара «Всё включено»": "refresh-zagara-vse-vklyucheno.jpg",
    "Парафиновый СПА-уход": "parafinovyj-spa-uhod.jpg",
    "Классический массаж + гуаша (60 мин)": "massazh-lica-guasha.jpg",
    "Буккальный массаж лица (60 мин)": "bukkalnyj-massazh-lica.jpg",
    "Маска альгинатная или кремовая": "maska-alginatnaya.jpg",
}


def price_feed():
    cats, offers, ids = [], [], set()
    for url, group, sections in [
        ("/eko-zagar/", "Эко загар", PRICE_TAN),
        ("/uhod-za-licom/", "Уход за лицом", PRICE_FACE),
        ("/brovi-i-resnicy/", "Брови и ресницы", PRICE_BROWS),
    ]:
        for title, items in sections:
            if title in ("Дополнительно", "Комбо"):
                title = f"{group}: {title.lower()}"
            cat = len(cats) + 1
            cats.append(f'      <category id="{cat}">{escape(title)}</category>')
            for name, desc, price, subs in items:
                # id зависит от названия, а не от порядка: перестановка строк ничего не ломает
                oid = f"{url.strip('/')}-{zlib.crc32(name.encode('utf-8')):08x}"
                assert oid not in ids, name
                ids.add(oid)
                extra = "; ".join(f"{sub} — {sp} ₽" for sub, sp in subs)
                text = " ".join(t for t in (desc, extra[:1].upper() + extra[1:] + "." if extra else "") if t)
                offers.append(
                    f'      <offer id="{oid}">\n'
                    f"        <name>{escape(FEED_NAMES.get(name, name))}</name>\n"
                    f"        <vendor>{escape(NAME)}</vendor>\n"
                    f"        <price>{price}</price>\n"
                    f"        <currencyId>RUB</currencyId>\n"
                    f"        <categoryId>{cat}</categoryId>\n"
                    f"        <url>{SITE}{url}</url>\n"
                    + (f"        <picture>{SITE}/img/{FEED_PHOTOS[name]}</picture>\n" if name in FEED_PHOTOS else "")
                    + (f"        <description>{escape(text)}</description>\n" if text else "")
                    + "      </offer>"
                )
    nl = "\n"
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<yml_catalog date="{date.today().isoformat()}">
  <shop>
    <name>{escape(NAME)}</name>
    <company>{escape(NAME)}</company>
    <url>{SITE}/</url>
    <currencies>
      <currency id="RUB" rate="1"/>
    </currencies>
    <categories>
{nl.join(cats)}
    </categories>
    <offers>
{nl.join(offers)}
    </offers>
  </shop>
</yml_catalog>
"""


def write(name, text):
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()

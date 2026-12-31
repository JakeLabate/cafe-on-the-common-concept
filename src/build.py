"""Builds the site into the repo root. Run: python3 src/build.py"""
import hashlib, html, json, pathlib
SRC = pathlib.Path(__file__).resolve().parent
ROOT = SRC.parent

SITE = "https://jakelabate.github.io/cafe-on-the-common-concept/"
OFFICIAL = "https://cafeonthecommonwaltham.com/"
TEL = "+17816472456"
MAPS = "https://www.google.com/maps/dir/?api=1&amp;destination=Cafe+on+the+Common%2C+677+Main+St%2C+Waltham%2C+MA+02451"
INSTA = "https://www.instagram.com/cafe_on_the_common/"
MENU = json.loads((SRC / "menu.json").read_text())
PHOTOS = json.loads((SRC / "photos.json").read_text())
REVIEWS = json.loads((SRC / "reviews.json").read_text())
GOOGLE = "https://www.google.com/maps?cid=13822672471613822906"
TRIP = "https://www.tripadvisor.com/Restaurant_Review-g41880-d4158163-Reviews-Cafe_on_the_Common-Waltham_Massachusetts.html"
e = html.escape

def ver(p):
    return hashlib.sha1((ROOT / p).read_bytes()).hexdigest()[:8]

BUSINESS = {
    "@context": "https://schema.org", "@type": "CafeOrCoffeeShop", "@id": SITE + "#business",
    "name": "Café on the Common", "url": SITE, "sameAs": [OFFICIAL, INSTA],
    "image": [SITE + "assets/img/" + f for f in ("window-2048.webp", "room-1046.webp", "building-1188.webp")],
    "telephone": "+1-781-647-2456", "foundingDate": "2004",
    "address": {"@type": "PostalAddress", "streetAddress": "677 Main St", "addressLocality": "Waltham",
                "addressRegion": "MA", "postalCode": "02451", "addressCountry": "US"},
    "geo": {"@type": "GeoCoordinates", "latitude": 42.37631, "longitude": -71.23716},
    "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
        "dayOfWeek": ["https://schema.org/" + d for d in ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")],
        "opens": "07:00", "closes": "16:00"}],
    "priceRange": "$", "menu": SITE + "menu/", "servesCuisine": ["Coffee", "Tea", "Breakfast", "Sandwiches"]}

def menu_schema():
    secs = []
    for s in MENU:
        items = []
        for i in s["items"]:
            it = {"@type": "MenuItem", "name": i["name"]}
            if i.get("desc"): it["description"] = i["desc"]
            if i["sizes"]:
                it["offers"] = [{"@type": "Offer", "price": f"{float(p):.2f}", "priceCurrency": "USD", **({"name": n} if n else {})} for n, p in i["sizes"]]
            items.append(it)
        secs.append({"@type": "MenuSection", "name": s["title"], "hasMenuItem": items})
    return {"@context": "https://schema.org", "@type": "Menu", "@id": SITE + "menu/#menu", "name": "Café on the Common menu",
            "url": SITE + "menu/", "inLanguage": "en", "hasMenuSection": secs}

def crumbs():
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Café on the Common", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Menu", "item": SITE + "menu/"}]}

def ld(*blocks):
    return "".join('<script type="application/ld+json">' + json.dumps(b, ensure_ascii=False).replace("</", "<\\/") + "</script>\n" for b in blocks)

def page(path, title, desc, body, schema="", base="", cls=""):
    f = base + "assets/fonts/"
    here = lambda p: ' aria-current="page"' if p == path else ""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="noindex, follow">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Café on the Common (concept)">
<meta property="og:title" content="{e(title)} (design concept)">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}assets/img/share.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="The front window of Café on the Common, with gold lettering and neon signs">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#17191c">
<link rel="icon" href="{base}assets/img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="{base}assets/img/favicon-48.png" sizes="48x48" type="image/png">
<link rel="apple-touch-icon" href="{base}assets/img/apple-touch-icon.png">
<link rel="preload" href="{f}alegreya-sc-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{f}alegreya-sans-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{base}assets/site.css?v={ver('assets/site.css')}">
{schema}</head>
<body{f' class="{cls}"' if cls else ''}>
<a class="skip" href="#main">Skip to content</a>
<p class="concept"><span>A design concept, not the café's own website.</span> <a href="{OFFICIAL}">Go to the official site</a></p>
<header class="top">
<nav aria-label="Main">
<a class="home" href="{base or './'}"{here('')}>Café on the Common</a>
<ul><li><a href="{base}menu/"{here('menu/')}>Menu</a></li><li><a href="{base}#inside">Inside</a></li><li class="opt"><a href="{base}#reviews">Reviews</a></li><li><a href="{base}#visit">Visit</a></li><li><a class="call" href="tel:{TEL}"><span class="long">781-647-2456</span><span class="short">Call</span></a></li></ul>
</nav>
{body}
<footer class="foot">
<div>
<p class="sign">Café on the Common</p>
<p>677 Main St, Waltham, MA 02451<br><a href="tel:{TEL}">781-647-2456</a><br>7 AM to 4 PM, every day</p>
</div>
<ul><li><a href="{base}menu/">Menu</a></li><li><a href="{base}#visit">Hours and directions</a></li><li><a href="{INSTA}">Instagram</a></li></ul>
<p class="fine">This is an unofficial concept made to show what the café's website could be. The café did not commission it and has not checked it. For anything that matters, call the café or see <a href="{OFFICIAL}">cafeonthecommonwaltham.com</a>. Each photo and review belongs to the person or business named beside it, and is used here only to show the idea. This site has no sign-ups, cookies or trackers.</p>
</footer>
<script src="{base}assets/site.js?v={ver('assets/site.js')}" defer></script>
</body>
</html>
"""

def img(k, base="", sizes="100vw", eager=False):
    v = PHOTOS[k]; W, H = v["size"]
    ss = ", ".join(f"{base}assets/img/{k}-{w}.webp {w}w" for w in v["widths"])
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return f'<img src="{base}assets/img/{k}-{v["widths"][0]}.webp" srcset="{ss}" sizes="{sizes}" width="{W}" height="{H}" alt="{e(v["alt"])}" {load}>'

def credit(k):
    v = PHOTOS[k]
    url = v.get("url") or (GOOGLE if v["src"] == "Google" else TRIP)
    who = v["src"] + " traveler" if v["by"] == "Traveler photo" else f'{v["by"]}, {v["src"]}'
    return f'<a class="by" href="{url}">Photo: {e(who)}{", " + v["date"] if v["date"] else ""}</a>' + (' <a class="by" href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA 3.0</a>' if v.get("licence", "").startswith("CC") else "")

def fig(k, cap="", base="", sizes="(max-width: 800px) 100vw, 50vw"):
    v = PHOTOS[k]; a = v["size"][0] / v["size"][1]
    c = f"<b>{cap}</b>" if cap else ""
    return f'<figure class="{"w" if a > 1.1 else "t"}" style="--r:{a:.3f}">{img(k, base, sizes)}<figcaption>{c}{credit(k)}</figcaption></figure>'

def quote(q):
    who = e(q["who"]) + (f', {e(q["from"])}' if q.get("from") else "")
    score = f'{q["score"]} of 5. ' if q.get("score") else ""
    return (f'<li><blockquote cite="{e(q["url"])}"><p>{e(q["text"])}</p></blockquote>'
            f'<p class="who"><b>{who}</b> <span>{score}<a href="{e(q["url"])}">{e(q["src"])}, {e(q["date"])}</a></span></p></li>')

def prices(sizes):
    if not sizes: return ""
    return '<p class="pr">' + "".join(f'<span>{f"<i>{e(n)}</i> " if n else ""}{e(p)}</span>' for n, p in sizes) + "</p>"

def item(i, h="h3"):
    c = ("star " if i.get("star") else "") + ("one" if len(i["sizes"]) == 1 and not i["sizes"][0][0] else "")
    o = f'<li class="{c.strip()}">' if c else "<li>"
    o += f'<{h}>{e(i["name"])}</{h}>{prices(i["sizes"])}'
    if i.get("desc"): o += f'<p class="ds">{e(i["desc"])}</p>'
    if i.get("list"): o += "<dl>" + "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in i["list"]) + "</dl>"
    return o + "</li>"

def board(s):
    pic = f'<figure class="bp">{img(s["photo"], "../", "(max-width: 560px) 100vw, (max-width: 1100px) 50vw, 33vw")}<figcaption>{credit(s["photo"])}</figcaption></figure>' if s.get("photo") else ""
    note = f'<p class="nt">{e(s["note"])}</p>' if s["note"] else ""
    tail = ""
    if s.get("tail"):
        tail = f'<div class="tail"><h3>{e(s["tail"]["title"])}</h3><p>{", ".join(e(x) for x in s["tail"]["list"])}</p></div>'
    return (f'<section class="board c-{s["color"]}" id="{s["id"]}" aria-labelledby="h-{s["id"]}">{pic}<div class="slate"><h2 id="h-{s["id"]}">{e(s["title"])}</h2>{note}'
            f'<ul>{"".join(item(i) for i in s["items"])}</ul>{tail}</div></section>')

def pick(sec, *names):
    s = next(x for x in MENU if x["id"] == sec)
    return "".join(item(next(i for i in s["items"] if i["name"] == n), "h4") for n in names)

DRINKS = [
    ("espresso", "Espresso", "A short, intense shot. Caramel crema is a sign of a good one."),
    ("latte", "Latte", "Espresso with steamed milk and a little foam."),
    ("cappuccino", "Cappuccino", "Espresso with steamed milk, and mostly foam."),
    ("mocha", "Mocha", "Like a latte, but with an added shot of chocolate."),
    ("americano", "Americano", "Espresso and water. Like coffee, but with a kick."),
    ("matcha", "Matcha", "Green tea powder steamed in milk. Strong and earthy."),
]

def home():
    marks = [
        (12.5, 55, "Loose leaf tea", "Black, green, oolong and herbal, kept in jars. Small 2.95, large 3.95."),
        (19.5, 12, "Twelve syrups", "Vanilla, caramel, hazelnut, lavender, cherry, gingerbread and more. The list is on the first board."),
        (42, 41, "Three roasts", "Birdwatchers is light, Moka Sumatra medium, Ring of Fire dark. All organic and fair trade."),
        (77, 80, "Pastries", "Under the lid by the register. See what is left when you get here."),
    ]
    dots = "".join(f'<span class="dot" style="left:{x}%;top:{y}%" aria-hidden="true">{n}</span>' for n, (x, y, _, _) in enumerate(marks, 1))
    caps = "".join(f"<li><h3>{t}</h3><p>{d}</p></li>" for _, _, t, d in marks)
    opts = "".join(f'<li><button type="button" data-drink="{k}" aria-pressed="{"true" if k == "latte" else "false"}"><b>{n}</b><span>{d}</span></button></li>' for k, n, d in DRINKS)
    G, T = REVIEWS["google"], REVIEWS["tripadvisor"]
    bars = "".join(f'<li><span>{5 - n} star</span><i style="--w:{v / max(G["split"]) * 100:.1f}%"></i><span>{v}</span></li>' for n, v in enumerate(G["split"]))
    body = f"""</header>
<main id="main">
<section class="front">
<picture><source media="(max-width: 700px)" srcset="assets/img/window-m-1100.webp">{img("window", eager=True)}</picture>
<div class="sill">
<div><h1>Coffee, breakfast and lunch, right on Waltham Common</h1></div>
<div class="now"><p class="state" data-state>Open 7 AM to 4 PM, every day</p>
<p>677 Main St. <a href="#reviews">{G["rating"]} on Google from {G["count"]} reviews</a>.</p>
<p class="acts"><a class="btn" href="menu/">See the menu</a><a class="btn line" href="{MAPS}">Get directions</a></p></div>
</div>
<p class="under">{credit("window")}</p>
</section>

<section class="eat" aria-labelledby="h-eat">
<div class="lead">
{fig("croissant", "Bacon, egg and cheddar on a croissant")}
<div><h2 id="h-eat">What people order</h2>
<blockquote cite="{GOOGLE}"><p>Top 3 breakfast sandwich I've ever had.</p></blockquote>
<p class="who"><b>John O</b> <span>5 of 5. <a href="{GOOGLE}">Google, December 2026</a></span></p>
<p class="say2">Breakfast runs from 7. Lunch starts at 11, and the sandwiches come with chips.</p>
<p><a class="btn gold" href="menu/">See the whole menu</a></p></div>
</div>
<div class="row">{fig("sandwich", "A lunch sandwich, with avocado and pickled onion")}{fig("pastry", "A seeded pastry and a latte")}{fig("latte", "Latte")}{fig("affogato", "Affogato, when it is on")}</div>
<div class="row">{fig("cappuccino", "Cappuccino and a cookie")}{fig("takeaway", "To go, with cinnamon")}{fig("tea", "Loose leaf tea, 2.95 or 3.95")}</div>
</section>

<section class="rooms" id="inside" aria-labelledby="h-rooms">
<div class="wallhead"><h2 id="h-rooms">Take a table, or the couch</h2><p>Two rooms with high ceilings, marble-top tables, plants and old photos of Waltham. There is Wi-Fi, too.</p></div>
<div class="row">{fig("room", "The front room, looking through to the second one")}{fig("backroom", "The back room, with the couch")}</div>
<div class="row">{fig("counter-2021", "Scones and muffins under glass")}{fig("bistro", "The bistro chairs, back in 2010")}</div>
</section>

<section class="counter" aria-labelledby="h-counter">
<h2 id="h-counter">Order at the counter</h2>
<div class="pan" tabindex="0" role="region" aria-label="Photo of the counter, scrolls sideways on small screens"><div class="ph">
<img src="assets/img/counter-1800.webp" srcset="assets/img/counter-1200.webp 1200w, assets/img/counter-1800.webp 1800w, assets/img/counter-2700.webp 2700w" sizes="(max-width: 800px) 1200px, 100vw" width="1800" height="483" alt="Behind the counter: jars of loose leaf tea, flavor syrups, coffee grinders and brewers. A staff member in a red plaid shirt smiles beside the pastry case." loading="lazy" decoding="async">{dots}</div></div>
<ol class="caps">{caps}</ol>
</section>

<section class="reviews" id="reviews" aria-labelledby="h-rev">
<h2 id="h-rev">What people say</h2>
<div class="scores">
<div class="sc"><p class="num">{G["rating"]}</p><p><b>out of 5 on Google</b><br>{G["count"]} reviews<br><a href="{GOOGLE}">Read them all</a></p></div>
<ul class="bars" aria-label="Google reviews by star rating">{bars}</ul>
<div class="sc"><p class="num">{T["rating"]}</p><p><b>out of 5 on Tripadvisor</b><br>{T["count"]} reviews<br><a href="{TRIP}">Read them all</a></p></div>
</div>
<ul class="quotes">{"".join(quote(q) for q in REVIEWS["quotes"])}</ul>
<p class="read">Quotes are word for word, some shortened. Scores are from the listings on {REVIEWS["read"]}.</p>
</section>

<section class="wall" aria-labelledby="h-boards">
<div class="wallhead two"><div><h2 id="h-boards">On the boards</h2><p>The menu is chalked up over the counter. Lunch and salad prices here are from the July 2026 boards.</p></div>
<figure class="wide">{img("boards", sizes="(max-width: 800px) 92vw, 55vw")}<figcaption>{credit("boards")}</figcaption></figure></div>
<div class="boards three">
<div class="board c-yellow"><div class="slate"><h3>Breakfast</h3><ul>{pick("breakfast", "Breakfast sandwich", "Breakfast rollup", "Quiche of the day")}</ul></div></div>
<div class="board c-orange"><div class="slate"><h3>Lunch, from 11</h3><ul>{pick("lunch", "Walt Ham", "Chicken", "Garden Club")}</ul></div></div>
<div class="board c-green"><div class="slate"><h3>In the cup</h3><ul>{pick("tea", "Waltham Fog", "Loose leaf tea")}{pick("espresso", "Café latte")}</ul></div></div>
</div>
<p class="more"><a class="btn dark" href="menu/">Read all six boards</a></p>
</section>

<section class="learn" aria-labelledby="h-learn">
<div class="cupside"><svg class="cup" viewBox="0 0 360 300" role="img" aria-label="Diagram of what is in the cup"><defs><clipPath id="inner"><path d="M58 40h190v132q0 62 -62 62h-66q-62 0 -62 -62z"/></clipPath></defs>
<g clip-path="url(#inner)"><rect class="ly" data-l="0" x="50" width="206" height="200"/><rect class="ly" data-l="1" x="50" width="206" height="200"/><rect class="ly" data-l="2" x="50" width="206" height="200"/><rect class="ly" data-l="3" x="50" width="206" height="200"/></g>
<path class="chalk" d="M52 34h202v138q0 68 -68 68h-66q-68 0 -68 -68zM254 74h22q44 0 44 42t-44 42h-24M30 270h246"/></svg>
<ul class="key" data-key aria-live="polite"><li>A little foam</li><li>Steamed milk</li><li>Espresso</li></ul></div>
<div><h2 id="h-learn">Let's learn about coffee</h2>
<p>The café once chalked this lesson on its sandwich board. Pick a drink to see inside the cup.</p>
<ul class="drinks">{opts}</ul></div>
</section>

<section class="story" id="story" aria-labelledby="h-story">
<h2 id="h-story">Small, independent, and here since 2004</h2>
<div class="cols">
<p>The café opened in 2004 in the old Allegro Printing storefront, across Main Street from the Common. In 2006 it spread into the space next door, which started out as an ice cream shop called Sebastian and Alexander's. Now it is two adjoining rooms with couches, marble-top tables and big windows.</p>
<p>The view is older. Waltham had no real center until the 1830s, when the Boston Manufacturing Company gave the town the land that became the Common. It is about 2.4 acres of tall trees, paths and monuments, with City Hall on one corner and a bandstand near the middle.</p>
</div>
<div class="row">{fig("building", "The corner of Main Street, 2010")}{fig("pillar", "The sign on the corner")}</div>
<div class="row">{fig("common", "The Common, across the street")}{fig("postcard", "City Hall and the Common on an old postcard")}</div>
</section>

<section class="visit" id="visit" aria-labelledby="h-visit">
<div class="info"><h2 id="h-visit">Come by</h2>
<p class="big">677 Main St<br>Waltham, MA 02451</p>
<p class="big">7 AM to 4 PM, every day</p>
<p>Lunch starts at 11. Holidays can differ, so call first.</p>
<p class="acts"><a class="btn dark" href="{MAPS}">Get directions</a><a class="btn dark line" href="tel:{TEL}">Call 781-647-2456</a></p>
<ul class="facts">
<li><b>Getting in</b> Wheelchair accessible entrance, seating and restroom.</li>
<li><b>Staying</b> Wi-Fi, couches and tables. Order to stay or to go.</li>
<li><b>Paying</b> Cards and tap to pay.</li>
<li><b>By train or bus</b> Waltham station is on the far side of the Common, on Carter St. Fitchburg Line trains and buses 61, 70, 553, 554, 556 and 558 stop there.</li>
<li><b>By car</b> Street parking nearby.</li>
</ul></div>
<figure class="doorp">{img("door", sizes="(max-width: 1100px) 50vw, 27vw")}<figcaption><b>Look for 677 over the door</b>{credit("door")}</figcaption></figure>
<figure class="map"><svg viewBox="0 0 640 560" role="img" aria-label="Map: the café is on the north side of Main Street near Moody Street, facing Waltham Common. City Hall is on the corner of Main and Elm. The train station is on Carter Street, south of the Common.">
<rect class="m-bg" width="640" height="560"/>
<path class="m-green" d="M176 170h300v250H176z"/>
<path class="m-walk" d="M176 170l300 250M176 420l210 -175M326 170v250"/>
<g class="m-trees"><circle cx="214" cy="236" r="15"/><circle cx="236" cy="322" r="17"/><circle cx="210" cy="372" r="15"/><circle cx="290" cy="212" r="14"/><circle cx="374" cy="372" r="17"/><circle cx="438" cy="336" r="15"/><circle cx="290" cy="388" r="13"/><circle cx="414" cy="276" r="12"/></g>
<path class="m-road" d="M0 140h640M146 0v560M506 140v420M146 450h494"/>
<path class="m-rail" d="M0 522h640"/>
<path class="m-bldg" d="M384 176h84v58h-84z"/><path class="m-stand" d="M326 280l15 9v16l-15 9l-15 -9v-16z"/>
<path class="m-bldg" d="M250 470h120v22H250z"/>
<g class="m-t"><text x="575" y="141">Main St</text><text x="146" y="320" transform="rotate(-90 146 320)">Moody St</text><text x="146" y="62" transform="rotate(-90 146 62)">Lexington St</text><text x="506" y="320" transform="rotate(-90 506 320)">Elm St</text><text x="580" y="451">Carter St</text></g>
<g class="m-l"><text x="426" y="210">City Hall</text><text x="326" y="336">Bandstand</text><text x="250" y="270" class="m-c">The Common</text><text x="310" y="512">Waltham station</text></g>
<g class="m-pin"><path d="M196 128l-14 -20h28z"/><rect x="162" y="40" width="236" height="68" rx="3"/><text x="280" y="70">Café on the Common</text><text x="280" y="94" class="sm">677 Main St</text></g>
</svg><figcaption><b>Across from the Common</b>Not to scale. North is up.</figcaption></figure>
</section>
</main>"""
    return page("", "Café on the Common | Coffee, breakfast and lunch in Waltham, MA",
                "Independent café at 677 Main St, right on Waltham Common. Organic, fair trade coffee, loose leaf tea, breakfast sandwiches and lunch. Open 7 AM to 4 PM, every day.",
                body, ld(BUSINESS))

BUILD = [
    ("base", "Bread or wrap", "radio", ["Whole wheat", "Sourdough", "Ciabatta", "Tomato wrap", "Wheat wrap", "Spinach wrap"]),
    ("meat", "Meat", "radio", ["No meat", "Chicken", "Chicken salad", "Turkey", "Ham"]),
    ("cheese", "Cheese", "radio", ["No cheese", "Swiss", "Provolone", "Muenster", "Cheddar", "Feta"]),
    ("veg", "Veggies", "checkbox", ["Romaine", "Mesclun", "Tomato", "Red onion", "Roasted red pepper", "Cucumber", "Avocado"]),
    ("spread", "Spread", "checkbox", ["Dijon", "Mayo", "Pesto", "Hummus", "Zesty aioli", "Hot sauce"]),
]

def menu():
    start = {"Sourdough", "Turkey", "Cheddar", "Tomato", "Romaine", "Dijon"}
    sets = "".join(
        f'<fieldset><legend>{t}</legend>' + "".join(
            f'<label><input type="{ty}" name="{n}" value="{e(o.split(" (")[0])}"{" checked" if o in start else ""}><span>{e(o)}</span></label>' for o in os) + "</fieldset>"
        for n, t, ty, os in BUILD)
    jump = "".join(f'<li><a href="#{s["id"]}">{e(s["title"].split(",")[0].replace(" and everything else", ""))}</a></li>' for s in MENU) + '<li><a href="#build">Build your own</a></li>'
    body = f"""<div class="mast small"><h1>Menu</h1><p>Open 7 AM to 4 PM, every day. Lunch from 11.</p></div>
</header>
<main id="main" class="menu">
<figure class="band">{img("counter-low", "../", eager=True)}<figcaption>{credit("counter-low")}</figcaption></figure>
<nav class="jump" aria-label="Menu sections"><ul>{jump}</ul></nav>
<p class="pnote">Lunch and salad prices are from the July 2026 boards. Breakfast and drink prices come from older photos of the boards, so some may have gone up. Where the new price could not be read, it says so. The board at the counter has the last word. Allergies? Ask at the counter.</p>
<div class="boards all">{"".join(board(s) for s in MENU)}</div>
<section class="build" id="build" aria-labelledby="h-build">
<div><h2 id="h-build">Build your own</h2>
<p>Choose what goes in, then show this ticket at the counter. $12 on the July 2026 board, $3 more with meat, chips included. Nothing is sent from this page.</p>
<form onsubmit="return false">{sets}</form></div>
<div class="ticket" aria-live="polite"><p class="th">For the counter</p><p class="ord" data-ticket>Turkey and cheddar on sourdough, with romaine, tomato and dijon.</p><p class="tf">With chips. <b data-total>$15</b></p></div>
</section>
</main>"""
    return page("menu/", "Menu | Café on the Common, Waltham, MA",
                "The full menu at Café on the Common in Waltham: drip coffee, espresso, loose leaf tea, the Waltham Fog, breakfast sandwiches, salads and lunch, with photos and board prices.",
                body, ld(menu_schema(), crumbs()), "../")

def lost():
    body = f"""<div class="mast small"><h1>Nothing on this board</h1><p>That page does not exist. The coffee does.</p></div>
</header>
<main id="main" class="lost"><p><a class="btn dark" href="{SITE}">Back to the café</a> <a class="btn dark line" href="{SITE}menu/">See the menu</a></p></main>"""
    return page("404.html", "Page not found | Café on the Common", "That page does not exist.", body, "", SITE)

def write(p, s):
    assert "\u2014" not in s and "\u2013" not in s, p
    f = ROOT / p; f.parent.mkdir(exist_ok=True); f.write_text(s); print(p, len(s))

write("index.html", home()); write("menu/index.html", menu()); write("404.html", lost())
write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n")
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
      + "".join(f"<url><loc>{SITE}{p}</loc><lastmod>2026-12-31</lastmod></url>\n" for p in ("", "menu/")) + "</urlset>\n")
write(".nojekyll", "")

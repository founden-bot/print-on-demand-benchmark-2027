"""Rebuild everything on this repository's page and README that states a price.

Reads BestPrintOnDemand's public API (no key), checks every figure it needs is there, then writes:
  docs/index.html   the profit table, the written answers and their structured data
  README.md         the same profit table
  docs/2027-printify-printful-gelato-etsy-shopify-tiktok-margins.csv   the Google Sheets feed
  docs/<question>.html  four questions sellers ask when they start: order deadlines, paid plans, TikTok Shop, start-up cost
  docs/<product>.html  one page per bestseller: every supplier's price for it, and what a sale leaves
  docs/sitemap.xml  the date of the last change
Nothing is written when a figure is missing, so the page keeps its last complete reading.
"""
import csv
import datetime as dt
import html
import io
import json
import pathlib
import re
import sys
import time
import urllib.parse
import urllib.request

from quotes import SITE, anchor, checked_offer, comparison_choice, link, quote, selection, verify_links

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGE = "https://founden-bot.github.io/print-on-demand-benchmark-2027/"
UA = "print-on-demand-benchmark-2027 refresh (+https://github.com/founden-bot/print-on-demand-benchmark-2027)"
THREE = ["Printify", "Printful", "Gelato"]
CSV_NAME = "2027-printify-printful-gelato-etsy-shopify-tiktok-margins.csv"

# slug, name in the table, short name in a sentence, blank, example selling price, print size
PRODUCTS = [
    ("unisex-tee", "Unisex Jersey Tee (Bella+Canvas 3001)", "T-shirt", "Bella+Canvas 3001", 25, None),
    ("heavyweight-tee", "Heavyweight Tee (Comfort Colors 1717)", "heavyweight tee", "Comfort Colors 1717", 30, None),
    ("pullover-hoodie", "Pullover Hoodie (Gildan 18500)", "hoodie", "Gildan 18500", 45, None),
    ("crewneck-sweatshirt", "Crewneck Sweatshirt (Gildan 18000)", "sweatshirt", "Gildan 18000", 38, None),
    ("mug-11oz", "Ceramic Mug (11 oz)", "mug", None, 18, None),
    ("poster-matte", "Matte Poster (18x24 in)", "18x24 in poster", None, 24, "18x24"),
    ("tote-bag", "Cotton Tote Bag", "tote bag", None, 20, None),
]


# Which shops each supplier's own connection reaches, read from the suppliers' own pages on December 29, 2026. A supplier
# is never named for a shop it does not reach: Fourthwall's link to Etsy is still a test, so it has no Etsy figure here.
REACH = {
    "Printify": {"etsy", "shopify", "tiktok"},
    "Printful": {"etsy", "shopify", "tiktok"},
    "Gelato": {"etsy", "shopify", "tiktok"},
    "Tapstitch": {"etsy", "shopify", "tiktok"},
    "Teelaunch": {"etsy", "shopify", "tiktok"},
    "Inkthreadable": {"etsy", "shopify", "tiktok"},
    "CustomCat": {"etsy", "shopify"},
    "PrintKK": {"etsy", "shopify"},
    "Apliiq": {"etsy", "shopify"},
    "Two Fifteen": {"etsy", "shopify"},
    "Podbase": {"etsy", "shopify"},
    "Fourthwall": {"tiktok"},
}
SHOPS = [("etsy", "Etsy"), ("shopify", "Shopify"), ("tiktok", "TikTok Shop")]


def reaches(offers, shop):
    return [o for o in offers if shop in REACH.get(o["supplier"], set())]


def get(path, **params):
    url = f"{SITE}/api/v1/{path}" + ("?" + urllib.parse.urlencode(params) if params else "")
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=40) as r:
                return json.load(r)
        except Exception:
            if attempt == 2:
                raise
            time.sleep(5 * (attempt + 1))


def usd(n):
    return ("-$" if n < 0 else "$") + f"{abs(n):.2f}"


def fee(price, share, fixed):
    """A channel's fees, rounded to the cent the way a shop is charged."""
    return int((price * share + fixed) * 100 + 0.5 + 1e-7) / 100


def keeps(price, cost):
    """What one sale leaves after the channel's fees, the seller paying US shipping."""
    return {
        "etsy": round(price - cost - fee(price, 0.095, 0.45), 2),
        "shopify": round(price - cost - fee(price, 0.029, 0.30), 2),
        "tiktok": round(price - cost - fee(price, 0.06, 0), 2),
    }


def sentence(parts):
    return parts[0] if len(parts) == 1 else ", ".join(parts[:-1]) + " and " + parts[-1]


def priced(offers, blank=None):
    rows = [o for o in offers if o.get("totalUsd") and not o.get("shippingEstimated") and (blank is None or o.get("blank") == blank)]
    return sorted(rows, key=lambda o: o["totalUsd"])


def between(text, name, new, comment=("<!-- ", " -->")):
    a, b = f"{comment[0]}live:{name}{comment[1]}", f"{comment[0]}/live:{name}{comment[1]}"
    if text.count(a) != 1 or text.count(b) != 1:
        sys.exit(f"markers for {name} not found once")
    return text[: text.index(a) + len(a)] + "\n" + new + "\n" + text[text.index(b):]


today = dt.datetime.now(dt.timezone.utc).date()
DAY = f"{today:%B} {today.day}, {today.year}"

table = []
for slug, name, short, blank, price, size in PRODUCTS:
    params = {"sell_price": price, "channel": "etsy"}
    if size:
        params["print_size"] = size
    data = get(f"products/{slug}/costs", **params)
    selection(data["product"]["page"], slug, size, price)
    offers = [checked_offer(data, o, slug, size, price) for o in priced(data["offers"], blank)]
    for o in reaches(offers, "etsy"):
        if (o.get("profit") or {}).get("profitUsd") != keeps(price, o["totalUsd"])["etsy"]:
            raise ValueError(f"{slug} does not match the Etsy quote for {o['supplier']}")
    three = {s: next((o for o in offers if o["supplier"] == s), None) for s in THREE}
    if not all(three.values()):
        sys.exit(f"{slug}: no complete price for {[s for s, o in three.items() if not o]}")
    best = min(THREE, key=lambda s: three[s]["totalUsd"])
    table.append({"slug": slug, "size": size, "category": data["product"]["category"].lower().replace(" ", "-"), "name": name, "short": short, "blank": blank, "price": price, "three": three, "best": best, "offers": offers, "all": priced(data["offers"])})

by = {r["slug"]: r for r in table}
duel = get("compare", supplier_a="printify", supplier_b="printful")
mug25 = reaches(priced(get("products/mug-11oz/costs", sell_price=25, channel="etsy")["offers"]), "etsy")
types = len(json.loads((ROOT / "docs/benchmark.json").read_text())["rows"])
surcharge = {o.get("shippingSurchargeUsd") for r in table for o in r["three"].values()}

# --- the table -------------------------------------------------------------------------------------
cell = '<td class="n">{}</td>'
rows_html = []
for r in table:
    k = keeps(r["price"], r["three"][r["best"]]["totalUsd"])
    rows_html.append(
        f'            <tr><td><a href="{html.escape(quote(r))}" target="_blank" rel="noopener">{html.escape(r["name"])}</a></td>'
        + cell.format(usd(r["price"]))
        + "".join(f'<td class="n{" low" if s == r["best"] else ""}">{anchor(usd(r["three"][s]["totalUsd"]), quote(r, r["three"][s]))}</td>' for s in THREE)
        + f'<td class="low">{r["best"]}</td>'
        + "".join(cell.format(anchor(usd(k[c]), quote(r, shop=c))) for c in ("etsy", "shopify", "tiktok"))
        + "</tr>"
    )

rows_md = []
for r in table:
    k = keeps(r["price"], r["three"][r["best"]]["totalUsd"])
    rows_md.append(
        f'| [{r["name"]}]({quote(r, medium="readme", source="github")}) | {usd(r["price"])} | '
        + " | ".join(usd(r["three"][s]["totalUsd"]) for s in THREE)
        + f' | **{r["best"]}** | **{usd(k["etsy"])}** | **{usd(k["shopify"])}** | **{usd(k["tiktok"])}** |'
    )

# --- the written answers ---------------------------------------------------------------------------
tee, mug, poster = by["unisex-tee"], by["mug-11oz"], by["poster-matte"]
cost_list = lambda offers: sentence([f'{usd(o["totalUsd"])} at {o["supplier"]}' for o in offers])
keep_list = lambda price, offers: sentence([f'{usd(keeps(price, o["totalUsd"])["etsy"])} with {o["supplier"]}' for o in offers])
three_sorted = lambda r: sorted(r["three"].values(), key=lambda o: o["totalUsd"])

printify_wins = [r["short"] for r in table if r["three"]["Printify"]["totalUsd"] < r["three"]["Printful"]["totalUsd"]]
if len(printify_wins) == len(table):
    seven = f"On all {len(table)} products in the table above, though, Printify costs less than Printful."
elif not printify_wins:
    seven = f"On all {len(table)} products in the table above, though, Printful costs less than Printify."
else:
    seven = f"In the table above Printify costs less than Printful for the {sentence(printify_wins)}, and Printful for the rest."

wins = duel["lowerTotal"]
tee_low, tee_top = three_sorted(tee)[0], three_sorted(tee)[-1]
target = lambda cost, pct, fixed: (cost + fixed) / (1 - pct - 0.30)

QA = [
    ("Is there a free tool that compares Printify, Printful and Gelato costs?",
     f"Yes, the calculator on this page. Pick one of {types} product types, your price and where you sell, and it shows what each supplier charges to print and deliver it in the US and what you keep after the shop's fees. There is no account and no email form, and the prices are read again every day."),
    ("Which print-on-demand supplier is cheapest for a Bella+Canvas 3001 T-shirt with US shipping?",
     f"On {DAY}, one printed Bella+Canvas 3001 delivered in the US cost {cost_list(tee['offers'][:5])}. That is the shirt, a front print and shipping, on each supplier's free plan."),
    ("How much profit does a $25 T-shirt leave on Etsy?",
     f"With free US shipping and a Bella+Canvas 3001, you keep {keep_list(25, three_sorted(tee))}. That is after Etsy's fees and before ads and income tax."),
    ("How much profit does a $25 mug leave on Etsy in 2027?",
     f"With free US shipping on an 11 oz mug, you keep {keep_list(25, mug25[:6])}. That is after Etsy's fees and before ads and income tax."),
    ("Is Printify or Printful cheaper?",
     f"It depends on the product. Both make {duel['matchedProducts']} products in the same version, and Printful is cheaper on {wins['Printful']} of them, Printify on {wins['Printify']}. Half of the gaps are under {usd(duel['medianGapUsd'])}. {seven}"),
    ("What does an 18x24 poster cost to print and ship?",
     f"One 18x24 in matte poster without a frame, delivered in the US, cost {cost_list(three_sorted(poster))} on {DAY}."),
    ("What should I charge for a T-shirt to keep 30% of each sale?",
     f"With the {usd(tee_low['totalUsd'])} shirt from {tee_low['supplier']} and free US shipping, charge at least {usd(target(tee_low['totalUsd'], 0.095, 0.45))} on Etsy, {usd(target(tee_low['totalUsd'], 0.029, 0.30))} on Shopify or {usd(target(tee_low['totalUsd'], 0.06, 0))} on TikTok Shop. With {tee_top['supplier']}, the Etsy price is {usd(target(tee_top['totalUsd'], 0.095, 0.45))}."),
    ("What does Etsy take from a print-on-demand sale?",
     "For a US shop, Etsy takes $0.20 for the listing, 6.5% of the price including shipping, and 3% plus $0.25 for the payment. On a $25 sale that is $2.83. If the sale came through one of Etsy's Offsite Ads, it takes another 15%, or 12% for shops that sold $10,000 or more in the past year."),
]
answers_html = "\n".join(f"      <h3>{html.escape(q)}</h3>\n      <p>{html.escape(a)}</p>" for q, a in QA)

if len(surcharge) == 1 and (extra := surcharge.pop()):
    note = f"Shipping includes the {usd(extra)} holiday surcharge all three suppliers charge at the moment."
else:
    note = "Shipping includes any holiday surcharge a supplier charges at the moment."
intro_html = (
    f'      <p class="intro">Read on {DAY}. Each supplier price is one item on the free plan, printed and delivered in the US. '
    f"The last three columns show what you keep with the cheapest of the three after shop fees and before ads. Open a profit figure to check that shop’s fees and sale price. Tote sizes vary by supplier. {note}</p>"
)

ld = [
    {"@context": "https://schema.org", "@type": "WebApplication", "name": "Print-on-Demand Profit Calculator 2027", "url": PAGE,
     "description": "Compares what Printify, Printful, Gelato and other print-on-demand suppliers charge for the same product and what a seller keeps on Etsy, Shopify or TikTok Shop.",
     "applicationCategory": "BusinessApplication", "operatingSystem": "Any", "isAccessibleForFree": True,
     "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "dateModified": today.isoformat(),
     "publisher": {"@type": "Organization", "name": "BestPrintOnDemand", "url": SITE}},
    {"@context": "https://schema.org", "@type": "FAQPage", "url": PAGE,
     "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in QA]},
]
ld_html = '  <script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") + "</script>"

# --- the Google Sheets feed ------------------------------------------------------------------------
buf = io.StringIO()
w = csv.writer(buf, lineterminator="\n")
w.writerow("verified_date,product_slug,product_name,blank,supplier,us_base_usd,us_shipping_usd,us_landed_usd,example_retail_usd,etsy_net_usd,etsy_margin_pct,shopify_basic_net_usd,shopify_margin_pct,tiktok_shop_us_net_usd,tiktok_margin_pct,live_comparison_url".split(","))
for r in table:
    for s in THREE:
        o = r["three"][s]
        k = keeps(r["price"], o["totalUsd"])
        pct = lambda v: f"{100 * v / r['price']:.1f}"
        w.writerow([today.isoformat(), r["slug"], r["name"], r["blank"] or "", s, o["baseUsd"], o["shippingUsd"], o["totalUsd"], f"{r['price']:.1f}",
                    k["etsy"], pct(k["etsy"]), k["shopify"], pct(k["shopify"]), k["tiktok"], pct(k["tiktok"]), quote(r, o, medium="margin-feed", source="google_sheets")])

# --- one page per bestseller -----------------------------------------------------------------------
# slug: file, title and heading, what the item price covers, what a different blank is called
PAGES = {
    "unisex-tee": ("bella-canvas-3001-print-on-demand-cost", "Cheapest Bella+Canvas 3001 print on demand with US shipping", "Shirt and print", "T-shirt"),
    "heavyweight-tee": ("comfort-colors-1717-print-on-demand-cost", "Cheapest Comfort Colors 1717 print on demand with US shipping", "Shirt and print", "heavyweight T-shirt"),
    "pullover-hoodie": ("gildan-18500-hoodie-print-on-demand-cost", "Cheapest print-on-demand hoodie with US shipping: Gildan 18500", "Hoodie and print", "hoodie"),
    "crewneck-sweatshirt": ("gildan-18000-sweatshirt-print-on-demand-cost", "Cheapest print-on-demand sweatshirt with US shipping: Gildan 18000", "Sweatshirt and print", "sweatshirt"),
    "mug-11oz": ("11-oz-mug-print-on-demand-cost", "Cheapest print-on-demand mug with US shipping: 11 oz", "Mug and print", None),
    "poster-matte": ("18x24-poster-print-on-demand-cost", "Cheapest 18x24 poster print on demand with US shipping", "Poster", None),
}
style = (ROOT / "docs/index.html").read_text()
style = style[style.index("<style>"): style.index("</style>") + 8]
MONTH = f"{today:%B %Y}"


def product_page(r):
    file, title, item, other = PAGES[r["slug"]]
    offers, price = r["offers"], r["price"]
    low, high = offers[0], offers[-1]
    what = r["name"].split(" (")[1].rstrip(")") if r["blank"] else {"mug-11oz": "11 oz mug", "poster-matte": "18x24 in matte poster"}[r["slug"]]
    lead = (f"{low['supplier']}: {usd(low['totalUsd'])} for one printed {what} delivered in the US, read on {DAY}. "
            f"Next is {offers[1]['supplier']} at {usd(offers[1]['totalUsd'])}. The dearest of the {len(offers)} suppliers below is {high['supplier']} at {usd(high['totalUsd'])}.")
    firsts = {c: reaches(offers, c)[0] for c, _ in SHOPS}
    kept = [f"{usd(keeps(price, firsts[c]['totalUsd'])[c])} on {name} with {firsts[c]['supplier']}" for c, name in SHOPS]
    sale = f"Sold at {usd(price)} with free US shipping, the most you keep is {sentence(kept)}, after the shop's fees and before ads and tax."
    missing = [name for c, name in SHOPS if c not in REACH.get(low["supplier"], set())]
    if missing:
        sale += f" {low['supplier']} does not connect to {" or ".join(missing)}, so it has no figure there."
    extra = ""
    if r["blank"]:
        cheaper = [o for o in r["all"] if o.get("blank") != r["blank"] and o["totalUsd"] < low["totalUsd"]]
        if cheaper:
            extra = f"      <p>Another {other} can cost less, with a different fabric and fit: " + html.escape(sentence([f"{usd(o['totalUsd'])} at {o['supplier']} ({o['blank'] or 'make not named'})" for o in cheaper[:3]])) + ".</p>\n"
    body = "\n".join(
        f'          <tr><td><a href="{html.escape(quote(r, o, "etsy" if "etsy" in REACH.get(o["supplier"], set()) else None, "product-page"))}">{html.escape(o["supplier"])}</a></td>'
        f'<td class="n low">{usd(o["totalUsd"])}</td>'
        + "".join(f'<td class="n">{anchor(usd(keeps(price, o["totalUsd"])[c]), quote(r, o, c, "product-page")) if c in REACH.get(o["supplier"], set()) else "No link"}</td>' for c, _ in SHOPS)
        + f'<td class="n">{usd(o["baseUsd"])}</td><td class="n">{usd(o["shippingUsd"]) if o["shippingUsd"] else "Free"}</td></tr>' for o in offers)
    others = " · ".join(f'<a href="./{PAGES[x["slug"]][0]}.html">{html.escape(x["name"])}</a>' for x in table if x["slug"] in PAGES and x["slug"] != r["slug"])
    url = f"{PAGE}{file}.html"
    desc = f"{low['supplier']} is cheapest at {usd(low['totalUsd'])} delivered in the US, {offers[1]['supplier']} next at {usd(offers[1]['totalUsd'])}. {len(offers)} suppliers compared, with what you keep on Etsy, Shopify and TikTok Shop."
    data = json.dumps({"@context": "https://schema.org", "@type": "WebPage", "name": title, "url": url, "description": desc, "dateModified": today.isoformat(),
                       "publisher": {"@type": "Organization", "name": "BestPrintOnDemand", "url": SITE}}, ensure_ascii=False).replace("</", "<\\/")
    return file, f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{html.escape(title)} ({MONTH})</title>
  <meta name="description" content="{html.escape(desc)}" />
  <link rel="canonical" href="{url}" />
  {style}
  <script type="application/ld+json">{data}</script>
</head>
<body>
  <div class="wrap">
    <header>
      <h1>{html.escape(title)}</h1>
      <p class="lede">{html.escape(lead)}</p>
    </header>
    <main class="card answers">
      <p>{html.escape(sale)}</p>
{extra}      <div class="matrix" style="margin-top:16px;">
        <table>
          <tr><th>Supplier</th><th class="n">Delivered</th><th class="n">Kept on Etsy</th><th class="n">Kept on Shopify</th><th class="n">Kept on TikTok Shop</th><th class="n">{item}</th><th class="n">US shipping</th></tr>
{body}
        </table>
      </div>
      <p class="disclosure" style="margin-top:12px;">Some of the links are from our partners. We might earn a commission if you click one.</p>
      <p style="margin-top:16px;">Prices are for one item on each supplier's free plan, before tax, and are read again every day. "No link" means the supplier has no connection to that shop open to every seller. Suppliers that do not publish an exact shipping rate are left out.</p>
      <h3>Try your own price</h3>
      <p>Open any profit figure to check that sale, or <a href="./?item={r['slug']}{'-' + r['size'] if r['size'] else ''}&amp;sell={price}#panel-profit">try a different selling price</a>. <a href="{html.escape(quote(r, low, "etsy" if "etsy" in REACH.get(low["supplier"], set()) else None, "product-page"))}">BestPrintOnDemand</a> has sizes, colors, delivery times and prices for the UK, EU, Canada and Australia.</p>
      <h3>Other bestsellers</h3>
      <p>{others}</p>
    </main>
  </div>
</body>
</html>
"""


pages = dict(product_page(r) for r in table if r["slug"] in PAGES)


# --- four questions sellers ask in January ---------------------------------------------------------
def answer_link(label, r, o=None, shop="etsy"):
    return label, quote(r, o, shop, "answer-page")


def rows_of(head, rows):
    """A table: the first column is words, the rest are figures."""
    h = "".join(f'<th{"" if i == 0 else " class=" + chr(34) + "n" + chr(34)}>{html.escape(x)}</th>' for i, x in enumerate(head))
    b = "\n".join("          <tr>" + "".join(f'<td{"" if i == 0 else " class=" + chr(34) + ("n low" if i == 1 else "n") + chr(34)}>{anchor(*x) if isinstance(x, tuple) else html.escape(x)}</td>' for i, x in enumerate(r)) + "</tr>" for r in rows)
    return f'      <div class="matrix fit" style="margin-top:16px;">\n        <table>\n          <tr>{h}</tr>\n{b}\n        </table>\n      </div>'


def answer_page(file, title, lead, parts, more):
    """parts: ready HTML blocks or plain sentences, in reading order. more: (path on the site, words)."""
    url = f"{PAGE}{file}.html"
    blocks = "\n".join(p if p.lstrip().startswith("<") else f"      <p>{html.escape(p)}</p>" for p in parts)
    first = next(i for i, p in enumerate(parts) if "</table>" in p)
    blocks = "\n".join([*(p if p.lstrip().startswith("<") else f"      <p>{html.escape(p)}</p>" for p in parts[: first + 1]),
                        '      <p class="disclosure" style="margin-top:12px;">Some of the links are from our partners. We might earn a commission if you click one.</p>',
                        *(p if p.lstrip().startswith("<") else f'      <p style="margin-top:12px;">{html.escape(p)}</p>' for p in parts[first + 1:])])
    data = json.dumps({"@context": "https://schema.org", "@type": "WebPage", "name": title, "url": url, "description": lead, "dateModified": today.isoformat(),
                       "publisher": {"@type": "Organization", "name": "BestPrintOnDemand", "url": SITE}}, ensure_ascii=False).replace("</", "<\\/")
    links = " · ".join([f'<a href="{html.escape(link(path, "answer-page"))}">{html.escape(words)}</a>' for path, words in more] + ['<a href="./">Free profit calculator</a>'])
    return file, f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(lead)}" />
  <link rel="canonical" href="{url}" />
  {style}
  <script type="application/ld+json">{data}</script>
</head>
<body>
  <div class="wrap">
    <header>
      <h1>{html.escape(title)}</h1>
      <p class="lede">{html.escape(lead)}</p>
    </header>
    <main class="card answers">
{blocks}
      <h3>More on this</h3>
      <p>{links}</p>
    </main>
  </div>
</body>
</html>
"""


def day(iso):
    d = dt.date.fromisoformat(iso)
    return f"{d:%b} {d.day}"


ANSWERS = {}   # file: the words of its link

# 1. the last day to order for the next gift day
dates = get("holiday-deadlines")
gifts = [g for g in dates["nextGiftDays"] if len(g["orderBy"]) == 3]
if gifts:
    g = gifts[0]
    on = {o["supplier"]: day(o["date"]) for o in g["orderBy"]}
    gd = dt.date.fromisoformat(g["date"])
    last = sorted(g["orderBy"], key=lambda o: o["date"])
    name = f"{g['event']} {gd.year}"
    rows = [["T-shirt"] + [on[s] for s in THREE]]
    for p in dates["nextGiftDayByProduct"]:
        have = {o["supplier"]: day(o["date"]) for o in p["orderBy"]}
        rows.append([p["product"]] + [have.get(s, "-") for s in THREE])
    parts = [f"{g['event']} is on {gd:%A}, {gd:%B} {gd.day}. These are the last days to order in the US with standard shipping, by product.",
             rows_of(["Product", *THREE], rows),
             "The suppliers publish no dates of their own for this day. We count back from the last business day before it, using the longest production and shipping time each supplier states today, so order a few days earlier if you can. A dash means the supplier gives no time for that product made in the US.",
             f"Have your designs listed by {g['listProductsBy']}: new listings need time to show up in search."]
    if len(gifts) > 1:
        parts += ["      <h3>The gift days after that</h3>", rows_of(["Day", *THREE], [[f"{x['event']}, {day(x['date'])}"] + [day(next(o["date"] for o in x["orderBy"] if o["supplier"] == s)) for s in THREE] for x in gifts[1:]])]
    file, text = answer_page("print-on-demand-order-deadlines", f"Print-on-demand order deadlines for {name}: Printify, Printful and Gelato",
                             f"For a printed T-shirt delivered in the US before {name}: order by " + sentence([f"{day(o['date'])} at {o['supplier']}" for o in reversed(last)]) + f". Read on {DAY}.",
                             parts, [(urllib.parse.urlparse(g["guide"]).path, f"Every supplier for {g['event']}"), ("/holiday-deadlines", "All order deadlines")])
    pages[file] = text
    ANSWERS[file] = f"Order deadlines for {name}"

# 2. from how many orders a paid plan pays
PLANS = [("printify", "Printify Premium"), ("printful", "Printful Growth"), ("gelato", "Gelato+")]
ITEMS = [("unisex-tee", "T-shirts", "Bella+Canvas 3001"), ("pullover-hoodie", "Hoodies", "Gildan 18500"), ("mug-11oz", "Mugs", "11 oz")]
plan = {(s, c): {p["supplier"]: p for p in get("subscription-roi", sku=s, monthly_orders=30, billing_cycle=c)["plans"]} for s, _, _ in ITEMS for c in ("annual", "monthly")}
pp = "printify"
year, month = plan["unisex-tee", "annual"][pp], plan["unisex-tee", "monthly"][pp]
def be_cell(p):
    if p.get("breakEvenItemsPerMonth") is not None:
        return str(p["breakEvenItemsPerMonth"])
    if p.get("neededUsdPerItem") is not None:
        return f"needs {usd(p['neededUsdPerItem'])}/item"
    return "n/a"
file, text = answer_page("is-printify-premium-worth-it", f"Is Printify Premium worth it in {today.year if today.month < 12 else today.year + 1}? From how many orders a month",
    f"Yes, from about {year['breakEvenItemsPerMonth']} T-shirt orders a month on the yearly plan ({usd(year['feeUsdPerMonth'])} a month), or {month['breakEvenItemsPerMonth']} on the monthly plan ({usd(month['feeUsdPerMonth'])}). Below that, the free plan costs you less.",
    [f"Premium takes up to 20% off the product, not the shipping. On a Bella+Canvas 3001 that is {usd(year['savingUsdPerItem'])} an order. The table counts the full 20%; some products get less, so check the price of yours in Printify first.",
     rows_of(["Orders a month to break even", "Yearly plan", "Monthly plan", "Saved per order"], [[f"{n} ({b})", be_cell(plan[s, "annual"][pp]), be_cell(plan[s, "monthly"][pp]), usd(plan[s, "annual"][pp]["savingUsdPerItem"])] for s, n, b in ITEMS]),
     "      <h3>Printful Growth and Gelato+ on the same products</h3>",
     rows_of(["Orders a month to break even", *[n for _, n in PLANS]], [[f"{n}, yearly plan" if c == "annual" else f"{n}, monthly plan"] + [be_cell(plan[s, c][i]) for i, _ in PLANS] for s, n, _ in ITEMS for c in ("annual", "monthly")]),
     f"Printful Growth has one price, {usd(plan['unisex-tee', 'annual']['printful']['feeUsdPerMonth'])} a month, and is free for a year once you have ordered $12,000 in 12 months. Gelato+ costs {usd(plan['unisex-tee', 'annual']['gelato']['feeUsdPerMonth'])} a month paid yearly or {usd(plan['unisex-tee', 'monthly']['gelato']['feeUsdPerMonth'])} paid monthly. Prices of {DAY}."],
    [("/suppliers/printify", "Printify prices and shipping"), ("/blog/printful-vs-printify", "Printful or Printify")])
pages[file] = text
ANSWERS[file] = "Is Printify Premium worth it?"

# 3. what a sale leaves on TikTok Shop, with and without a creator
rows = []
for r in table:
    o = reaches(r["offers"], "tiktok")[0]
    k = keeps(r["price"], o["totalUsd"])["tiktok"]
    rows.append([answer_link(f"{r['name']} at {usd(r['price'])}", r, o, "tiktok"), usd(k), usd(k - fee(r["price"], 0.15, 0)), o["supplier"], usd(o["totalUsd"])])
t0 = reaches(by["unisex-tee"]["offers"], "tiktok")[0]
k0 = keeps(25, t0["totalUsd"])["tiktok"]
big = [o for o in three_sorted(tee)]
file, text = answer_page("tiktok-shop-print-on-demand-profit", f"How much profit does a print-on-demand T-shirt make on TikTok Shop? ({MONTH})",
    f"Sold at $25 with free US shipping, a Bella+Canvas 3001 leaves about {usd(k0)} a shirt, or {usd(k0 - fee(25, 0.15, 0))} when a creator sells it for a 15% commission.",
    [f"That is after TikTok Shop's 6% fee and the cheapest supplier that connects to TikTok Shop ({t0['supplier']}, {usd(t0['totalUsd'])} delivered), before ads, samples and tax. With the three biggest suppliers you keep " + sentence([f"{usd(keeps(25, o['totalUsd'])['tiktok'])} with {o['supplier']}" for o in big]) + ".",
     rows_of(["Product and price", "You keep", "With a 15% creator", "Supplier", "Delivered"], rows),
     "The creator's share is yours to set: 15% is an example. Each product shows the cheapest supplier we found with a TikTok Shop connection and a published US shipping rate."],
    [("/tiktok-shop-print-on-demand", "Suppliers that work with TikTok Shop"), ("/tiktok-shop-profit-calculator", "TikTok Shop profit calculator")])
pages[file] = text
ANSWERS[file] = "Profit on TikTok Shop"

# 4. what it takes to open a shop
start = get("shop-start")
c, own = start["startCosts"], start["etsyOrOwnStore"]
file, text = answer_page("cost-to-start-a-print-on-demand-store", f"How much does it cost to start a print-on-demand store? ({MONTH})",
    f"About {usd(c['totalUsd'])} for a small Etsy shop: samples, 20 listings and the first orders you pay for before Etsy pays you. Joining a supplier is free.",
    ["You buy no stock. This is where the money goes, at today's prices.",
     rows_of(["What you pay for", "Cost"], [["Three samples: T-shirt, hoodie and mug", usd(c["samplesUsd"])], ["20 Etsy listings at $0.20", usd(c["listingsUsd"])], ["Printing the first orders before Etsy's first payout", usd(c["firstOrdersUsd"])], ["Supplier account", "$0.00"], ["Together", usd(c["totalUsd"])]]),
     f"Etsy also charges new shops a one-time setup fee, not counted here: it depends on your country, and Etsy shows it before you finish opening the shop. An own store on Shopify costs {usd(own['shopifyPlanUsdAMonth'])} a month on the Basic plan and keeps more per sale, so it pays for itself from about {own['shopifyPaysFromSalesAMonth']} sales a month.",
     "      <h3>What a sale leaves on Etsy</h3>",
     rows_of(["Product", "You keep", "Sold at", "Printed and delivered", "Etsy's fees"], [[f"{x['product']} ({x['blank']})" if x["blank"] != "sublimation" else x["product"], usd(x["keepUsd"]), usd(x["sellAtUsd"]), usd(x["costDeliveredUsd"]), usd(x["etsyFeesUsd"])] for x in start["productsToStartWith"]["rows"]]),
     f"Printed by {start['productsToStartWith']['supplier']}. At that rate, " + sentence([f"${x['profitAMonthUsd']:,} a month takes about {x['ordersAMonth']} orders" for x in start["ordersForAProfitOf"][:3]]) + ". Those are examples, not a forecast."],
    [("/print-on-demand-business-plan", "Free business plan in Word, PDF and Excel"), ("/etsy-vs-shopify-print-on-demand", "Etsy or Shopify")])
pages[file] = text
ANSWERS[file] = "What it costs to start"


# 5. Etsy vs Shopify January 2027 store launch comparison (live delivered costs + monthly break-even)
etsy_shop_rows = []
# The site exposes both annual and monthly fees. Older shop-start responses
# only have the monthly fee. US Basic annual billing checked on 2026-12-30.
basic_month = round(100 * own["shopifyPlanUsdAMonth"])
basic_year = round(100 * own.get("shopifyAnnualPlanUsd", 12 * 29))
if not (0 < basic_month * 6 < basic_year <= basic_month * 12):
    raise ValueError("Check Basic plan billing periods before updating")
cover_rows = []
for r in table:
    best_name = r["best"]
    landed = r["three"][best_name]["totalUsd"]
    price = r["price"]
    etsy_std_fee = fee(price, 0.095, 0.45)
    etsy_oa_fee = etsy_std_fee + min(100, fee(price, 0.15, 0))
    shop_fee = fee(price, 0.029, 0.30)
    etsy_net = round(price - landed - etsy_std_fee, 2)
    etsy_oa_net = round(price - landed - etsy_oa_fee, 2)
    shop_net = round(price - landed - shop_fee, 2)
    edge = round((shop_net - etsy_net) * 100)
    cover_rows.append([
        answer_link(r["name"], r, shop="shopify"), usd(edge / 100),
        str((basic_month + edge - 1) // edge) if edge > 0 else "n/a",
        str((basic_year + edge - 1) // edge) if edge > 0 else "n/a",
    ])
    etsy_shop_rows.append([
        answer_link(f"{r['name']} ({best_name})", r),
        usd(landed),
        usd(price),
        usd(etsy_net),
        usd(etsy_oa_net),
        answer_link(usd(shop_net), r, shop="shopify"),
    ])

file, text = answer_page(
    "etsy-vs-shopify-print-on-demand-profit-2027",
    f"Etsy vs Shopify print-on-demand profit ({MONTH})",
    "See what each sale leaves after fees and how many orders cover Shopify Basic if sales slow down.",
    [
        f"Every row below uses today's cheapest US delivered price among Printify, Printful and Gelato (read {DAY}) with free US shipping baked into the retail price.",
        rows_of(
            ["Product (cheapest landed)", "Landed", "Sell at", "Etsy net", "Etsy + 15% Offsite Ads", "Shopify before plan"],
            etsy_shop_rows,
        ),
        "A sale here means one item with US shipping included. Subtract the delivered cost and sales fees from the price. Etsy takes 9.5% plus $0.45. An attributed Offsite Ads order adds 15%, or 12% for shops that reached $10,000 in Etsy sales over 12 months. The ad fee is capped at $100 per order. Shopify Payments starts at 2.9% plus $0.30.",
        "      <h3>How many orders cover Shopify Basic?</h3>",
        f"Monthly billing costs {usd(basic_month / 100)} per month. Annual billing costs {usd(basic_year / 100)} up front, equivalent to {usd(basic_year / 1200)} a month. If the rush is over, count orders you still expect during the next billing period. Past orders cannot cover a renewal.",
        rows_of(["Product", "Saved per sale", "Orders per month", "Orders per year"], cover_rows),
        "For the same orders on either store, divide each plan fee by the savings per sale against standard Etsy and round up to a whole order. For a mix of products, add the savings on each sale and compare the total with the bill. Subtract any extra cost of finding buyers on your own store first.",
    ],
    [
        ("/etsy-vs-shopify-print-on-demand", "Full Etsy vs Shopify POD guide"),
        ("/etsy-print-on-demand-calculator", "Etsy POD profit calculator"),
        ("/shopify-print-on-demand-calculator", "Shopify POD profit calculator"),
        ("/compare/printful-vs-printify-vs-gelato", "Compare Printify, Printful and Gelato live"),
    ],
)
pages[file] = text
ANSWERS[file] = "Etsy vs Shopify profit"

# 6. Free January 2027 POD Unit-Economics & Profit Sheet Download Hub
kit_rows = [
    [answer_link(r["name"], r), usd(r["three"]["Printify"]["totalUsd"]), usd(r["three"]["Printful"]["totalUsd"]), usd(r["three"]["Gelato"]["totalUsd"]), f"{r['best']} ({usd(r['three'][r['best']]['totalUsd'])})"]
    for r in table
]
file, text = answer_page(
    "january-2027-pod-launch-kit",
    f"Free January 2027 print-on-demand profit sheet and launch kit ({MONTH})",
    "Download the six-tab profit workbook and the three-page shipping reference. The workbook uses an 8×10 in poster. The PDF compares that size with the 18×24 in poster priced below.",
    [
        f"Open a product to check its printed price and US shipping separately. We read these totals on {DAY}.",
        rows_of(["Product", "Printify landed", "Printful landed", "Gelato landed", "Cheapest landed"], kit_rows),
        "      <ul><li><strong>6-tab Profit Workbook (.xlsx):</strong> interactive SKU and channel calculator, 11-SKU US landed matrix, shipping-margin traps, Etsy/Shopify/TikTok Shop fee schedule, and Printify Premium break-even analysis (<a href=\"./BestPrintOnDemand-2027-POD-Profit-Sheet.xlsx\">Download .xlsx</a>).</li><li><strong>3-page Visual Reference (.pdf):</strong> US delivered prices, profit by poster size and the order counts that cover Printify Premium with monthly or annual billing (<a href=\"./BestPrintOnDemand-2027-POD-Unit-Economics-Reference.pdf\">Download .pdf</a>).</li></ul>",
        "Need live quotes refreshed daily across 99+ products, UK/EU/CA/AU fulfillment, or multi-item Etsy combined shipping? Open the live calculators below.",
    ],
    [
        ("/start-print-on-demand-2027", "Start print on demand in 2027"),
        ("/tools/profit-calculator", "Live interactive profit calculator"),
        ("/etsy-combined-shipping-calculator", "Etsy multi-item shipping calculator"),
        ("/compare/printful-vs-printify-vs-gelato", "Printify vs Printful vs Gelato live"),
    ],
)
pages[file] = text
ANSWERS[file] = "Free 2027 profit sheet & kit"

# --- write -----------------------------------------------------------------------------------------
page = (ROOT / "docs/index.html").read_text()
page = between(page, "intro", intro_html)
page = between(page, "rows", "\n".join(rows_html))
page = between(page, "answers", answers_html)
page = between(page, "ld", ld_html)
page = between(page, "pages", "      <p>" + " · ".join(f'<a href="./{PAGES[r["slug"]][0]}.html">{html.escape(r["name"])}</a>' for r in table if r["slug"] in PAGES) + "</p>\n      <h3>For sellers starting in January</h3>\n      <p>" + " · ".join(f'<a href="./{f}.html">{html.escape(w)}</a>' for f, w in ANSWERS.items()) + "</p>")
choices = [comparison_choice(r) for r in table if r["slug"] in PAGES]
page = between(page, "sizes", '  <script type="application/json" id="size-quotes">' + json.dumps(choices).replace("</", "<\\/") + "</script>")
page = between(page, "reach", '  <script type="application/json" id="reach">' + json.dumps({k.lower().replace(" ", "-"): sorted(v) for k, v in REACH.items()}) + "</script>")
readme = (ROOT / "README.md").read_text()
readme = between(readme, "rows", "\n" + f"Read on {DAY}.\n\n| Product | You charge | Printify | Printful | Gelato | Cheapest | Kept on Etsy | Kept on Shopify | Kept on TikTok Shop |\n| --- | ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: |\n" + "\n".join(rows_md) + "\n\nEvery supplier for one product: " + ", ".join(f'[{r["name"]}]({PAGE}{PAGES[r["slug"]][0]}.html)' for r in table if r["slug"] in PAGES) + ".\n\nFor sellers starting out: " + ", ".join(f"[{w}]({PAGE}{f}.html)" for f, w in ANSWERS.items()) + ".\n")
# The long tables are the same ones as in benchmark.md, so they are taken from there and never go stale.
digest = (ROOT / "benchmark.md").read_text()
first, last = "## Key 2027 Findings", "## Shareable 2027"
if first in digest and first in readme and last in readme:
    tables = digest[digest.index(first): digest.index("## Every Supplier, by Product Type")].rstrip()
    tables += "\n\nEvery supplier for each product, how the prices are read and how to cite them: [benchmark.md](./benchmark.md)."
    readme = readme[: readme.index(first)] + tables + "\n\n" + readme[readme.index(last):]
if "\u2014" in page + readme:
    sys.exit("long dash in the output")
if any("\u2014" in p for p in pages.values()):
    sys.exit("long dash in a product page")
verify_links(table, PAGES, pages, page, readme, buf.getvalue())
(ROOT / "docs/index.html").write_text(page)
for file, text in pages.items():
    (ROOT / "docs" / f"{file}.html").write_text(text)
(ROOT / "README.md").write_text(readme)
(ROOT / "docs" / CSV_NAME).write_text(buf.getvalue())
(ROOT / "docs/sitemap.xml").write_text(
    f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{PAGE}{f}</loc><lastmod>{today.isoformat()}</lastmod></url>\n" for f in ["", *(p + ".html" for p in pages)]) + "</urlset>\n")
print(f"rebuilt for {DAY}: " + ", ".join(f"{r['short']} {r['best']} {usd(r['three'][r['best']]['totalUsd'])}" for r in table))

"""Rebuild everything on this repository's page and README that states a price.

Reads BestPrintOnDemand's public API (no key), checks every figure it needs is there, then writes:
  docs/index.html   the profit table, the written answers and their structured data
  README.md         the same profit table
  docs/2027-printify-printful-gelato-etsy-shopify-tiktok-margins.csv   the Google Sheets feed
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

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://bestprintondemand.co"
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


def link(path, campaign_medium="jan2027-calc", source="github_pages"):
    return f"{SITE}{path}?utm_source={source}&utm_medium={campaign_medium}&utm_campaign=jan2027-pod-launch"


today = dt.datetime.now(dt.timezone.utc).date()
DAY = f"{today:%B} {today.day}, {today.year}"

table = []
for slug, name, short, blank, price, size in PRODUCTS:
    params = {"sell_price": price, "channel": "etsy"}
    if size:
        params["print_size"] = size
    data = get(f"products/{slug}/costs", **params)
    offers = priced(data["offers"], blank)
    three = {s: next((o for o in offers if o["supplier"] == s), None) for s in THREE}
    if not all(three.values()):
        sys.exit(f"{slug}: no complete price for {[s for s, o in three.items() if not o]}")
    best = min(THREE, key=lambda s: three[s]["totalUsd"])
    table.append({"slug": slug, "name": name, "short": short, "blank": blank, "price": price, "three": three, "best": best, "offers": offers})

by = {r["slug"]: r for r in table}
duel = get("compare", supplier_a="printify", supplier_b="printful")
mug25 = priced(get("products/mug-11oz/costs", sell_price=25, channel="etsy")["offers"])
types = len(json.loads((ROOT / "docs/benchmark.json").read_text())["rows"])
surcharge = {o.get("shippingSurchargeUsd") for r in table for o in r["three"].values()}

# --- the table -------------------------------------------------------------------------------------
cell = '<td class="n">{}</td>'
rows_html = []
for r in table:
    k = keeps(r["price"], r["three"][r["best"]]["totalUsd"])
    rows_html.append(
        f'            <tr><td><a href="{html.escape(link("/products/" + r["slug"]))}" target="_blank" rel="noopener">{html.escape(r["name"])}</a></td>'
        + cell.format(usd(r["price"]))
        + "".join(f'<td class="n{" low" if s == r["best"] else ""}">{usd(r["three"][s]["totalUsd"])}</td>' for s in THREE)
        + f'<td class="low">{r["best"]}</td>'
        + "".join(cell.format(usd(k[c])) for c in ("etsy", "shopify", "tiktok"))
        + "</tr>"
    )

rows_md = []
for r in table:
    k = keeps(r["price"], r["three"][r["best"]]["totalUsd"])
    rows_md.append(
        f'| [{r["name"]}]({link("/products/" + r["slug"], "readme", "github")}) | {usd(r["price"])} | '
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
    f"The last three columns are what you keep with the cheapest of the three when you offer free US shipping, after the shop's fees and before ads. {note}</p>"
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
                    k["etsy"], pct(k["etsy"]), k["shopify"], pct(k["shopify"]), k["tiktok"], pct(k["tiktok"]), f"{SITE}/products/{r['slug']}"])

# --- write -----------------------------------------------------------------------------------------
page = (ROOT / "docs/index.html").read_text()
page = between(page, "intro", intro_html)
page = between(page, "rows", "\n".join(rows_html))
page = between(page, "answers", answers_html)
page = between(page, "ld", ld_html)
readme = (ROOT / "README.md").read_text()
readme = between(readme, "rows", "\n" + f"Read on {DAY}.\n\n| Product | You charge | Printify | Printful | Gelato | Cheapest | Kept on Etsy | Kept on Shopify | Kept on TikTok Shop |\n| --- | ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: |\n" + "\n".join(rows_md) + "\n")
# The long tables are the same ones as in benchmark.md, so they are taken from there and never go stale.
digest = (ROOT / "benchmark.md").read_text()
first, last = "## Key 2027 Findings", "## Shareable 2027"
if first in digest and first in readme and last in readme:
    tables = digest[digest.index(first): digest.index("## Every Supplier, by Product Type")].rstrip()
    tables += "\n\nEvery supplier for each product, how the prices are read and how to cite them: [benchmark.md](./benchmark.md)."
    readme = readme[: readme.index(first)] + tables + "\n\n" + readme[readme.index(last):]
if "\u2014" in page + readme:
    sys.exit("long dash in the output")
(ROOT / "docs/index.html").write_text(page)
(ROOT / "README.md").write_text(readme)
(ROOT / "docs" / CSV_NAME).write_text(buf.getvalue())
(ROOT / "docs/sitemap.xml").write_text(
    f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>{PAGE}</loc><lastmod>{today.isoformat()}</lastmod></url>\n</urlset>\n')
print(f"rebuilt for {DAY}: " + ", ".join(f"{r['short']} {r['best']} {usd(r['three'][r['best']]['totalUsd'])}" for r in table))

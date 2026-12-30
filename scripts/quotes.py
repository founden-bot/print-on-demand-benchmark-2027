"""Public product links. Read the variant from the price response, never from display copy."""
import html
import re
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

SITE = "https://bestprintondemand.co"
CHANNELS = {"etsy": "etsy", "shopify": "shopify-own", "tiktok": "tiktok-shop"}


def link(path, campaign_medium="jan2027-calc", source="github_pages", content=None):
    url = urlsplit(path)
    if (url.netloc and (url.scheme, url.netloc) != ("https", "bestprintondemand.co")) or not url.path.startswith("/"):
        raise ValueError("Expected a BestPrintOnDemand address")
    params = dict(parse_qsl(url.query))
    params.update(utm_source=source, utm_medium=campaign_medium, utm_campaign="jan2027-pod-launch")
    if content:
        params["utm_content"] = content
    return urlunsplit(("https", "bestprintondemand.co", url.path, urlencode(params), url.fragment))


def supplier_slug(o):
    match = re.fullmatch(r"/suppliers/([a-z0-9-]+)(?:/products/[a-z0-9-]+)?", urlsplit(o["supplierPage"]).path)
    if not match:
        raise ValueError("Missing supplier identity")
    return match.group(1)


def selection(path, slug, size, price):
    page = urlsplit(path)
    params = dict(parse_qsl(page.query))
    if (page.scheme, page.netloc, page.path) != ("https", "bestprintondemand.co", "/products/" + slug):
        raise ValueError(f"{slug} received a different product")
    if params.get("size_in") != size or "print_size" in params or "garment_size" in params:
        raise ValueError(f"{slug} received a different size")
    if float(params.get("sell", 0)) != price or params.get("channel") != "etsy" or params.get("ship", "seller") != "seller":
        raise ValueError(f"{slug} received a different sale")
    return page, params


def checked_offer(data, o, slug, size, price):
    page, params = selection(o.get("quotePage") or data["product"]["page"], slug, size, price)
    supplier = supplier_slug(o)
    if o.get("region", "US") != "US" or params.get("quote_supplier", supplier) != supplier:
        raise ValueError(f"{slug} received a different supplier or region")
    if size and (not o.get("quotePage") or not o.get("size") or o["size"] != data.get("pricedSize")
                 or o["size"].replace("×", "x") != size + " in"):
        raise ValueError(f"{slug} has no verified offer for {size}")
    if round(o["baseUsd"] * 100) + round(o["shippingUsd"] * 100) != round(o["totalUsd"] * 100):
        raise ValueError(f"{slug} has conflicting price components")
    # Standard offers from older API snapshots carry only product.page and supplierPage.
    params["quote_supplier"] = supplier
    return {**o, "quotePage": page._replace(query=urlencode(params), fragment="offers").geturl()}


def quote(r, offer=None, shop="etsy", medium="jan2027-calc", source="github_pages"):
    o = offer or r["three"][r["best"]]
    page = urlsplit(o["quotePage"])
    params = dict(parse_qsl(page.query))
    if shop:
        params["channel"] = CHANNELS[shop]
    else:
        params.pop("channel", None)
        params.pop("sell", None)
    return link(page._replace(query=urlencode(params)).geturl(), medium, source, "quote-" + r["slug"])


def anchor(text, href):
    return f'<a href="{html.escape(href)}" target="_blank" rel="noopener">{html.escape(text)}</a>'


def comparison_choice(r):
    """Offer the exact printed size in the calculator alongside the regular catalog item."""
    return dict(productKey=r["slug"], choiceKey=r["slug"] + ("-" + r["size"] if r["size"] else ""), type=r["name"],
                price=r["price"], basis="US delivery", category=r["category"], suppliers=[
                    dict(supplier=o["supplier"], supplierSlug=supplier_slug(o), baseUsd=o["baseUsd"],
                         shippingUsd=o["shippingUsd"], deliveredUsd=o["totalUsd"], size=o.get("size"), method=o.get("printMethod"),
                         quotePath=o["quotePage"].removeprefix(SITE)) for o in r["offers"]])


def verify_links(table, product_pages, pages, index, readme, sheet):
    """Check the rendered links, including escaping, before replacing the last good prices."""
    import csv
    import io

    def links(markup):
        return [html.unescape(url) for url in re.findall(r'<a\b[^>]*\bhref="([^"]+)"', markup)]

    def require_all(hrefs, expected, page):
        missing = set(expected) - set(hrefs)
        if missing:
            raise ValueError(f"{page} lost {len(missing)} supplier or sale links")

    entries = list(csv.DictReader(io.StringIO(sheet)))
    if len(entries) != sum(len(r["three"]) for r in table):
        raise ValueError("Incomplete spreadsheet price feed")
    for r in table:
        slug = r["slug"]
        require_all(links(index), [quote(r, o) for o in r["three"].values()] +
                    [quote(r, shop=c) for c in CHANNELS], "Calculator")
        if f']({quote(r, medium="readme", source="github")})' not in readme:
            raise ValueError(f"README lost {slug}")
        for supplier, offer in r["three"].items():
            entry, = [e for e in entries if e["product_slug"] == slug and e["supplier"] == supplier]
            if float(entry["us_landed_usd"]) != offer["totalUsd"] or entry["live_comparison_url"] != quote(
                    r, offer, medium="margin-feed", source="google_sheets"):
                raise ValueError(f"{slug} has a mismatched sheet entry for {supplier}")
        if slug not in product_pages:
            continue
        urls = links(pages[product_pages[slug][0]])
        expected = [quote(r, o, c, "product-page") for o in r["three"].values() for c in CHANNELS]
        item = slug + ("-" + r["size"] if r["size"] else "")
        require_all(urls, expected + [f'./?item={item}&sell={r["price"]}#panel-profit'], slug)
        for url in urls:
            page = urlsplit(url)
            if not page.path.startswith("/products/"):
                continue
            params = dict(parse_qsl(page.query))
            if (page.path != "/products/" + slug or page.fragment != "offers" or
                    params.get("size_in") != r["size"] or params.get("utm_content") != "quote-" + slug or
                    params.get("quote_supplier") not in {supplier_slug(o) for o in r["offers"]}):
                raise ValueError(f"{slug} has a link to a different quote")

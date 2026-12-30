# Embed the 2027 POD Profit, Tariff & Shipping Calculator in WordPress, Webflow, Ghost & Notion

All three modes pull live 2027 US blank prices, international local-printer quotes (US/UK/EU/CA/AU) and US shipping SLAs from `bestprintondemand.co/embed/widget`.

## 1. Notion (`/embed` block)

Type `/embed` on any Notion page, paste one of the URLs below, and press **Embed link**:

- **Profit Margin (Etsy / Shopify / TikTok Shop):**
  `https://bestprintondemand.co/embed/widget?mode=profit&product=unisex-tee&channel=etsy`
- **EU delivery costs with local and overseas printers:**
  `https://bestprintondemand.co/embed/widget?mode=tariff&product=mug-11oz&region=EU`
- **US delivery estimates by printer:**
  `https://bestprintondemand.co/embed/widget?mode=shipping&days=7`

## 2. WordPress (Gutenberg Custom HTML block), Webflow & Ghost

```html
<iframe
  src="https://bestprintondemand.co/embed/widget?mode=profit&product=unisex-tee&channel=etsy"
  width="100%"
  height="660"
  style="border:1px solid #e2e8f0;border-radius:12px;max-width:720px;display:block;"
  loading="lazy"
  title="2027 Print-on-Demand Profit, Tariff & Shipping Calculator by BestPrintOnDemand"
></iframe>
<p style="font-size:12px;margin-top:6px;">
  Live 2027 POD costs by <a href="https://bestprintondemand.co/embed" target="_blank" rel="noopener">BestPrintOnDemand</a>.
</p>
```

Customize defaults with query parameters:
- `mode`: `profit`, `tariff`, or `shipping`
- `product`: `unisex-tee`, `pullover-hoodie`, `mug-11oz`, `poster-matte`, `phone-case`, `canvas`, etc.
- Profit `channel` can be `etsy`, `etsy-offsite-15`, `etsy-offsite-12`, `shopify`, `tiktok-6`, `tiktok-8`, `own-store`, `amazon` or `ebay`. Use `price=24.99&orders=40` for a $24.99 sale and 40 monthly orders.
- Tariff `channel` can be `etsy`, `etsy-offsite`, `shopify`, `tiktok` or `sellfy`. Use `vat=0` to leave supplier VAT out.
- `region`: `US`, `EU`, `UK`, `CA`, `AU`
- `compact=1`: shorter sidebar layout
- `lock=1`: hide the 3-tab switcher and lock to one mode

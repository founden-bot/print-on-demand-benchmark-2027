# Embed the 2027 POD Profit, Tariff & Shipping Calculator in WordPress, Webflow, Ghost & Notion

All three modes pull live 2027 US blank prices, international local-printer quotes (US/UK/EU/CA/AU) and US shipping SLAs from `bestprintondemand.co/embed/widget`.

## 1. Notion (`/embed` block)

Type `/embed` on any Notion page, paste one of the URLs below, and press **Embed link**:

- **Profit Margin (Etsy / Shopify / TikTok Shop):**
  `https://bestprintondemand.co/embed/widget?mode=profit&product=unisex-tee&channel=etsy`
- **2027 Tariff Impact (EU 5 EUR duty vs local EU printers):**
  `https://bestprintondemand.co/embed/widget?mode=tariff&product=mug-11oz&region=EU`
- **US Shipping-Time Comparator (Printify Express 2-3d, Printful, Gelato, Tapstitch):**
  `https://bestprintondemand.co/embed/widget?mode=shipping&days=7`

Need a full Notion database workspace? Duplicate our free template:
https://roan-sovereign-c15.notion.site/Print-on-Demand-Profit-Tracker-43fb822f4d8e81cc9c29c645395b9537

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
- `channel`: `etsy`, `etsy-offsite-15`, `etsy-offsite-12`, `shopify`, `tiktok-6`, `own-store`
- `region`: `US`, `EU`, `UK`, `CA`, `AU`
- `compact=1`: shorter sidebar layout
- `lock=1`: hide the 3-tab switcher and lock to one mode

# Print-on-demand profit calculator 2027: Printify, Printful and Gelato compared

A free calculator that shows what Printify, Printful, Gelato and other suppliers charge for the same product, printed and delivered in the US, and what you keep after Etsy, Shopify or TikTok Shop fees. No account needed.

**[Open the calculator](https://founden-bot.github.io/print-on-demand-benchmark-2027/)** or [download the spreadsheet](https://founden-bot.github.io/print-on-demand-benchmark-2027/2027-pod-profit-calculator-etsy-shopify-tiktok.xlsx) for Excel and Google Sheets. The prices are read again every day by [BestPrintOnDemand](https://bestprintondemand.co/?utm_source=github&utm_medium=readme&utm_campaign=jan2027-pod-launch), free to reuse with attribution (CC BY 4.0).


## January 2027 Update: Live US, UK & EU Fulfillment Margins & Shipping Speeds

Updated **January 2, 2027** with live US (USD), UK (GBP, local Inkthreadable Blackburn, Printify UK, Gelato UK, Printful UK, Podbase), and EU (EUR, local EU fulfillment avoiding the EUR 5 non-EU import fee) margins, Etsy vs Shopify net profit, and business-day fulfillment speeds:

- **Interactive US/UK/EU Calculator:** [Q1 2027 Profit Margin & Fulfillment-Speed Calculator](https://bestprintondemand.co/q1-print-on-demand-calculator?utm_source=github&utm_medium=readme&utm_campaign=q1-2027-offgoogle-dist)
- **Standalone GitHub Pages Lookup:** [US, UK & EU 2027 Margin & Speed Table](https://founden-bot.github.io/print-on-demand-benchmark-2027/us-uk-eu-pod-margins-shipping-2027.html)
- **Direct Open Data Files (CC BY 4.0):** [us-uk-eu-pod-margins-shipping-2027.csv](./data/us-uk-eu-pod-margins-shipping-2027.csv) · [us-uk-eu-pod-margins-shipping-2027.json](./data/us-uk-eu-pod-margins-shipping-2027.json) · [benchmark.md](./benchmark.md)
- **Bulk & Team Orders:** [Screen Printing vs Print-on-Demand Break-Even (12+ shirts from $8.50)](https://bestprintondemand.co/screen-printing-vs-print-on-demand?utm_source=github&utm_medium=readme&utm_campaign=q1-2027-offgoogle-dist) · [Club & Team Merch Run Planner](https://bestprintondemand.co/club-merch-run?utm_source=github&utm_medium=readme&utm_campaign=q1-2027-offgoogle-dist)
- **Keyless REST API & MCP:** `GET https://bestprintondemand.co/api/v1/q1-margin-fulfillment?region=UK&product=unisex-tee&monthly_orders=50` · Remote MCP: `https://bestprintondemand.co/mcp`

## What seven bestsellers cost at Printify, Printful and Gelato, and what you keep

Each supplier price is one item on the free plan, printed and delivered in the US. The last three columns are what you keep with the cheapest of the three when you offer free US shipping, after the shop's fees and before ads: **Etsy** ($0.20 + 6.5% + 3% + $0.25), **Shopify Basic** (2.9% + $0.30) and **TikTok Shop US** (6%). The table is rebuilt every day from the live prices.

<!-- live:rows -->

Read on January 2, 2027.

| Product | You charge | Printify | Printful | Gelato | Cheapest | Kept on Etsy | Kept on Shopify | Kept on TikTok Shop |
| --- | ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: |
| [Unisex Jersey Tee (Bella+Canvas 3001)](https://bestprintondemand.co/products/unisex-tee?sell=25&channel=etsy&quote_supplier=gelato&utm_source=github&utm_medium=readme&utm_campaign=jan2027-pod-launch&utm_content=quote-unisex-tee#offers) | $25.00 | $16.64 | $17.27 | $16.08 | **Gelato** | **$6.09** | **$7.89** | **$7.42** |
| [Heavyweight Tee (Comfort Colors 1717)](https://bestprintondemand.co/products/heavyweight-tee?sell=30&channel=etsy&quote_supplier=printify&utm_source=github&utm_medium=readme&utm_campaign=jan2027-pod-launch&utm_content=quote-heavyweight-tee#offers) | $30.00 | $18.00 | $20.95 | $20.78 | **Printify** | **$8.70** | **$10.83** | **$10.20** |
| [Pullover Hoodie (Gildan 18500)](https://bestprintondemand.co/products/pullover-hoodie?sell=45&channel=etsy&quote_supplier=printify&utm_source=github&utm_medium=readme&utm_campaign=jan2027-pod-launch&utm_content=quote-pullover-hoodie#offers) | $45.00 | $29.05 | $31.82 | $29.38 | **Printify** | **$11.22** | **$14.34** | **$13.25** |
| [Crewneck Sweatshirt (Gildan 18000)](https://bestprintondemand.co/products/crewneck-sweatshirt?sell=38&channel=etsy&quote_supplier=gelato&utm_source=github&utm_medium=readme&utm_campaign=jan2027-pod-launch&utm_content=quote-crewneck-sweatshirt#offers) | $38.00 | $27.06 | $28.36 | $24.26 | **Gelato** | **$9.68** | **$12.34** | **$11.46** |
| [Ceramic Mug (11 oz)](https://bestprintondemand.co/products/mug-11oz?sell=18&channel=etsy&quote_supplier=printify&utm_source=github&utm_medium=readme&utm_campaign=jan2027-pod-launch&utm_content=quote-mug-11oz#offers) | $18.00 | $12.71 | $13.16 | $13.15 | **Printify** | **$3.13** | **$4.47** | **$4.21** |
| [Matte Poster (18x24 in)](https://bestprintondemand.co/products/poster-matte?sell=24&channel=etsy&size_in=18x24&quote_supplier=printify&utm_source=github&utm_medium=readme&utm_campaign=jan2027-pod-launch&utm_content=quote-poster-matte#offers) | $24.00 | $12.61 | $18.54 | $17.00 | **Printify** | **$8.66** | **$10.39** | **$9.95** |
| [Cotton Tote Bag](https://bestprintondemand.co/products/tote-bag?sell=20&channel=etsy&quote_supplier=printify&utm_source=github&utm_medium=readme&utm_campaign=jan2027-pod-launch&utm_content=quote-tote-bag#offers) | $20.00 | $15.02 | $15.27 | $15.42 | **Printify** | **$2.63** | **$4.10** | **$3.78** |

Every supplier for one product: [Unisex Jersey Tee (Bella+Canvas 3001)](https://founden-bot.github.io/print-on-demand-benchmark-2027/bella-canvas-3001-print-on-demand-cost.html), [Heavyweight Tee (Comfort Colors 1717)](https://founden-bot.github.io/print-on-demand-benchmark-2027/comfort-colors-1717-print-on-demand-cost.html), [Pullover Hoodie (Gildan 18500)](https://founden-bot.github.io/print-on-demand-benchmark-2027/gildan-18500-hoodie-print-on-demand-cost.html), [Crewneck Sweatshirt (Gildan 18000)](https://founden-bot.github.io/print-on-demand-benchmark-2027/gildan-18000-sweatshirt-print-on-demand-cost.html), [Ceramic Mug (11 oz)](https://founden-bot.github.io/print-on-demand-benchmark-2027/11-oz-mug-print-on-demand-cost.html), [Matte Poster (18x24 in)](https://founden-bot.github.io/print-on-demand-benchmark-2027/18x24-poster-print-on-demand-cost.html).

For sellers starting out: [Order deadlines for Valentine's Day 2027](https://founden-bot.github.io/print-on-demand-benchmark-2027/print-on-demand-order-deadlines.html), [Is Printify Premium worth it?](https://founden-bot.github.io/print-on-demand-benchmark-2027/is-printify-premium-worth-it.html), [Profit on TikTok Shop](https://founden-bot.github.io/print-on-demand-benchmark-2027/tiktok-shop-print-on-demand-profit.html), [What it costs to start](https://founden-bot.github.io/print-on-demand-benchmark-2027/cost-to-start-a-print-on-demand-store.html), [Etsy vs Shopify profit](https://founden-bot.github.io/print-on-demand-benchmark-2027/etsy-vs-shopify-print-on-demand-profit-2027.html), [Free 2027 profit sheet & kit](https://founden-bot.github.io/print-on-demand-benchmark-2027/january-2027-pod-launch-kit.html).

<!-- /live:rows -->

- **Live 3-Way Comparison:** [Printify vs. Printful vs. Gelato](https://bestprintondemand.co/compare/printful-vs-printify-vs-gelato?utm_source=github&utm_medium=readme&utm_campaign=jan2027-pod-launch) | [Printful vs. Printify Deep Dive](https://bestprintondemand.co/blog/printful-vs-printify?utm_source=github&utm_medium=readme&utm_campaign=jan2027-pod-launch)
- **Live Interactive Calculators:** [Full POD Profit Calculator](https://bestprintondemand.co/tools/profit-calculator?utm_source=github&utm_medium=readme&utm_campaign=jan2027-pod-launch) | [Etsy vs. Shopify POD Fees](https://bestprintondemand.co/etsy-vs-shopify-print-on-demand?utm_source=github&utm_medium=readme&utm_campaign=jan2027-pod-launch) | [TikTok Shop POD Margins](https://bestprintondemand.co/tiktok-shop-print-on-demand?utm_source=github&utm_medium=readme&utm_campaign=jan2027-pod-launch) | [Etsy Combined Shipping](https://bestprintondemand.co/etsy-combined-shipping-calculator?utm_source=github&utm_medium=readme&utm_campaign=jan2027-pod-launch)
- **Formula-Driven Excel / Google Sheets Workbook:** [`calculators/2027-pod-profit-calculator-etsy-shopify-tiktok.xlsx`](./calculators/2027-pod-profit-calculator-etsy-shopify-tiktok.xlsx)
- **Live Google Sheets One-Line Import:**
  ```text
  =IMPORTDATA("https://founden-bot.github.io/print-on-demand-benchmark-2027/2027-printify-printful-gelato-etsy-shopify-tiktok-margins.csv")
  ```

## The data behind it

99 product types, with US prices, days to the door, and delivered prices in the UK, EU, Canada and Australia:

- This repository, refreshed daily: [benchmark.csv](./benchmark.csv), [benchmark.json](./benchmark.json), [benchmark.md](./benchmark.md)
- On the site: [all tables](https://bestprintondemand.co/print-on-demand-benchmark-2027), [JSON](https://bestprintondemand.co/pod-benchmark-2027.json), [CSV](https://bestprintondemand.co/pod-benchmark-2027.csv), and [every offer](https://bestprintondemand.co/data.json)
- For developers: a REST API without a key (https://bestprintondemand.co/api/v1/benchmark-2027) and an MCP server for Claude, ChatGPT and Cursor (https://bestprintondemand.co/mcp)

## Free Interactive Calculators, Embeds & Spreadsheets

Use this open 2027 dataset directly inside your seller workflow or website:

- **Live Standalone Calculator (GitHub Pages):** https://founden-bot.github.io/print-on-demand-benchmark-2027/ (Profit Margin, 2027 US/EU/UK Tariff Impact & US Shipping-Time Comparator powered by live hourly prices)
- **Free Excel & Google Sheets Calculator (.xlsx):** [`calculators/pod-profit-tariff-shipping-2027.xlsx`](./calculators/pod-profit-tariff-shipping-2027.xlsx) (4 live-formula tabs: Profit Calculator, Tariff Impact, Shipping Times, 99-product Benchmark) + [Google Sheets `IMPORTDATA` formulas](./calculators/google-sheets-formulas.md)
- **Embeddable 3-Mode Widget (Shopify, WordPress, Webflow, Notion):** https://bestprintondemand.co/embed · [Shopify OS 2.0 Liquid Section](./calculators/shopify-pod-calculator.liquid) · [WordPress & Notion `/embed` Guide](./calculators/wordpress-and-notion-embed.md)
- **Free Notion Profit Tracker Template:** https://roan-sovereign-c15.notion.site/Print-on-Demand-Profit-Tracker-43fb822f4d8e81cc9c29c645395b9537

## Key 2027 Findings (Quotable Summary)

- US Unisex T-shirt (Bella+Canvas 3001, DTG): cheapest like-for-like delivered total is $16.04 at Fourthwall (median $17.27, spread $6.51 across 7 suppliers; Etsy list price for 30% net margin is $27.26).
- US Pullover Hoodie (Gildan 18500, DTG): cheapest like-for-like delivered total is $29.05 at Printify (median $30.49, spread $6.74).
- US 11oz Ceramic Mug (sublimation): cheapest delivered total is $9.14 at Teelaunch (median $12.64).
- Exact blank benchmark (61 models compared across 2+ suppliers): Comfort Colors 1717 starts at $18.00 US delivered via Printify (median $19.78, spread $2.95).
- US shipping speed: fastest published order-to-door option is Printify Express Delivery at 2-3 business days (production included, Bella+Canvas 3001 & Gildan 5000 front prints); standard US DTG order-to-door runs 5-11 business days at Printful.
- 2027 tariffs and local fulfillment: the $800 US de minimis exemption ended Aug 29, 2025 (statutory end Jul 1, 2027), leaving cross-border US orders facing 10% to 12.5% added duty (proposed 15% EU and up to 20% China, hearings Jan 25, 2027); EU imports add €5 per item kind (€3 duty + €2 handling). Printing inside the EU is cheaper on 40 of 40 comparable non-apparel products.

## Supplier Shipping-Speed & Production SLA Leaderboard (US)

| Supplier | Facility / Origin | Production | Standard US transit | Standard US total | Fastest US option | Unit |
|---|---|---|---|---|---|---|
| Printify | US print providers (Printify Choice) | included in quote | 2-5 | n/a | 2-3 | business days |
| Printful | US in-house facilities (NC, TX, CA) | 2-7 | 3-4 | 5-11 | 3-10 | business days |
| Gelato | US local partner network | included in quote | included in quote | 9-10 | 5 | calendar days |
| Tapstitch | Los Angeles, CA (US-made streetwear line) | 1-2 | 3-5 | 4-7 | 4-7 | days |
| PrintKK (US-made) | Pomona, CA (Made in USA range) | 1-3 | 3-15 | 4-18 | 4-18 | business days |

## 2027 US, UK & EU Print-on-Demand Fulfillment Margins & Shipping Times (Live Q1 2027)
Interactive calculator (US USD, UK GBP, EU EUR, monthly volume & Fastest fulfillment sort): https://bestprintondemand.co/q1-print-on-demand-calculator | Keyless REST API: https://bestprintondemand.co/api/v1/q1-margin-fulfillment?region=UK&product=unisex-tee&monthly_orders=50 | MCP tool: compare_q1_pod_margins_and_fulfillment
Basis: Live hourly US supplier catalog & Yoycol US quotes; UK & EU quotes read 2026-12-22 (ECB FX GBP 0.7821, EUR 0.934); fulfillment times read 2027-01-02 (EU delivery read 2026-12-26). Etsy fees: $0.20 listing + 6.5% transaction + 3%+$0.25 payments. Shopify Basic fees: 2.9%+$0.30 payment processing (before $39/mo subscription).

- US Q1 2027 fulfillment margins (USD): Unisex Staple Tee at $28 leaves $10.41 on Etsy and $12.41 on Shopify via Tapstitch ($14.48 delivered, 4 to 7 business days; fastest stated is Gelato in 5 to 6 business days at $16.08); Pullover Hoodie at $54 leaves $28.52 on Etsy and $32.23 on Shopify via PrintKK ($19.90 delivered, 4 to 8 business days). Calculator: https://bestprintondemand.co/q1-print-on-demand-calculator?region=us
- UK Q1 2027 local fulfillment margins (GBP, £0 customs duty): Inkthreadable (Blackburn UK, 5 to 10 business days) leads 11 of 16 tracked UK blanks, including Unisex Staple Tee at £10.12 delivered (£9.44 Etsy net / £11.00 Shopify net at £22) and Pullover Hoodie at £19.07 delivered (£18.59 Etsy net / £21.48 Shopify net at £42). Calculator: https://bestprintondemand.co/q1-print-on-demand-calculator?region=uk
- EU Q1 2027 local fulfillment margins (EUR, avoiding the €5 non-EU parcel charge): Unisex Staple Tee at €26 leaves €7.29 on Etsy and €9.14 on Shopify via Printful (€15.82 delivered, 5 to 13 business days); Tough Phone Case at €27 leaves €10.13 Etsy / €12.06 Shopify via Podbase (€13.88, 3 to 7 business days); Framed Poster at €67 leaves €27.05 Etsy / €31.61 Shopify via Gelato (€33.17, 5 to 8 business days). Calculator: https://bestprintondemand.co/q1-print-on-demand-calculator?region=eu

### United States (USD) Q1 2027 Margins & Fulfillment Speeds (18 Blanks)

| Product | Retail | Top margin supplier | Delivered | Etsy net / unit | Shopify net / unit | 50 orders/mo (Shopify) | Stated fulfillment speed | Fastest stated option |
| :--- | ---: | :--- | ---: | ---: | ---: | ---: | :--- | :--- |
| Unisex Staple Tee | $28.00 | Tapstitch (local) | $14.48 | $10.41 (37%) | $12.41 (44%) | $620.50 | 4 to 7 business days | Gelato (5 to 6 business days, $16.08) |
| Gildan 5000 Tee | $25.00 | PrintKK (local) | $9.90 | $12.27 (49%) | $14.07 (56%) | $703.50 | 4 to 18 business days | Gelato (5 to 6 business days, $14.98) |
| Crewneck Sweatshirt | $45.00 | Yoycol (local) | $19.09 | $21.18 (47%) | $24.30 (54%) | $1215.00 | 4 to 7 business days | Gelato (5 to 6 business days, $24.26) |
| Pullover Hoodie | $54.00 | PrintKK (local) | $19.90 | $28.52 (53%) | $32.23 (60%) | $1611.50 | 4 to 8 business days | Gelato (5 to 6 business days, $29.38) |
| Heavyweight Tee | $34.00 | Yoycol (local) | $16.94 | $13.38 (39%) | $15.77 (46%) | $788.50 | 4 to 7 business days | Gelato (5 to 6 business days, $20.78) |
| Heavyweight Hoodie | $68.00 | Tapstitch (local) | $36.78 | $24.31 (36%) | $28.95 (43%) | $1447.50 | 4 to 7 business days | Tapstitch (4 to 7 business days, $36.78) |
| 11oz Ceramic Mug | $20.00 | PrintKK (local) | $9.89 | $7.76 (39%) | $9.23 (46%) | $461.50 | 4 to 21 business days | Gelato (5 to 6 business days, $13.15) |
| 20oz Insulated Tumbler | $34.00 | PrintKK (local) | $15.55 | $14.77 (43%) | $17.16 (50%) | $858.00 | 6 to 22 business days | Gelato (5 to 6 business days, $28.88) |
| Fleece / Sherpa Blanket | $62.00 | PrintKK (local) | $25.18 | $30.48 (49%) | $34.72 (56%) | $1736.00 | 9 to 26 business days | Printful (5 to 9 business days, $38.05) |
| Cotton Tote Bag | $24.00 | PrintKK (local) | $10.12 | $11.15 (46%) | $12.88 (54%) | $644.00 | 5 to 19 business days | Gelato (5 to 6 business days, $15.42) |
| Embroidered Dad Hat | $32.00 | Gelato (local) | $18.69 | $9.82 (31%) | $12.08 (38%) | $604.00 | 5 to 6 business days | Gelato (5 to 6 business days, $18.69) |
| Embroidered Beanie | $30.00 | Gelato (local) | $16.95 | $9.75 (33%) | $11.88 (40%) | $594.00 | 5 to 6 business days | Gelato (5 to 6 business days, $16.95) |
| Matte Wall Poster | $28.00 | Gelato (local) | $11.75 | $13.14 (47%) | $15.14 (54%) | $757.00 | 5 to 6 business days | Gelato (5 to 6 business days, $11.75) |
| Framed Poster | $72.00 | Printful (local) | $43.49 | $21.22 (29%) | $26.12 (36%) | $1306.00 | 5 to 9 business days | Gelato (5 to 6 business days, $46.34) |
| Canvas Print | $59.00 | Printful (local) | $20.91 | $32.03 (54%) | $36.08 (61%) | $1804.00 | 5 to 9 business days | Printful (5 to 9 business days, $20.91) |
| Throw Pillow | $38.00 | Printful (local) | $24.86 | $9.08 (24%) | $11.74 (31%) | $587.00 | 5 to 9 business days | Printful (5 to 9 business days, $24.86) |
| Tough Phone Case | $29.00 | Gelato (local) | $15.19 | $10.60 (37%) | $12.67 (44%) | $633.50 | 5 to 6 business days | Gelato (5 to 6 business days, $15.19) |
| All-Over Print Tee | $42.00 | Printful (local) | $27.93 | $9.63 (23%) | $12.55 (30%) | $627.50 | 5 to 9 business days | Printful (5 to 9 business days, $27.93) |

### United Kingdom (GBP, £0 Customs Duty) Q1 2027 Margins & Fulfillment Speeds (16 Blanks)

| Product | Retail | Top margin supplier | Delivered | Etsy net / unit | Shopify net / unit | 50 orders/mo (Shopify) | Stated fulfillment speed | Fastest stated option |
| :--- | ---: | :--- | ---: | ---: | ---: | ---: | :--- | :--- |
| Unisex Staple Tee | £22.00 | Inkthreadable (local) | £10.12 | £9.44 (43%) | £11.00 (50%) | £550.00 | 5 to 10 business days | Inkthreadable (5 to 10 business days, £10.12) |
| Gildan 5000 Tee | £20.00 | Inkthreadable (local) | £9.14 | £8.61 (43%) | £10.05 (50%) | £502.50 | 5 to 10 business days | Inkthreadable (5 to 10 business days, £9.14) |
| Crewneck Sweatshirt | £35.00 | Inkthreadable (local) | £16.79 | £14.53 (42%) | £16.96 (48%) | £848.00 | 5 to 10 business days | Inkthreadable (5 to 10 business days, £16.79) |
| Pullover Hoodie | £42.00 | Inkthreadable (local) | £19.07 | £18.59 (44%) | £21.48 (51%) | £1074.00 | 5 to 10 business days | Inkthreadable (5 to 10 business days, £19.07) |
| Heavyweight Tee | £27.00 | Inkthreadable (local) | £15.05 | £9.03 (33%) | £10.93 (40%) | £546.50 | 5 to 10 business days | Inkthreadable (5 to 10 business days, £15.05) |
| 11oz Ceramic Mug | £16.00 | Inkthreadable (local) | £6.89 | £7.24 (45%) | £8.41 (53%) | £420.50 | 5 to 10 business days | Gelato (5 business days, £8.36) |
| 20oz Insulated Tumbler | £27.00 | Printify (cross-border) | £22.74 | £1.34 (5%) | £3.24 (12%) | £162.00 | 3.3d prod (transit varies) | Printful (5 to 14 business days, £23.30) |
| Fleece / Sherpa Blanket | £48.00 | Printify (cross-border) | £23.86 | £19.23 (40%) | £22.51 (47%) | £1125.50 | 2.7d prod (transit varies) | Printful (5 to 14 business days, £25.64) |
| Cotton Tote Bag | £19.00 | Inkthreadable (local) | £7.82 | £9.02 (47%) | £10.40 (55%) | £520.00 | 5 to 10 business days | Inkthreadable (5 to 10 business days, £7.82) |
| Embroidered Dad Hat | £25.00 | Inkthreadable (local) | £14.09 | £8.18 (33%) | £9.95 (40%) | £497.50 | 5 to 10 business days | Inkthreadable (5 to 10 business days, £14.09) |
| Embroidered Beanie | £23.00 | Inkthreadable (local) | £9.40 | £11.07 (48%) | £12.70 (55%) | £635.00 | 5 to 10 business days | Inkthreadable (5 to 10 business days, £9.40) |
| Matte Wall Poster | £22.00 | Inkthreadable (local) | £7.10 | £12.46 (57%) | £14.02 (64%) | £701.00 | 5 to 10 business days | Inkthreadable (5 to 10 business days, £7.10) |
| Framed Poster | £56.00 | Gelato (local) | £25.99 | £24.34 (43%) | £28.15 (50%) | £1407.50 | 5 business days | Gelato (5 business days, £25.99) |
| Canvas Print | £46.00 | Printify (cross-border) | £15.02 | £26.26 (57%) | £29.41 (64%) | £1470.50 | 3.2d prod (transit varies) | Printful (5 to 14 business days, £16.65) |
| Throw Pillow | £30.00 | Inkthreadable (local) | £14.72 | £12.08 (40%) | £14.18 (47%) | £709.00 | 5 to 10 business days | Inkthreadable (5 to 10 business days, £14.72) |
| Tough Phone Case | £23.00 | Printify (local) | £14.12 | £6.35 (28%) | £7.98 (35%) | £399.00 | 1.7d prod (transit varies) | Podbase (4 to 8 business days, £14.13) |

### European Union (EUR, Local EU Fulfillment) Q1 2027 Margins & Fulfillment Speeds (16 Blanks)

| Product | Retail | Top margin supplier | Delivered | Etsy net / unit | Shopify net / unit | 50 orders/mo (Shopify) | Stated fulfillment speed | Fastest stated option |
| :--- | ---: | :--- | ---: | ---: | ---: | ---: | :--- | :--- |
| Unisex Staple Tee | €26.00 | Printful (local) | €15.82 | €7.29 (28%) | €9.14 (35%) | €457.00 | 5 to 13 business days | Printful (5 to 13 business days, €15.82) |
| Gildan 5000 Tee | €23.00 | Printful (local) | €11.43 | €8.96 (39%) | €10.63 (46%) | €531.50 | not stated | Gelato (11 to 13 business days, €13.09) |
| Crewneck Sweatshirt | €42.00 | Printful (local) | €22.45 | €15.14 (36%) | €18.06 (43%) | €903.00 | not stated | Gelato (11 to 13 business days, €24.99) |
| Pullover Hoodie | €50.00 | Printify (local) | €25.36 | €19.47 (39%) | €22.91 (46%) | €1145.50 | 1.3d prod (transit varies) | Printful (5 to 13 business days, €27.31) |
| Heavyweight Tee | €32.00 | Printful (local) | €20.77 | €7.77 (24%) | €10.03 (31%) | €501.50 | not stated | see calculator |
| 11oz Ceramic Mug | €19.00 | Gelato (local) | €10.08 | €6.70 (35%) | €8.09 (43%) | €404.50 | 5 business days | Gelato (5 business days, €10.08) |
| 20oz Insulated Tumbler | €32.00 | Printify (local) | €27.63 | €0.91 (3%) | €3.17 (10%) | €158.50 | 3.3d prod (transit varies) | Gelato (5 to 8 business days, €30.19) |
| Fleece / Sherpa Blanket | €58.00 | Printful (local) | €30.63 | €21.44 (37%) | €25.41 (44%) | €1270.50 | not stated | see calculator |
| Cotton Tote Bag | €22.00 | Printful (local) | €14.23 | €5.26 (24%) | €6.85 (31%) | €342.50 | 5 to 13 business days | Gelato (5 business days, €17.65) |
| Embroidered Dad Hat | €30.00 | Printful (local) | €19.14 | €7.59 (25%) | €9.71 (32%) | €485.50 | not stated | see calculator |
| Embroidered Beanie | €28.00 | Printful (local) | €17.04 | €7.88 (28%) | €9.87 (35%) | €493.50 | not stated | Gelato (5 to 10 business days, €17.33) |
| Matte Wall Poster | €26.00 | Printify (local) | €11.18 | €11.93 (46%) | €13.78 (53%) | €689.00 | 3d prod (transit varies) | Gelato (4 to 11 business days, €13.20) |
| Framed Poster | €67.00 | Gelato (local) | €33.17 | €27.05 (40%) | €31.61 (47%) | €1580.50 | 5 to 8 business days | Gelato (5 to 8 business days, €33.17) |
| Canvas Print | €55.00 | Printify (local) | €19.24 | €30.12 (55%) | €33.88 (62%) | €1694.00 | 2.5d prod (transit varies) | see calculator |
| Throw Pillow | €35.00 | Printful (local) | €25.49 | €5.76 (16%) | €8.21 (23%) | €410.50 | not stated | see calculator |
| Tough Phone Case | €27.00 | Podbase (local) | €13.88 | €10.13 (38%) | €12.06 (45%) | €603.00 | 3 to 7 business days | Podbase (3 to 7 business days, €13.88) |


## 2027 Cross-Border Tariffs, De Minimis & Local-Fulfillment Benchmark

Tariff rules read 2026-12-25. US $800 de minimis ended 2025-08-29 (law ends 2027-07-01). Active added US duty: 10% to 12.5% (hearings on proposed rates start 2027-01-25). EU imports from outside EU: €5 per item kind (€3 duty + €2 handling). UK duty-free up to £135 (ends by October 2028).

### US Added Import Duty by Manufacturing Origin (2027)

| Made in | Active added duty | Proposed 2027 rate | Notes |
|---|---|---|---|
| UK | 10% | None yet | Standard product duty applies on top |
| EU | 10% | 15% | The product's own duty is included |
| Canada | 10% | None yet | 0% if it qualifies for the trade agreement |
| Mexico | 10% | None yet | 0% if it qualifies for the trade agreement |
| China | 12.5% | up to 20% | Older duties on Chinese goods come on top |
| Australia | 12.5% | None yet | Standard product duty applies on top |

### Total US Duty by Product Type (UK-Made Shipments, $30 Order Example)

| Product | US duty rate | Duty on $30 order |
|---|---|---|
| Poster or framed print | 0% | $0.00 |
| Greeting card | 0% | $0.00 |
| Sticker | 15.8% | $4.74 |
| Tote bag or cushion | 16.3% | $4.89 |
| Mug | 18.5% | $5.55 |
| T-shirt or hoodie | 26.5% | $7.95 |
| Cap | 44.5% | $13.35 |

### Who Pays US Duty (DDP) on Cross-Border POD Orders

| Supplier | Who pays US duty | Policy summary |
|---|---|---|
| Printful | Printful pays | Printful makes what it can in the US. When an order comes from abroad it always goes to the US with duty already paid, and Printful says that costs you and your buyer nothing extra. |
| Printify | Usually Printify's printer | Printify's printers abroad prepay the duty wherever they can, at no added cost to you or your buyer. Eight of its printers can't ship to the US for now: four in the EU, three in the UK and one in Australia. |
| Gelato | Gelato, with economy shipping | Gelato prints in the US through partners there. An order that crosses the border is sent with duty paid when you choose its economy shipping. With other shipping your buyer can be asked to pay. |
| Inkthreadable | You do | Inkthreadable prints in the UK and sends US orders with duty paid, then adds that duty to what it charges you. Prints and cards owe none, so nothing is added for them. |

### Non-Apparel Local Fulfillment Coverage (71 Products)
US local makers: 71 of 71 | EU local makers: 47 (cheaper than cross-border on 40/40 comparable products) | UK local makers: 45 (cheaper than cross-border on 34/40).

## Summary by Product Type (Live Base Cost, Shipping & Delivered Total)

| Product type | Blank and print | Cheapest US delivered | Median of suppliers | Suppliers compared | Fastest to a US door | Price for 30% on Etsy | UK | EU | Canada | Australia |
|---|---|---|---|---|---|---|---|---|---|---|
| T-Shirts | Bella+Canvas 3001, DTG | $16.04 (Fourthwall) | $17.27 | 7 | 5-11 days (Printful) | $27.26 | £10.12 | €15.82 | C$29.60 | A$33.55 |
| Stickers | print and cut | $6.57 (Printify) | $6.90 | 2 | 5-9 days (Printful) | $11.60 | £5.51 | €6.11 | C$10.72 | A$14.10 |
| Hats | Yupoong 6245CM, embroidery | $18.69 (Gelato) | $20.03 | 3 | 5-11 days (Printful) | $31.63 | £17.63 | €19.14 | C$31.30 | A$35.53 |
| Phone Cases | sublimation | $15.19 (Gelato) | $16.94 | 4 | 5-9 days (Printful) | $25.86 | £14.12 | €13.88 | C$26.04 | A$29.53 |
| Posters | giclée print | $11.75 (Gelato) | $12.26 | 3 | 5-9 days (Printful) | $20.18 | £9.67 | €11.17 | C$19.01 | A$23.12 |
| Hoodies | Gildan 18500, DTG | $29.05 (Printify) | $30.49 | 5 | 5-11 days (Printful) | $48.76 | £21.23 | €25.36 | C$44.35 | A$50.30 |
| Mugs | sublimation | $9.14 (Teelaunch) | $12.64 | 7 | 5-9 days (Printful) | $15.86 | £6.89 | €10.08 | C$20.98 | A$26.69 |
| Socks | sublimation | $12.23 (Printful) | $12.51 | 2 | 5-9 days (Printful) | $20.96 | £9.17 | €15.50 | n/a | n/a |
| Tote Bags | DTG | $15.02 (Printify) | $15.22 | 2 | n/a | $25.58 | £14.55 | €17.65 | C$25.35 | A$28.49 |
| Canvas | giclée print | $20.91 (Printful) | $21.42 | 2 | 5-9 days (Printful) | $35.30 | £15.02 | €19.23 | C$35.66 | A$40.43 |
| Leggings | cut-and-sew all-over print | $28.97 (Printful) | $36.10 | 2 | 5-9 days (Printful) | $48.63 | £24.32 | €29.41 | C$44.92 | A$49.16 |
| Ornaments | sublimation | $12.04 (Printful) | $12.32 | 2 | 5-9 days (Printful) | $20.65 | £12.54 | €14.76 | C$23.12 | A$24.74 |
| Wrapping Paper | print | $21.95 (Printify) | $22.36 | 2 | 5-9 days (Printful) | $37.03 | n/a | n/a | n/a | n/a |
| Christmas Stockings | sublimation | $25.36 (Printful) | $25.84 | 2 | 5-9 days (Printful) | $42.66 | n/a | n/a | n/a | n/a |
| Christmas Tree Skirts | sublimation | $51.60 (Printify) | $51.87 | 2 | 5-9 days (Printful) | $86.03 | n/a | n/a | n/a | n/a |
| Gift Bags | print | $11.74 (Printify) | $11.76 | 2 | 5-9 days (Printful) | $20.15 | n/a | n/a | n/a | n/a |
| Christmas Sweaters | cut-and-sew all-over print | $44.01 (Printful) | $44.01 | 1 | 5-9 days (Printful) | $73.49 | n/a | n/a | n/a | n/a |
| Blankets | sublimation | $25.18 (PrintKK) | $31.15 | 3 | 5-9 days (Printful) | $42.36 | £23.86 | €30.63 | n/a | A$57.86 |
| Sherpa Blankets | sublimation | $41.68 (Printify) | $45.92 | 2 | 5-9 days (Printful) | $69.63 | n/a | n/a | n/a | n/a |
| Fleece Blankets | sublimation | $35.37 (Printify) | $36.18 | 2 | 5-9 days (Printful) | $59.20 | n/a | n/a | n/a | n/a |
| Calendars | print | $16.30 (Gelato) | $19.36 | 3 | 5-9 days (Printful) | $27.69 | £13.23 | €16.81 | C$27.79 | A$28.69 |
| Desk Calendars | print | $14.75 (Printful) | $14.91 | 2 | 5-9 days (Printful) | $25.13 | n/a | n/a | n/a | n/a |
| Christmas Cards | print | $7.44 (Printful) | $9.08 | 2 | 5-9 days (Printful) | $13.05 | n/a | n/a | C$36.19 | n/a |
| Framed Posters | framed print | $43.49 (Printful) | $46.34 | 3 | 5-9 days (Printful) | $72.63 | £25.99 | €33.18 | C$63.40 | A$71.48 |
| Spiral Notebooks | print | $17.52 (Printful) | $22.58 | 2 | 5-9 days (Printful) | $29.70 | n/a | €16.76 | n/a | n/a |
| All-Over Print Hoodies | cut-and-sew all-over print | $50.25 (Printful) | $60.24 | 2 | 5-9 days (Printful) | $83.80 | n/a | n/a | n/a | n/a |
| Pajama Pants | sublimation | $24.11 (PrintKK) | $24.11 | 1 | 6-22 days (PrintKK) | $40.60 | n/a | n/a | n/a | n/a |
| Robes | DTF | $33.25 (Printify) | $33.25 | 1 | n/a | $55.70 | n/a | n/a | n/a | n/a |
| Puffer Jackets | cut-and-sew all-over print | $73.19 (Printify) | $73.19 | 1 | 6-11 days (Printify) | $121.72 | n/a | n/a | n/a | n/a |
| Hawaiian Shirts | cut-and-sew all-over print | $48.33 (Printify) | $48.33 | 1 | 6-11 days (Printify) | $80.63 | n/a | n/a | n/a | n/a |
| Baseball Jerseys | cut-and-sew all-over print | $37.16 (Printify) | $39.44 | 2 | 5-9 days (Printful) | $62.18 | n/a | n/a | n/a | n/a |
| Sports Jerseys | cut-and-sew all-over print | $33.03 (Printify) | $34.64 | 2 | 5-9 days (Printful) | $55.35 | n/a | n/a | n/a | n/a |
| Hockey Jerseys | cut-and-sew all-over print | $38.59 (Printful) | $38.59 | 1 | 5-9 days (Printful) | $64.53 | n/a | n/a | n/a | n/a |
| Denim Jackets | DTG | $55.86 (Printful) | $55.86 | 1 | 5-11 days (Printful) | $93.08 | n/a | n/a | n/a | n/a |
| Rash Guards | cut-and-sew all-over print | $40.41 (Printful) | $40.41 | 1 | 5-9 days (Printful) | $67.55 | n/a | n/a | n/a | n/a |
| Toddler Sweatshirts | Rabbit Skins 3317, DTG | $23.48 (Printful) | $23.48 | 1 | 5-11 days (Printful) | $39.56 | n/a | n/a | n/a | n/a |
| Performance Shirts | Sport-Tek ST350, DTF | $21.88 (Gelato) | $22.69 | 2 | n/a | $36.92 | n/a | n/a | n/a | n/a |
| Comfort Colors Sweatshirts | Comfort Colors 1566, DTG | $37.65 (Gelato) | $39.78 | 3 | 5-11 days (Printful) | $62.98 | £32.68 | €39.03 | C$58.90 | A$72.49 |
| Comfort Colors Hoodies | Comfort Colors 1567, DTG | $47.20 (Printify) | $48.57 | 2 | 5-11 days (Printful) | $78.76 | n/a | n/a | n/a | n/a |
| Comfort Colors Long Sleeves | Comfort Colors 6014, DTG | $25.36 (Printful) | $25.59 | 3 | 5-11 days (Printful) | $42.66 | n/a | n/a | n/a | n/a |
| Dog Collars | sublimation | $19.13 (Printify) | $19.13 | 1 | n/a | $32.36 | n/a | n/a | n/a | n/a |
| Dog Leashes | UV print | $25.34 (Printify) | $25.34 | 1 | n/a | $42.63 | n/a | n/a | n/a | n/a |
| Dog Hoodies | DTF | $15.63 (PrintKK) | $36.33 | 2 | 5-21 days (PrintKK) | $26.59 | £29.74 | €39.43 | n/a | n/a |
| Temporary Tattoos | UV print | $16.78 (Printify) | $16.78 | 1 | 7-12 days (Printify) | $28.49 | n/a | n/a | n/a | n/a |
| Bookmarks | sublimation | $12.57 (Printify) | $12.57 | 1 | n/a | $21.52 | n/a | n/a | n/a | n/a |
| Coloring Books | print | $14.72 (Printify) | $14.74 | 2 | 5-9 days (Printful) | $25.08 | n/a | n/a | n/a | n/a |
| Board Books | print | $23.42 (Printful) | $25.70 | 2 | 5-9 days (Printful) | $39.46 | n/a | n/a | n/a | n/a |
| Necklaces | sublimation | $19.76 (Printify) | $19.76 | 1 | n/a | $33.40 | n/a | n/a | n/a | n/a |
| Makeup Bags | DTG | $26.57 (Printify) | $26.57 | 1 | n/a | $44.66 | n/a | n/a | n/a | n/a |
| Zipper Pouches | sublimation | $13.50 (Printify) | $13.50 | 1 | n/a | $23.06 | n/a | n/a | n/a | n/a |
| Sling Bags | Comfort Colors CCSB0, embroidery | $31.54 (Printify) | $31.54 | 1 | n/a | $52.88 | n/a | n/a | n/a | n/a |
| Suitcases | sublimation | $190.08 (Printful) | $196.47 | 2 | 5-9 days (Printful) | $314.93 | n/a | n/a | n/a | n/a |
| Visors | Flexfit 8110, embroidery | $23.44 (Printful) | $23.44 | 1 | 5-11 days (Printful) | $39.49 | n/a | n/a | n/a | n/a |
| Slippers | sublimation | $22.24 (Printify) | $22.24 | 1 | 6-11 days (Printify) | $37.50 | n/a | n/a | n/a | n/a |
| Slides | sublimation | $46.54 (Printify) | $46.54 | 1 | 4-10 days (Printify) | $77.68 | n/a | n/a | n/a | n/a |
| Scarves | sublimation | $31.13 (Printify) | $31.13 | 1 | n/a | $52.20 | n/a | n/a | n/a | n/a |
| Ties | sublimation | $18.67 (Printify) | $18.67 | 1 | n/a | $31.60 | n/a | n/a | n/a | n/a |
| Lunch Bags | sublimation | $31.79 (Printify) | $31.79 | 1 | n/a | $53.29 | n/a | n/a | n/a | n/a |
| Car Mats | sublimation | $87.91 (Printify) | $87.91 | 1 | n/a | $146.05 | n/a | n/a | n/a | n/a |
| Golf Balls | sublimation | $31.82 (Printify) | $31.82 | 1 | n/a | $53.35 | n/a | n/a | n/a | n/a |
| Golf Towels | sublimation | $16.78 (Printify) | $16.78 | 1 | n/a | $28.49 | n/a | n/a | n/a | n/a |
| Bumper Stickers | UV print | $10.38 (Printify) | $10.38 | 1 | n/a | $17.90 | n/a | n/a | n/a | n/a |
| License Plates | sublimation | $17.65 (Printify) | $17.67 | 2 | 5-9 days (Printful) | $29.92 | n/a | n/a | n/a | n/a |
| MacBook Cases | print | $26.63 (Podbase) | $26.63 | 1 | 5-10 days (Podbase) | $44.76 | n/a | n/a | n/a | n/a |
| Kindle Cases | UV print | $23.69 (Printify) | $24.01 | 2 | 5-9 days (Printful) | $39.90 | n/a | n/a | n/a | n/a |
| iPad Cases | print | $28.77 (Podbase) | $28.77 | 1 | 5-10 days (Podbase) | $48.30 | n/a | n/a | n/a | n/a |
| Phone Grips | print | $15.93 (Podbase) | $15.93 | 1 | 5-10 days (Podbase) | $27.08 | n/a | n/a | n/a | n/a |
| MagSafe Wallets | UV print | $13.81 (PrintKK) | $19.38 | 2 | 5-12 days (PrintKK) | $23.58 | n/a | n/a | n/a | n/a |
| Watch Bands | sublimation | $27.41 (Printify) | $27.41 | 1 | n/a | $46.05 | n/a | n/a | n/a | n/a |
| Neck Gaiters | sublimation | $9.32 (PrintKK) | $15.44 | 3 | 5-9 days (Printful) | $16.15 | n/a | n/a | n/a | n/a |
| Bandanas | cut-and-sew all-over print | $15.44 (Printful) | $15.44 | 1 | 5-9 days (Printful) | $26.26 | n/a | n/a | n/a | n/a |
| Notepads | print | $9.75 (Printful) | $9.75 | 1 | 5-9 days (Printful) | $16.86 | n/a | n/a | n/a | n/a |
| Umbrellas | sublimation | $40.02 (Printify) | $40.02 | 1 | 6-11 days (Printify) | $66.89 | n/a | n/a | n/a | n/a |
| Compact Mirrors | sublimation | $19.74 (Printify) | $19.74 | 1 | n/a | $33.38 | n/a | n/a | n/a | n/a |
| Teddy Bears | sublimation | $33.42 (Printful) | $33.42 | 1 | 5-9 days (Printful) | $55.99 | n/a | n/a | n/a | n/a |
| 40 oz Tumblers | UV print | $21.70 (PrintKK) | $21.70 | 1 | 5-22 days (PrintKK) | $36.62 | n/a | n/a | n/a | n/a |
| Color-Changing Mugs | sublimation | $11.36 (PrintKK) | $14.04 | 2 | 5-20 days (PrintKK) | $19.52 | £9.40 | €15.88 | C$27.30 | A$36.00 |
| Glass Mugs | sublimation | $25.49 (Printify) | $25.49 | 1 | n/a | $42.88 | n/a | n/a | n/a | n/a |
| Beer Steins | sublimation | $31.49 (Printify) | $31.49 | 1 | 4-10 days (Printify) | $52.80 | n/a | n/a | n/a | n/a |
| Shot Glasses | sublimation | $16.92 (Printify) | $16.92 | 1 | 7-12 days (Printify) | $28.72 | n/a | n/a | n/a | n/a |
| Woven Blankets | weaving | $48.31 (Printify) | $48.31 | 1 | 5-10 days (Printify) | $80.60 | n/a | n/a | n/a | n/a |
| Hooded Blankets | sublimation | $77.19 (Printify) | $77.19 | 1 | n/a | $128.33 | n/a | n/a | n/a | n/a |
| Baby Blankets | sublimation | $26.04 (Printify) | $26.04 | 1 | n/a | $43.79 | n/a | n/a | n/a | n/a |
| Swaddle Blankets | sublimation | $34.10 (Printify) | $34.10 | 1 | n/a | $57.10 | n/a | n/a | n/a | n/a |
| Curtains | sublimation | $50.95 (Printful) | $51.14 | 2 | 5-9 days (Printful) | $84.96 | n/a | n/a | n/a | n/a |
| Flags | sublimation | $16.71 (PrintKK) | $28.34 | 3 | 5-9 days (Printful) | $28.36 | n/a | n/a | n/a | n/a |
| Outdoor Pillows | cut-and-sew all-over print | $29.67 (Printful) | $30.15 | 2 | 5-9 days (Printful) | $49.79 | n/a | n/a | n/a | n/a |
| Custom-Shaped Pillows | cut-and-sew all-over print | $21.10 (Printful) | $21.10 | 1 | 5-9 days (Printful) | $35.62 | n/a | n/a | n/a | n/a |
| Body Pillows | sublimation | $76.45 (Printify) | $76.45 | 1 | n/a | $127.10 | n/a | n/a | n/a | n/a |
| Yard Signs | print | $39.62 (Printify) | $39.62 | 1 | n/a | $66.23 | n/a | n/a | n/a | n/a |
| Serving Trays | sublimation | $70.08 (Printify) | $70.08 | 1 | n/a | $116.59 | n/a | n/a | n/a | n/a |
| Glass Ornaments | UV print | $11.88 (Printify) | $11.88 | 1 | 5-10 days (Printify) | $20.39 | n/a | n/a | n/a | n/a |
| Snow Globes | UV print | $25.48 (Printify) | $25.48 | 1 | 7-12 days (Printify) | $42.86 | n/a | n/a | n/a | n/a |
| Oven Mitts | sublimation | $27.66 (Printify) | $27.66 | 1 | n/a | $46.46 | n/a | n/a | n/a | n/a |
| Wallpaper | print | $23.10 (PrintKK) | $23.10 | 1 | 3-18 days (PrintKK) | $38.93 | n/a | n/a | n/a | n/a |
| Metal Signs | UV print | $8.46 (PrintKK) | $8.46 | 1 | 3-22 days (PrintKK) | $14.73 | n/a | n/a | n/a | n/a |
| Wood Signs | print | $9.59 (PrintKK) | $24.17 | 2 | 4-22 days (PrintKK) | $16.60 | £20.62 | €26.14 | C$44.13 | A$52.26 |
| Foam Boards | print | $38.04 (Gelato) | $43.86 | 2 | n/a | $63.62 | n/a | n/a | C$57.19 | n/a |
| Wall Decals | print | $24.86 (Printify) | $24.86 | 1 | n/a | $41.83 | n/a | n/a | n/a | n/a |

## Summary by Exact Blank Model (61 Blanks)

| Blank model | Product | Cheapest US delivered | Median | Suppliers | Fastest to a US door | Price for 30% on Etsy |
|---|---|---|---|---|---|---|
| Bella+Canvas 3001 | Unisex Staple T-Shirt | $16.04 (Fourthwall) | $17.27 | 9 | 5-11 days (Printful) | $27.26 |
| Gildan 18500 | Unisex Pullover Hoodie | $29.05 (Printify) | $30.44 | 6 | 5-11 days (Printful) | $48.76 |
| Comfort Colors 1717 | Heavyweight Garment-Dyed Tee | $18.00 (Printify) | $19.78 | 5 | 5-11 days (Printful) | $30.50 |
| Gildan 18000 | Unisex Crewneck Sweatshirt | $24.26 (Gelato) | $27.06 | 5 | 5-11 days (Printful) | $40.85 |
| Gildan 5000 | Gildan Classic Tee | $9.90 (PrintKK) | $14.97 | 5 | 5-11 days (Printful) | $17.10 |
| Bella+Canvas 3001Y | Youth T-Shirt | $16.89 (CustomCat) | $17.06 | 4 | 5-11 days (Printful) | $28.66 |
| Bella+Canvas 3010 | Oversized Boxy Tee | $19.34 (CustomCat) | $22.19 | 4 | 5-11 days (Printful) | $32.72 |
| Gildan 18500B | Youth Pullover Hoodie | $26.09 (Gelato) | $27.98 | 4 | 5-11 days (Printful) | $43.88 |
| Gildan 64000 | Softstyle Tee | $14.98 (Printful) | $15.17 | 4 | 5-11 days (Printful) | $25.50 |
| AS Colour 5161 | Relaxed Hoodie | $42.46 (Gelato) | $48.16 | 3 | 5-11 days (Printful) | $70.93 |
| Bella+Canvas 3001T | Toddler T-Shirt | $15.98 (Printify) | $18.09 | 3 | 5-11 days (Printful) | $27.16 |
| Bella+Canvas 3005 | Unisex V-Neck Tee | $19.91 (Printify) | $20.71 | 3 | 5-11 days (Printful) | $33.66 |
| Bella+Canvas 3413 | Tri-Blend Tee | $21.25 (CustomCat) | $22.79 | 3 | 5-11 days (Printful) | $35.88 |
| Bella+Canvas 3480 | Unisex Tank Top | $18.71 (Printify) | $19.60 | 3 | 5-11 days (Printful) | $31.68 |
| Bella+Canvas 3501 | Unisex Long Sleeve Tee | $22.14 (CustomCat) | $23.78 | 3 | 5-11 days (Printful) | $37.35 |
| Bella+Canvas 3719 | Unisex Sponge Fleece Hoodie | $40.87 (Printful) | $43.81 | 3 | 5-11 days (Printful) | $68.30 |
| Bella+Canvas 6400 | Women's Relaxed Tee | $17.75 (Printify) | $19.31 | 3 | 5-11 days (Printful) | $30.09 |
| Bella+Canvas 7502 | Women's Cropped Hoodie | $42.35 (Printify) | $43.00 | 3 | 5-11 days (Printful) | $70.75 |
| Comfort Colors 1566 | Garment-Dyed Sweatshirt | $37.65 (Gelato) | $39.78 | 3 | 5-11 days (Printful) | $62.98 |
| Comfort Colors 3023CL | Women's Boxy Tee | $20.60 (Printful) | $22.36 | 3 | 5-11 days (Printful) | $34.80 |
| Comfort Colors 6014 | Garment-Dyed Long Sleeve Tee | $25.36 (Printful) | $25.59 | 3 | 5-11 days (Printful) | $42.66 |
| Comfort Colors 9360 | Garment-Dyed Tank Top | $22.60 (Gelato) | $23.78 | 3 | 5-11 days (Printful) | $38.10 |
| Gildan 64000L | Gildan 64000L Women's Softstyle T-Shirt | $14.79 (Printful) | $16.16 | 3 | 5-11 days (Printful) | $25.19 |
| Independent Trading SS4500 | Independent Trading Co. SS4500 Unisex Midweight Hoodie | $32.47 (Printify) | $37.09 | 3 | 5-10 days (Printify) | $54.42 |
| Lane Seven LS19001 | Lane Seven Heavyweight Hoodie | $37.48 (Gelato) | $37.85 | 3 | 5-11 days (Printful) | $62.70 |
| Next Level 3600 | Next Level Tee | $16.66 (Printify) | $20.75 | 3 | 5-11 days (Printful) | $28.29 |
| Next Level 3604 | Cotton Ringer Tee | $20.14 (Printful) | $20.71 | 3 | 5-11 days (Printful) | $34.03 |
| Next Level 6210 | Next Level 6210 Unisex Fitted CVC T-Shirt | $16.83 (Printful) | $18.09 | 3 | 5-11 days (Printful) | $28.56 |
| Next Level 6733 | Women's Tri-Blend Racerback Tank | $21.46 (Printify) | $22.26 | 3 | 5-11 days (Printful) | $36.22 |
| Sport-Tek ST357 | Sport-Tek ST357 Unisex Quarter-Zip Pullover | $29.09 (Printful) | $29.82 | 3 | 5-9 days (Printful) | $48.83 |
| Yupoong 6006 | 5-Panel Trucker Cap | $19.24 (Gelato) | $20.18 | 3 | 5-11 days (Printful) | $32.55 |
| AS Colour 5082 | Heavy Faded Oversized Tee | $29.75 (Printful) | $32.53 | 2 | 5-11 days (Printful) | $49.92 |
| AWDis JH043 | Heavyweight Letterman Jacket | $58.00 (Printify) | $62.45 | 2 | 5-9 days (Printful) | $96.62 |
| Bella+Canvas 3001B | Infant Jersey Tee | $17.52 (Printful) | $18.45 | 2 | 5-11 days (Printful) | $29.70 |
| Bella+Canvas 3483 | Unisex Muscle Tank | $20.82 (Printify) | $21.39 | 2 | 5-11 days (Printful) | $35.16 |
| Bella+Canvas 3501Y | Youth Long Sleeve Tee | $21.91 (Printful) | $22.83 | 2 | 5-11 days (Printful) | $36.96 |
| Bella+Canvas 3512 | Unisex Jersey Hooded Long Sleeve | $26.41 (Printful) | $26.42 | 2 | 5-11 days (Printful) | $44.40 |
| Bella+Canvas 4737 | Unisex Heavyweight Sweatpant | $46.42 (Printful) | $49.25 | 2 | 5-11 days (Printful) | $77.48 |
| Big Accessories BX003 | Bucket Hat | $21.71 (Printful) | $23.01 | 2 | 5-11 days (Printful) | $36.63 |
| Comfort Colors 1469 | Lightweight Cotton Sweatpants | $39.74 (Printful) | $45.10 | 2 | 5-11 days (Printful) | $66.43 |
| Comfort Colors 1567 | Garment-Dyed Hoodie | $47.20 (Printify) | $48.57 | 2 | 5-11 days (Printful) | $78.76 |
| Comfort Colors 6030 | Garment-Dyed Pocket Tee | $24.13 (Printify) | $24.71 | 2 | 5-11 days (Printful) | $40.63 |
| Cotton Heritage M7580 | Unisex Premium Jogger | $39.17 (Printful) | $40.32 | 2 | 5-11 days (Printful) | $65.49 |
| Doggie Skins 3902 | Pet Tank Top | $29.54 (Printify) | $29.58 | 2 | 6-11 days (Printify) | $49.58 |
| Econscious EC8000 | Organic Cotton Tote Bag | $20.96 (Printful) | $21.09 | 2 | 5-11 days (Printful) | $35.39 |
| Flexfit 8110 | Visor | $23.44 (Printful) | $25.40 | 2 | 5-11 days (Printful) | $39.49 |
| Gildan 18000B | Youth Crewneck Sweatshirt | $22.73 (Printful) | $23.88 | 2 | 5-11 days (Printful) | $38.32 |
| Independent Trading PRM4500 | Embroidered Pigment-Dyed Hoodie | $56.01 (Printful) | $57.13 | 2 | 5-11 days (Printful) | $93.33 |
| Independent Trading SS4500Z | Unisex Zip Hoodie | $45.54 (Printify) | $45.55 | 2 | 5-11 days (Printful) | $76.02 |
| Jerzees 975MPR | Jerzees 975MPR Unisex Joggers | $32.19 (Printful) | $33.82 | 2 | 5-11 days (Printful) | $53.96 |
| Port Authority K500 | Embroidered Polo Shirt | $26.11 (Printful) | $27.24 | 2 | 5-11 days (Printful) | $43.90 |
| Portman & Pooch PP002 | Pet Hoodie | $43.77 (Printify) | $50.40 | 2 | n/a | $73.09 |
| Rabbit Skins 3317 | Toddler Sweatshirt | $23.48 (Printful) | $24.58 | 2 | 5-11 days (Printful) | $39.56 |
| Rabbit Skins 3326 | Toddler Pullover Hoodie | $28.02 (Printful) | $28.58 | 2 | 5-11 days (Printful) | $47.06 |
| Rabbit Skins 4424 | Infant Bodysuit | $16.12 (Printify) | $16.37 | 2 | 5-11 days (Printful) | $27.39 |
| Richardson 112 | Snapback Trucker Cap | $21.28 (Gelato) | $23.62 | 2 | 8-13 days (Printify) | $35.92 |
| Sport-Tek ST350 | Performance T-Shirt | $21.88 (Gelato) | $22.69 | 2 | n/a | $36.92 |
| Stanley/Stella SASU025 | Organic Oversized Sweatshirt | $49.76 (Printful) | $52.60 | 2 | 5-11 days (Printful) | $82.99 |
| Stanley/Stella SATU007 | Organic Cotton Tee | $19.91 (Printful) | $20.93 | 2 | 5-11 days (Printful) | $33.66 |
| Yupoong 1501KC | Embroidered Beanie | $16.95 (Gelato) | $18.85 | 2 | 8-13 days (Printify) | $28.76 |
| Yupoong 6245CM | Embroidered Dad Hat | $18.69 (Gelato) | $22.58 | 2 | 7-12 days (Printify) | $31.63 |

Every supplier for each product, how the prices are read and how to cite them: [benchmark.md](./benchmark.md).

## Shareable 2027 Real Net-Profit Breakdown Cards (Zero Login)

Generate or download live 1200x630 PNG unit-economics breakdown cards splitting exact base garment + print cost, fulfillment shipping, cross-border duty, and itemized Etsy, Shopify, TikTok Shop, and Sellfy fees across wired suppliers:

- **Zero-Login Interactive Calculator:** [bestprintondemand.co/tools/profit-calculator](https://bestprintondemand.co/tools/profit-calculator?utm_source=github&utm_medium=readme&utm_campaign=profit-card-2027)
- **Live JSON API (keyless, CORS *):** `GET https://bestprintondemand.co/api/v1/net-profit?sku=unisex-tee&retail_price=28&channel=etsy&region=US&monthly_orders=60`
- **Dynamic PNG Breakdown Card API:** `GET https://bestprintondemand.co/api/profit-card?sku=unisex-tee&channel=etsy-std&region=US&retail=28&orders=60`

### 1. $28 Bella+Canvas 3001 Tee on Etsy Standard (US, Free Shipping)
![2027 Bella+Canvas 3001 Etsy US Real Net-Profit Breakdown](cards/etsy-bella-canvas-3001-us.png)

### 2. $49 Gildan 18500 Hoodie on Etsy + 15% Offsite Ads (US)
![2027 Gildan 18500 Hoodie Etsy 15% Offsite Ads Breakdown](cards/etsy-offsite-gildan-18500-hoodie-us.png)

### 3. $38 Heavyweight Streetwear Tee on Shopify Basic (US)
![2027 Heavyweight Streetwear Tee Shopify US Breakdown](cards/shopify-heavyweight-streetwear-us.png)

### 4. $28 Gildan 5000 Tee on TikTok Shop US (6% Fee)
![2027 Gildan 5000 Tee TikTok Shop US Breakdown](cards/tiktok-gildan-5000-tee-us.png)

### 5. $22 11oz Ceramic Mug on Etsy UK (Local Inkthreadable vs Cross-Border)
![2027 UK 11oz Ceramic Mug Etsy Local vs Cross-Border Breakdown](cards/uk-local-11oz-mug-etsy.png)

---

## European Local-Fulfillment Editions (2027 EU Delivered Costs, Zero Customs Duty)

Every European edition below is priced directly in EUR from EU-local Printify, Gelato, and Printful facilities (verified December 2026, pre-VAT, first-item shipping included):

| Market & Language | Bella+Canvas 3001 Tee (Lowest EU) | Gildan 18500 Hoodie (Lowest EU) | 11oz Ceramic Mug (Lowest EU) | Live Comparison Page |
|---|---|---|---|---|
| **Germany (Deutsch)** | EUR 14.44 (Gelato PL) | EUR 23.62 (Printify EU) | EUR 8.92 (Gelato CZ) | [Printful vs. Printify Deutschland 2027](https://bestprintondemand.co/de/printful-vs-printify?utm_source=github&utm_medium=readme&utm_campaign=eu-2027-de) |
| **France (Francais)** | EUR 14.80 (Gelato FR) | EUR 23.62 (Printify EU) | EUR 10.12 (Gelato FR) | [Printful ou Printify France 2027](https://bestprintondemand.co/fr/printful-vs-printify?utm_source=github&utm_medium=readme&utm_campaign=eu-2027-fr) |
| **Spain (Espanol)** | EUR 14.70 (Gelato IT) | EUR 23.62 (Printify EU) | EUR 9.62 (Gelato ES) | [Printful o Printify Espana 2027](https://bestprintondemand.co/es/printful-vs-printify?utm_source=github&utm_medium=readme&utm_campaign=eu-2027-es) |
| **Netherlands (Nederlands)** | EUR 15.62 (Printful EU) | EUR 23.62 (Printify EU) | EUR 10.76 (Printful EU) | [Printful of Printify Nederland 2027](https://bestprintondemand.co/nl/printful-vs-printify?utm_source=github&utm_medium=readme&utm_campaign=eu-2027-nl) |
| **Italy (Italiano)** | EUR 14.70 (Gelato IT) | EUR 23.62 (Printify EU) | EUR 9.62 (Gelato IT) | [Printful o Printify Italia 2027](https://bestprintondemand.co/it/printful-vs-printify?utm_source=github&utm_medium=readme&utm_campaign=eu-2027-it) |
| **LATAM & Brazil** | Local & US-routed options | Mexico / Brazil / CO / AR / CL / PE | Full landed breakdowns | [Mexico (ES)](https://bestprintondemand.co/es/print-on-demand-mexico?utm_source=github&utm_medium=readme&utm_campaign=latam-2027) · [Brasil (PT)](https://bestprintondemand.co/pt/print-on-demand-brasil?utm_source=github&utm_medium=readme&utm_campaign=latam-2027) |

![2027 EU Printful vs Printify vs Gelato Germany](cards/bpod-eu-2027-de-printful-vs-printify.png)

## 2027 Print-on-Demand Supplier Awards (Measured by Live Delivered Price, Speed & App Store Rating)

Full methodology, category winners, and free embeddable supplier badges: [2027 Print-on-Demand Awards](https://bestprintondemand.co/print-on-demand-awards?utm_source=github&utm_medium=readme&utm_campaign=awards-2027) · [Embeddable Badges](https://bestprintondemand.co/print-on-demand-awards/badges?utm_source=github&utm_medium=readme&utm_campaign=awards-2027).

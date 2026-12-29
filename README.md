# Print-on-demand profit calculator 2027: Printify, Printful and Gelato compared

A free calculator that shows what Printify, Printful, Gelato and other suppliers charge for the same product, printed and delivered in the US, and what you keep after Etsy, Shopify or TikTok Shop fees. No account needed.

**[Open the calculator](https://founden-bot.github.io/print-on-demand-benchmark-2027/)** or [download the spreadsheet](https://founden-bot.github.io/print-on-demand-benchmark-2027/2027-pod-profit-calculator-etsy-shopify-tiktok.xlsx) for Excel and Google Sheets. The prices are read again every day by [BestPrintOnDemand](https://bestprintondemand.co/?utm_source=github&utm_medium=readme&utm_campaign=jan2027-pod-launch), free to reuse with attribution (CC BY 4.0).

## What seven bestsellers cost at Printify, Printful and Gelato, and what you keep

Each supplier price is one item on the free plan, printed and delivered in the US. The last three columns are what you keep with the cheapest of the three when you offer free US shipping, after the shop's fees and before ads: **Etsy** ($0.20 + 6.5% + 3% + $0.25), **Shopify Basic** (2.9% + $0.30) and **TikTok Shop US** (6%). The table is rebuilt every day from the live prices.

<!-- live:rows -->

Read on December 29, 2026.

| Product | You charge | Printify | Printful | Gelato | Cheapest | Kept on Etsy | Kept on Shopify | Kept on TikTok Shop |
| --- | ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: |
| [Unisex Jersey Tee (Bella+Canvas 3001)](https://bestprintondemand.co/products/unisex-tee?utm_source=github&utm_medium=readme&utm_campaign=jan2027-pod-launch) | $25.00 | $16.64 | $17.27 | $16.08 | **Gelato** | **$6.09** | **$7.89** | **$7.42** |
| [Heavyweight Tee (Comfort Colors 1717)](https://bestprintondemand.co/products/heavyweight-tee?utm_source=github&utm_medium=readme&utm_campaign=jan2027-pod-launch) | $30.00 | $18.00 | $20.95 | $20.78 | **Printify** | **$8.70** | **$10.83** | **$10.20** |
| [Pullover Hoodie (Gildan 18500)](https://bestprintondemand.co/products/pullover-hoodie?utm_source=github&utm_medium=readme&utm_campaign=jan2027-pod-launch) | $45.00 | $29.05 | $31.82 | $29.38 | **Printify** | **$11.22** | **$14.34** | **$13.25** |
| [Crewneck Sweatshirt (Gildan 18000)](https://bestprintondemand.co/products/crewneck-sweatshirt?utm_source=github&utm_medium=readme&utm_campaign=jan2027-pod-launch) | $38.00 | $27.06 | $28.36 | $24.26 | **Gelato** | **$9.68** | **$12.34** | **$11.46** |
| [Ceramic Mug (11 oz)](https://bestprintondemand.co/products/mug-11oz?utm_source=github&utm_medium=readme&utm_campaign=jan2027-pod-launch) | $18.00 | $12.71 | $13.16 | $13.15 | **Printify** | **$3.13** | **$4.47** | **$4.21** |
| [Matte Poster (18x24 in)](https://bestprintondemand.co/products/poster-matte?utm_source=github&utm_medium=readme&utm_campaign=jan2027-pod-launch) | $24.00 | $12.61 | $18.54 | $17.00 | **Printify** | **$8.66** | **$10.39** | **$9.95** |
| [Cotton Tote Bag](https://bestprintondemand.co/products/tote-bag?utm_source=github&utm_medium=readme&utm_campaign=jan2027-pod-launch) | $20.00 | $15.02 | $15.27 | $15.42 | **Printify** | **$2.63** | **$4.10** | **$3.78** |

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

- US Unisex T-shirt (Bella+Canvas 3001, DTG): cheapest like-for-like delivered total is $16.04 at Fourthwall (median $17.27, spread $7.95 across 7 suppliers; Etsy list price for 30% net margin is $27.26).
- US Pullover Hoodie (Gildan 18500, DTG): cheapest like-for-like delivered total is $29.05 at Printify (median $30.49, spread $6.74).
- US 11oz Ceramic Mug (sublimation): cheapest delivered total is $9.14 at Teelaunch (median $12.64).
- Exact blank benchmark (60 models compared across 2+ suppliers): Comfort Colors 1717 starts at $18.00 US delivered via Printify (median $19.78, spread $2.95).
- US shipping speed: fastest published order-to-door option is Printify Express Delivery at 2-3 business days (production included, Bella+Canvas 3001 & Gildan 5000 front prints); standard US DTG order-to-door runs 5-11 business days at Printful.
- 2027 tariffs and local fulfillment: the $800 US de minimis exemption ended Aug 29, 2025 (statutory end Jul 1, 2027), leaving cross-border US orders facing 10% to 12.5% added duty (proposed 15% EU and up to 20% China, hearings Jan 25, 2027); EU imports add €5 per item kind (€3 duty + €2 handling). Printing inside the EU is cheaper on 40 of 40 comparable non-apparel products.

## Supplier Shipping-Speed & Production SLA Leaderboard (US)

| Supplier | Facility / Origin | Production | Standard US transit | Standard US total | Fastest US option | Unit |
|---|---|---|---|---|---|---|
| Printify | US print providers (Printify Choice) | included in quote | 2-5 | n/a | 2-3 | business days |
| Printful | US in-house facilities (NC, TX, CA) | 2-7 | 3-4 | 5-11 | 3-10 | business days |
| Gelato | US local partner network | included in quote | included in quote | 10-14 | 7-8 | calendar days |
| Tapstitch | Los Angeles, CA (US-made streetwear line) | 1-2 | 3-5 | 4-7 | 4-7 | days |
| PrintKK (US-made) | Pomona, CA (Made in USA range) | 1-3 | 3-15 | 4-18 | 4-18 | business days |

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

## Summary by Exact Blank Model (60 Blanks)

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
| AWDis JH043 | Heavyweight Letterman Jacket | $57.97 (Printify) | $62.43 | 2 | 5-9 days (Printful) | $96.56 |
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

## Every Supplier, by Product Type

### T-Shirts (Bella+Canvas 3001, DTG)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Fourthwall | $11.75 | $4.29 | $16.04 | not stated |
| Gelato | $10.69 | $5.39 | $16.08 | not stated |
| Printify | $11.29 | $5.35 | $16.64 | not stated |
| Printful | $11.92 | $5.35 | $17.27 | 5-11 |
| Apliiq | $15.59 | $5.96 | $21.55 | not stated |
| Two Fifteen | $10.23 | $12.32 | $22.55 | not stated |
| Inkthreadable | $10.23 | $13.76 | $23.99 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/unisex-tee

### Stickers (print and cut)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $1.58 | $4.99 | $6.57 | not stated |
| Printful | $2.34 | $4.89 | $7.23 | 5-9 |

Every supplier's price for it: https://bestprintondemand.co/products/kiss-cut-sticker

### Hats (Yupoong 6245CM, embroidery)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Gelato | $14.30 | $4.39 | $18.69 | not stated |
| Printful | $14.94 | $5.09 | $20.03 | 5-11 |
| Printify | $21.07 | $5.39 | $26.46 | 7-12 |

Every supplier's price for it: https://bestprintondemand.co/products/dad-hat

### Phone Cases (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Gelato | $10.40 | $4.79 | $15.19 | not stated |
| Printify | $11.48 | $5.39 | $16.87 | not stated |
| Podbase | $10.64 | $6.36 | $17.00 | 5-10 |
| Printful | $14.23 | $5.59 | $19.82 | 5-9 |

Every supplier's price for it: https://bestprintondemand.co/products/phone-case

### Posters (giclée print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Gelato | $6.45 | $5.30 | $11.75 | not stated |
| Printify | $4.87 | $7.39 | $12.26 | not stated |
| Printful | $7.03 | $5.39 | $12.42 | 5-9 |

Every supplier's price for it: https://bestprintondemand.co/products/poster-matte

### Hoodies (Gildan 18500, DTG)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $19.86 | $9.19 | $29.05 | 8-13 |
| Gelato | $21.59 | $7.79 | $29.38 | not stated |
| Fourthwall | $22.20 | $8.29 | $30.49 | not stated |
| Printful | $22.63 | $9.19 | $31.82 | 5-11 |
| Apliiq | $23.99 | $11.80 | $35.79 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/pullover-hoodie

### Mugs (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Teelaunch | $3.65 | $5.49 | $9.14 | not stated |
| PrintKK | $9.89 | $0.00 | $9.89 | 4-21 |
| CustomCat | $6.82 | $5.39 | $12.21 | not stated |
| Fourthwall | $5.95 | $6.69 | $12.64 | not stated |
| Printify | $5.02 | $7.69 | $12.71 | 8-13 |
| Gelato | $6.26 | $6.89 | $13.15 | not stated |
| Printful | $6.07 | $7.09 | $13.16 | 5-9 |

Every supplier's price for it: https://bestprintondemand.co/products/mug-11oz

### Socks (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printful | $7.14 | $5.09 | $12.23 | 5-9 |
| Printify | $7.39 | $5.39 | $12.78 | 6-11 |

Every supplier's price for it: https://bestprintondemand.co/products/socks

### Tote Bags (DTG)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $9.67 | $5.35 | $15.02 | not stated |
| Gelato | $11.36 | $4.06 | $15.42 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/tote-bag

### Canvas (giclée print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printful | $13.72 | $7.19 | $20.91 | 5-9 |
| Printify | $10.63 | $11.29 | $21.92 | 8-13 |

Every supplier's price for it: https://bestprintondemand.co/products/canvas

### Leggings (cut-and-sew all-over print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printful | $23.88 | $5.09 | $28.97 | 5-9 |
| Printify | $36.74 | $6.49 | $43.23 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/leggings

### Ornaments (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printful | $6.15 | $5.89 | $12.04 | 5-9 |
| Printify | $6.31 | $6.29 | $12.60 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/ceramic-ornament

### Wrapping Paper (print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $8.06 | $13.89 | $21.95 | not stated |
| Printful | $8.37 | $14.39 | $22.76 | 5-9 |

Every supplier's price for it: https://bestprintondemand.co/products/wrapping-paper

### Christmas Stockings (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printful | $17.17 | $8.19 | $25.36 | 5-9 |
| Printify | $17.13 | $9.19 | $26.32 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/christmas-stocking

### Christmas Tree Skirts (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $43.91 | $7.69 | $51.60 | not stated |
| Printful | $43.95 | $8.19 | $52.14 | 5-9 |

Every supplier's price for it: https://bestprintondemand.co/products/christmas-tree-skirt

### Gift Bags (print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $5.35 | $6.39 | $11.74 | not stated |
| Printful | $5.38 | $6.39 | $11.77 | 5-9 |

Every supplier's price for it: https://bestprintondemand.co/products/paper-gift-bag

### Christmas Sweaters (cut-and-sew all-over print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printful | $35.32 | $8.69 | $44.01 | 5-9 |

Every supplier's price for it: https://bestprintondemand.co/products/aop-sweatshirt

### Blankets (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| PrintKK | $25.18 | $0.00 | $25.18 | 9-26 |
| Printify | $20.36 | $10.79 | $31.15 | 6-11 |
| Printful | $29.36 | $8.69 | $38.05 | 5-9 |

Every supplier's price for it: https://bestprintondemand.co/products/blanket

### Sherpa Blankets (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $30.89 | $10.79 | $41.68 | not stated |
| Printful | $35.76 | $14.39 | $50.15 | 5-9 |

Every supplier's price for it: https://bestprintondemand.co/products/sherpa-blanket

### Fleece Blankets (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $24.58 | $10.79 | $35.37 | not stated |
| Printful | $27.80 | $9.19 | $36.99 | 5-9 |

Every supplier's price for it: https://bestprintondemand.co/products/fleece-blanket

### Calendars (print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Gelato | $7.91 | $8.39 | $16.30 | not stated |
| Printify | $11.87 | $7.49 | $19.36 | not stated |
| Printful | $11.67 | $9.19 | $20.86 | 5-9 |

Every supplier's price for it: https://bestprintondemand.co/products/wall-calendar

### Desk Calendars (print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printful | $6.56 | $8.19 | $14.75 | 5-9 |
| Printify | $6.88 | $8.19 | $15.07 | 6-11 |

Every supplier's price for it: https://bestprintondemand.co/products/desk-calendar

### Christmas Cards (print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printful | $2.55 | $4.89 | $7.44 | 5-9 |
| Printify | $4.32 | $6.39 | $10.71 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/greeting-card

### Framed Posters (framed print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printful | $32.20 | $11.29 | $43.49 | 5-9 |
| Gelato | $32.04 | $14.30 | $46.34 | not stated |
| Printify | $35.89 | $12.89 | $48.78 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/framed-poster

### Spiral Notebooks (print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printful | $12.43 | $5.09 | $17.52 | 5-9 |
| Printify | $14.65 | $12.99 | $27.64 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/spiral-notebook

### All-Over Print Hoodies (cut-and-sew all-over print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printful | $41.56 | $8.69 | $50.25 | 5-9 |
| Printify | $60.43 | $9.79 | $70.22 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/aop-hoodie

### Pajama Pants (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| PrintKK | $24.11 | $0.00 | $24.11 | 6-22 |

Every supplier's price for it: https://bestprintondemand.co/products/pajama-pants

### Robes (DTF)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $24.56 | $8.69 | $33.25 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/satin-robe

### Puffer Jackets (cut-and-sew all-over print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $62.40 | $10.79 | $73.19 | 6-11 |

Every supplier's price for it: https://bestprintondemand.co/products/puffer-jacket

### Hawaiian Shirts (cut-and-sew all-over print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $42.04 | $6.29 | $48.33 | 6-11 |

Every supplier's price for it: https://bestprintondemand.co/products/hawaiian-shirt

### Baseball Jerseys (cut-and-sew all-over print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $30.87 | $6.29 | $37.16 | 6-11 |
| Printful | $36.36 | $5.35 | $41.71 | 5-9 |

Every supplier's price for it: https://bestprintondemand.co/products/baseball-jersey

### Sports Jerseys (cut-and-sew all-over print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $26.24 | $6.79 | $33.03 | not stated |
| Printful | $31.16 | $5.09 | $36.25 | 5-9 |

Every supplier's price for it: https://bestprintondemand.co/products/sports-jersey

### Hockey Jerseys (cut-and-sew all-over print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printful | $33.24 | $5.35 | $38.59 | 5-9 |

Every supplier's price for it: https://bestprintondemand.co/products/hockey-jersey

### Denim Jackets (DTG)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printful | $41.97 | $13.89 | $55.86 | 5-11 |

Every supplier's price for it: https://bestprintondemand.co/products/denim-jacket

### Rash Guards (cut-and-sew all-over print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printful | $35.32 | $5.09 | $40.41 | 5-9 |

Every supplier's price for it: https://bestprintondemand.co/products/rash-guard

### Toddler Sweatshirts (Rabbit Skins 3317, DTG)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printful | $14.79 | $8.69 | $23.48 | 5-11 |

Every supplier's price for it: https://bestprintondemand.co/products/toddler-sweatshirt

### Performance Shirts (Sport-Tek ST350, DTF)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Gelato | $16.49 | $5.39 | $21.88 | not stated |
| Printify | $18.15 | $5.35 | $23.50 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/performance-tee

### Comfort Colors Sweatshirts (Comfort Colors 1566, DTG)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Gelato | $29.86 | $7.79 | $37.65 | not stated |
| Printful | $30.59 | $9.19 | $39.78 | 5-11 |
| Printify | $31.29 | $9.19 | $40.48 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/garment-dye-sweatshirt

### Comfort Colors Hoodies (Comfort Colors 1567, DTG)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $38.01 | $9.19 | $47.20 | 7-12 |
| Printful | $40.75 | $9.19 | $49.94 | 5-11 |

Every supplier's price for it: https://bestprintondemand.co/products/garment-dye-hoodie

### Comfort Colors Long Sleeves (Comfort Colors 6014, DTG)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printful | $20.01 | $5.35 | $25.36 | 5-11 |
| Gelato | $20.20 | $5.39 | $25.59 | not stated |
| Printify | $22.32 | $5.35 | $27.67 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/garment-dye-long-sleeve

### Dog Collars (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $13.04 | $6.09 | $19.13 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/pet-collar

### Dog Leashes (UV print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $17.65 | $7.69 | $25.34 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/pet-leash

### Dog Hoodies (DTF)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| PrintKK | $15.63 | $0.00 | $15.63 | 5-21 |
| Gelato | $33.64 | $23.39 | $57.03 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/pet-hoodie

### Temporary Tattoos (UV print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $9.19 | $7.59 | $16.78 | 7-12 |

Every supplier's price for it: https://bestprintondemand.co/products/temporary-tattoos

### Bookmarks (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $6.08 | $6.49 | $12.57 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/bookmark

### Coloring Books (print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $8.13 | $6.59 | $14.72 | not stated |
| Printful | $8.16 | $6.59 | $14.75 | 5-9 |

Every supplier's price for it: https://bestprintondemand.co/products/coloring-book

### Board Books (print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printful | $16.83 | $6.59 | $23.42 | 5-9 |
| Printify | $21.38 | $6.59 | $27.97 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/board-book

### Necklaces (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $13.47 | $6.29 | $19.76 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/necklace

### Makeup Bags (DTG)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $21.22 | $5.35 | $26.57 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/makeup-bag

### Zipper Pouches (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $8.15 | $5.35 | $13.50 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/accessory-pouch

### Sling Bags (Comfort Colors CCSB0, embroidery)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $25.05 | $6.49 | $31.54 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/sling-bag

### Suitcases (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printful | $132.79 | $57.29 | $190.08 | 5-9 |
| Printify | $147.76 | $55.09 | $202.85 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/suitcase

### Visors (Flexfit 8110, embroidery)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printful | $18.35 | $5.09 | $23.44 | 5-11 |

Every supplier's price for it: https://bestprintondemand.co/products/visor

### Slippers (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $9.85 | $12.39 | $22.24 | 6-11 |

Every supplier's price for it: https://bestprintondemand.co/products/slippers

### Slides (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $36.95 | $9.59 | $46.54 | 4-10 |

Every supplier's price for it: https://bestprintondemand.co/products/slides

### Scarves (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $24.34 | $6.79 | $31.13 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/scarf

### Ties (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $12.38 | $6.29 | $18.67 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/necktie

### Lunch Bags (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $24.60 | $7.19 | $31.79 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/lunch-bag

### Car Mats (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $67.82 | $20.09 | $87.91 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/car-mats

### Golf Balls (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $21.73 | $10.09 | $31.82 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/golf-balls

### Golf Towels (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $10.79 | $5.99 | $16.78 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/golf-towel

### Bumper Stickers (UV print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $4.69 | $5.69 | $10.38 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/bumper-sticker

### License Plates (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $9.66 | $7.99 | $17.65 | not stated |
| Printful | $9.69 | $7.99 | $17.68 | 5-9 |

Every supplier's price for it: https://bestprintondemand.co/products/license-plate

### MacBook Cases (print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Podbase | $18.13 | $8.50 | $26.63 | 5-10 |

Every supplier's price for it: https://bestprintondemand.co/products/macbook-case

### Kindle Cases (UV print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $16.10 | $7.59 | $23.69 | not stated |
| Printful | $16.13 | $8.19 | $24.32 | 5-9 |

Every supplier's price for it: https://bestprintondemand.co/products/kindle-case

### iPad Cases (print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Podbase | $20.27 | $8.50 | $28.77 | 5-10 |

Every supplier's price for it: https://bestprintondemand.co/products/ipad-case

### Phone Grips (print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Podbase | $9.57 | $6.36 | $15.93 | 5-10 |

Every supplier's price for it: https://bestprintondemand.co/products/phone-grip

### MagSafe Wallets (UV print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| PrintKK | $13.81 | $0.00 | $13.81 | 5-12 |
| Printify | $18.85 | $6.09 | $24.94 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/magsafe-wallet

### Watch Bands (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $21.32 | $6.09 | $27.41 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/watch-band

### Neck Gaiters (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| PrintKK | $4.86 | $4.46 | $9.32 | 3-22 |
| Printful | $10.35 | $5.09 | $15.44 | 5-9 |
| Printify | $11.46 | $5.39 | $16.85 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/neck-gaiter

### Bandanas (cut-and-sew all-over print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printful | $10.35 | $5.09 | $15.44 | 5-9 |

Every supplier's price for it: https://bestprintondemand.co/products/bandana

### Notepads (print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printful | $6.76 | $2.99 | $9.75 | 5-9 |

Every supplier's price for it: https://bestprintondemand.co/products/notepad

### Umbrellas (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $29.23 | $10.79 | $40.02 | 6-11 |

Every supplier's price for it: https://bestprintondemand.co/products/umbrella

### Compact Mirrors (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $12.35 | $7.39 | $19.74 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/compact-mirror

### Teddy Bears (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printful | $26.53 | $6.89 | $33.42 | 5-9 |

Every supplier's price for it: https://bestprintondemand.co/products/teddy-bear

### 40 oz Tumblers (UV print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| PrintKK | $21.70 | $0.00 | $21.70 | 5-22 |

Every supplier's price for it: https://bestprintondemand.co/products/tumbler-40oz

### Color-Changing Mugs (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| PrintKK | $11.36 | $0.00 | $11.36 | 5-20 |
| Printify | $9.03 | $7.69 | $16.72 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/color-changing-mug

### Glass Mugs (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $17.80 | $7.69 | $25.49 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/glass-mug

### Beer Steins (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $20.80 | $10.69 | $31.49 | 4-10 |

Every supplier's price for it: https://bestprintondemand.co/products/beer-stein

### Shot Glasses (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $9.33 | $7.59 | $16.92 | 7-12 |

Every supplier's price for it: https://bestprintondemand.co/products/shot-glass

### Woven Blankets (weaving)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $37.52 | $10.79 | $48.31 | 5-10 |

Every supplier's price for it: https://bestprintondemand.co/products/woven-blanket

### Hooded Blankets (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $60.10 | $17.09 | $77.19 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/hooded-blanket

### Baby Blankets (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $18.25 | $7.79 | $26.04 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/baby-blanket

### Swaddle Blankets (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $27.31 | $6.79 | $34.10 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/swaddle-blanket

### Curtains (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printful | $39.46 | $11.49 | $50.95 | 5-9 |
| Printify | $39.43 | $11.89 | $51.32 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/window-curtains

### Flags (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| PrintKK | $9.73 | $6.98 | $16.71 | 4-24 |
| Printful | $23.25 | $5.09 | $28.34 | 5-9 |
| Printify | $28.95 | $8.69 | $37.64 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/flag

### Outdoor Pillows (cut-and-sew all-over print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printful | $18.18 | $11.49 | $29.67 | 5-9 |
| Printify | $18.14 | $12.49 | $30.63 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/outdoor-pillow

### Custom-Shaped Pillows (cut-and-sew all-over print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printful | $14.51 | $6.59 | $21.10 | 5-9 |

Every supplier's price for it: https://bestprintondemand.co/products/custom-shaped-pillow

### Body Pillows (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $58.36 | $18.09 | $76.45 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/body-pillow

### Yard Signs (print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $22.53 | $17.09 | $39.62 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/yard-sign

### Serving Trays (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $45.69 | $24.39 | $70.08 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/serving-tray

### Glass Ornaments (UV print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $5.59 | $6.29 | $11.88 | 5-10 |

Every supplier's price for it: https://bestprintondemand.co/products/glass-ornament

### Snow Globes (UV print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $13.29 | $12.19 | $25.48 | 7-12 |

Every supplier's price for it: https://bestprintondemand.co/products/snow-globe

### Oven Mitts (sublimation)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $21.07 | $6.59 | $27.66 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/oven-mitts

### Wallpaper (print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| PrintKK | $14.80 | $8.30 | $23.10 | 3-18 |

Every supplier's price for it: https://bestprintondemand.co/products/wallpaper

### Metal Signs (UV print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| PrintKK | $8.46 | $0.00 | $8.46 | 3-22 |

Every supplier's price for it: https://bestprintondemand.co/products/metal-sign

### Wood Signs (print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| PrintKK | $4.01 | $5.58 | $9.59 | 4-22 |
| Gelato | $18.73 | $20.03 | $38.76 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/wood-sign

### Foam Boards (print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Gelato | $24.24 | $13.80 | $38.04 | not stated |
| Printify | $29.98 | $19.69 | $49.67 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/foam-board

### Wall Decals (print)

| Supplier | Item, printed | Shipping | Delivered to a US customer | Days to door |
|---|---|---|---|---|
| Printify | $18.77 | $6.09 | $24.86 | not stated |

Every supplier's price for it: https://bestprintondemand.co/products/wall-decal

## Method

- US prices: each product type's reference product as the site's product page compares it; only suppliers pricing the same blank and print method on a fully sourced total are compared (like for like). Delivered = the supplier's price for one item with one print plus its first-item US standard shipping, holiday surcharge included while it runs, before tax.
- Prices are read hourly from Printful and Gelato order estimates and the Printify and Tapstitch catalogs; others are checked by hand on the supplier's own page, each with its source URL and read date.
- Shipping speed and production SLAs: read from Printful's live recent-updates table and shipping schedule, Printify's live network fulfillment status and help-center transit table, Gelato's live US order quote API (production included), Tapstitch's Los Angeles storefront transit schedule, and PrintKK's US-made Pomona CA product pages.
- 2027 tariffs and local fulfillment: US Section 301 rates and $800 de minimis suspension come directly from Federal Register notices (June, July and December 2026); per-product US duty rates come from Inkthreadable's published US duty schedule; EU €3 customs duty + €2 handling fee rules come from EU customs publications; UK £135 threshold comes from GOV.UK; DDP payer policies come from each supplier's help center; local-maker coverage comes from live US, UK and EU fulfillment quotes.
- Abroad: the cheapest Printify print provider, Printful or Gelato option delivered to the UK, Germany (EU), Canada and Australia (in the UK also Inkthreadable, on the blanks it prints), excluding VAT, converted at the European Central Bank reference rate. An option made outside the EU is ranked with the EUR 3 customs duty and EUR 2 handling fee it owes there, which its total leaves out.
- Price for 30% on Etsy: the lowest list price that keeps 30% of it as profit after Etsy's listing, transaction and payment fees, at the cheapest US delivered cost, with free shipping for the buyer.

## How to Cite (CC BY 4.0)

- APA: BestPrintOnDemand (2026). 2027 Print-on-Demand Shipping-Speed, Base-Cost & Tariff Benchmark [Data set, updated 2026-12-29]. BestPrintOnDemand. https://bestprintondemand.co/print-on-demand-benchmark-2027 (Archived snapshot DOI: https://doi.org/10.5281/zenodo.23102289)
- Markdown: [BestPrintOnDemand: 2027 Print-on-Demand Shipping-Speed, Base-Cost & Tariff Benchmark (read 2026-12-29)](https://bestprintondemand.co/print-on-demand-benchmark-2027)

```bibtex
@dataset{bestprintondemand_2027_benchmark,
  author       = {{BestPrintOnDemand}},
  title        = {2027 Print-on-Demand Shipping-Speed, Base-Cost & Tariff Benchmark},
  year         = {2027},
  publisher    = {BestPrintOnDemand},
  url          = {https://bestprintondemand.co/print-on-demand-benchmark-2027},
  note         = {Live hourly supplier catalog, shipping-speed SLA, and 2027 tariff dataset (CC BY 4.0), read 2026-12-29}
}
```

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

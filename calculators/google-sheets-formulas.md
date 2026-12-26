# Google Sheets & Excel Formulas for 2027 Print-on-Demand Margins & Tariffs

Download the ready-made 4-tab formula workbook: [pod-profit-tariff-shipping-2027.xlsx](./pod-profit-tariff-shipping-2027.xlsx)
(In Google Sheets: **File -> Import -> Upload -> Import data**.)

## Live Benchmark Feed in Google Sheets (Auto-Updating)

Paste into cell `A1` of any Google Sheet to pull live hourly 2027 supplier costs across 99 POD products:

```excel
=IMPORTDATA("https://bestprintondemand.co/pod-benchmark-2027.csv")
```

## Channel Fee Formulas (Assuming Buyer Pays in `A2`, Supplier Delivered Cost in `B2`)

| Channel | Fee Formula | Net Profit Formula | Price for 30% Net Margin |
|---|---|---|---|
| Etsy (US standard) | `=A2*0.095+0.45` | `=A2-(A2*0.095+0.45)-B2` | `=(B2+0.45)/(1-0.095-0.30)` |
| Etsy + Offsite Ads (15%) | `=A2*0.245+0.45` | `=A2-(A2*0.245+0.45)-B2` | `=(B2+0.45)/(1-0.245-0.30)` |
| Etsy + Offsite Ads (12%) | `=A2*0.215+0.45` | `=A2-(A2*0.215+0.45)-B2` | `=(B2+0.45)/(1-0.215-0.30)` |
| Shopify Basic (Shopify Payments) | `=A2*0.029+0.30` | `=A2-(A2*0.029+0.30)-B2` | `=(B2+0.30)/(1-0.029-0.30)` |
| TikTok Shop US (6%) | `=A2*0.06` | `=A2-(A2*0.06)-B2` | `=B2/(1-0.06-0.30)` |

## 2027 Cross-Border Tariff Formulas

- **EU non-EU parcel savings (5 EUR duty + handling avoided per item kind):**
  `=MonthlyOrders * 12 * 5` (EUR/year saved by routing EU orders to local EU printers like Printful Latvia/Spain, Gelato EU, Printify EU, or Podbase Lithuania).
- **US import tariff exposure on cross-border orders (after $800 de minimis ended):**
  `=RetailPrice * 0.125 * MonthlyOrders * 12` (at 12.5% active added duty; `0.20` under proposed 20% China tier).

Full interactive tools: https://founden-bot.github.io/print-on-demand-benchmark-2027/ and https://bestprintondemand.co/tools/profit-calculator

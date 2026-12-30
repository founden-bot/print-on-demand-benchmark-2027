# Print-on-demand costs in Google Sheets and Excel

[Download the workbook with supplier comparisons](./pod-profit-tariff-shipping-2027.xlsx) or [get the latest copy from BestPrintOnDemand](https://bestprintondemand.co/downloads/pod-profit-tariff-shipping-2027.xlsx). In Google Sheets choose **File → Import → Upload**.

## Refresh supplier prices

Put this in A1 on a separate sheet. Google Sheets controls how often it fetches the latest prices.

```excel
=IMPORTDATA("https://bestprintondemand.co/pod-benchmark-2027.csv")
```

Check the product, print size, destination, delivery cost and supplier connection for your store before using a price. The downloaded workbook holds a snapshot.

## One US order

Enter what the buyer pays for the item and shipping in A2, before tax. Put printing and shipping to the buyer in B2. Copy one fee formula into C2. These examples assume a US seller, one item per order and USD.

| Sales channel | Estimated fee in C2 |
|---|---|
| Etsy standard | `=ROUND(A2*9.5%+0.45,2)` |
| Etsy with a 15% Offsite Ads fee | `=ROUND(A2*9.5%+0.45,2)+MIN(100,ROUND(A2*15%,2))` |
| Etsy with a 12% Offsite Ads fee | `=ROUND(A2*9.5%+0.45,2)+MIN(100,ROUND(A2*12%,2))` |
| Shopify Basic with Shopify Payments | `=ROUND(A2*2.9%+0.30,2)` |
| TikTok Shop at 6% | `=ROUND(A2*6%,2)` |
| Amazon Seller, apparel | `=MAX(0.30,ROUND(A2*IF(A2<=15,5%,IF(A2<=20,10%,17%)),2))` |
| Amazon Seller, Home and Kitchen | `=MAX(0.30,ROUND(A2*15%,2))` |

- In D2, `=ROUND(A2-B2-C2,2)` gives what you keep before plan fees, returns, taxes and other advertising.
- In E2, `=IF(A2>0,D2/A2,"")` gives that amount as a share of the sale. Format E2 as a percentage.
- To test a 30% target, use `=IF(A2>0,D2>=A2*30%,"")`. Check the fee again when you change the price. Amazon’s apparel rate applies to the whole sale.
- Enter expected monthly orders in F2 and your monthly subscription cost in G2. Use `=D2*F2-G2` for the monthly amount after that bill. For annual billing, total the expected orders across all 12 months and subtract the annual fee once.

## Compare delivery routes

For the same item and destination, put the local printer’s delivered cost in A5 and the overseas printer’s delivered cost in B5, in the same currency. Include shipping, import charges, handling and any tax you cannot reclaim in each quote. Avoid counting charges already included in a delivered price twice. Put expected orders in C5.

`=ROUND((B5-A5)*C5,2)` gives the savings from printing locally. A negative result means the overseas quote costs less.

[Compare US supplier prices](https://founden-bot.github.io/print-on-demand-benchmark-2027/) · [Check delivery costs by country](https://bestprintondemand.co/tools/shipping-calculator)

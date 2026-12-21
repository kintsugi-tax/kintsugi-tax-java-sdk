# VatReturnSummary

Totals across the whole VAT return.


## Fields

| Field                                                 | Type                                                  | Required                                              | Description                                           | Example                                               |
| ----------------------------------------------------- | ----------------------------------------------------- | ----------------------------------------------------- | ----------------------------------------------------- | ----------------------------------------------------- |
| `totalOutputVat`                                      | *String*                                              | :heavy_check_mark:                                    | VAT charged on sales.                                 | 10.00                                                 |
| `totalInputVat`                                       | *String*                                              | :heavy_check_mark:                                    | VAT recoverable on purchases.                         | 10.00                                                 |
| `netVatPayable`                                       | *String*                                              | :heavy_check_mark:                                    | Output VAT minus input VAT. Negative is a refund due. | 10.00                                                 |
| `totalSalesExVat`                                     | *String*                                              | :heavy_check_mark:                                    | Sales excluding VAT.                                  | 10.00                                                 |
| `totalPurchasesExVat`                                 | *String*                                              | :heavy_check_mark:                                    | Purchases excluding VAT.                              | 10.00                                                 |
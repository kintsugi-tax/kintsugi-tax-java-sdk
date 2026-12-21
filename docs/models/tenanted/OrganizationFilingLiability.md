# OrganizationFilingLiability

Tax liability across an organization's counted returns in one currency.


## Fields

| Field                                                                           | Type                                                                            | Required                                                                        | Description                                                                     | Example                                                                         |
| ------------------------------------------------------------------------------- | ------------------------------------------------------------------------------- | ------------------------------------------------------------------------------- | ------------------------------------------------------------------------------- | ------------------------------------------------------------------------------- |
| `currency`                                                                      | [Optional\<PublicCurrencyEnum>](../../models/components/PublicCurrencyEnum.md)  | :heavy_check_mark:                                                              | ISO-4217 currency of the amount, or null for returns that have no currency yet. | USD                                                                             |
| `amount`                                                                        | *String*                                                                        | :heavy_check_mark:                                                              | Sum of the tax liability in this currency.                                      | 10.00                                                                           |
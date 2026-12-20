# RelatedTransactions

The set of transactions related to a requested transaction.


## Fields

| Field                                                                      | Type                                                                       | Required                                                                   | Description                                                                |
| -------------------------------------------------------------------------- | -------------------------------------------------------------------------- | -------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| `items`                                                                    | List\<[RelatedTransaction](../../models/components/RelatedTransaction.md)> | :heavy_minus_sign:                                                         | Transactions related to the requested one; empty when there are none.      |
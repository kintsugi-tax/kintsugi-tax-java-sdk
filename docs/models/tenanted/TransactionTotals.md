# TransactionTotals

Transaction counts summed across a nexus's measurement windows.


## Fields

| Field                                            | Type                                             | Required                                         | Description                                      |
| ------------------------------------------------ | ------------------------------------------------ | ------------------------------------------------ | ------------------------------------------------ |
| `total`                                          | *long*                                           | :heavy_check_mark:                               | Transactions in the summed windows.              |
| `included`                                       | *long*                                           | :heavy_check_mark:                               | Of those, the ones counted toward the threshold. |
| `exempted`                                       | *long*                                           | :heavy_check_mark:                               | Of those, the ones exempted from the threshold.  |
| `marketplace`                                    | *long*                                           | :heavy_check_mark:                               | Of those, the ones facilitated by a marketplace. |
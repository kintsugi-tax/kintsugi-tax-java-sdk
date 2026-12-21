# TransactionCustomerWrite

Buyer details to attach when creating or updating a transaction.


## Fields

| Field                                                                                       | Type                                                                                        | Required                                                                                    | Description                                                                                 |
| ------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- |
| `externalId`                                                                                | *JsonNullable\<String>*                                                                     | :heavy_minus_sign:                                                                          | Your stable identifier for the customer. Omit or send `null` when the transaction has none. |
| `name`                                                                                      | *JsonNullable\<String>*                                                                     | :heavy_minus_sign:                                                                          | Customer name.                                                                              |
| `email`                                                                                     | *JsonNullable\<String>*                                                                     | :heavy_minus_sign:                                                                          | Customer email.                                                                             |
| `companyName`                                                                               | *JsonNullable\<String>*                                                                     | :heavy_minus_sign:                                                                          | Customer company name.                                                                      |
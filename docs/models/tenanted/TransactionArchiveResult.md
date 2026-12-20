# TransactionArchiveResult

Confirmation that a transaction was archived.


## Fields

| Field                                                     | Type                                                      | Required                                                  | Description                                               |
| --------------------------------------------------------- | --------------------------------------------------------- | --------------------------------------------------------- | --------------------------------------------------------- |
| `id`                                                      | *String*                                                  | :heavy_check_mark:                                        | Id of the transaction that was archived.                  |
| `archived`                                                | *Optional\<Boolean>*                                      | :heavy_minus_sign:                                        | Always `true`. Archiving is one-way and cannot be undone. |
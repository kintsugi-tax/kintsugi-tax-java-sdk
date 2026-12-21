# ImportIngestRequest

Body to start importing the validated rows.


## Fields

| Field                                                                                                         | Type                                                                                                          | Required                                                                                                      | Description                                                                                                   |
| ------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| `submitMode`                                                                                                  | [Submitmode](../../models/components/Submitmode.md)                                                           | :heavy_check_mark:                                                                                            | ALL requires every row to have passed validation. VALID_ONLY imports the rows that passed and skips the rest. |
| `idempotencyKey`                                                                                              | *String*                                                                                                      | :heavy_check_mark:                                                                                            | Caller-supplied key so a retried import request does not queue twice.                                         |
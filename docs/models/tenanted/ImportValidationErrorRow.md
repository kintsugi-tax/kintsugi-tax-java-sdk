# ImportValidationErrorRow

One CSV row that failed validation, with its raw values and why.


## Fields

| Field                                                                                  | Type                                                                                   | Required                                                                               | Description                                                                            |
| -------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| `rowNumber`                                                                            | *long*                                                                                 | :heavy_check_mark:                                                                     | 0-based row number in the uploaded file, excluding the header.                         |
| `row`                                                                                  | Map\<String, *String*>                                                                 | :heavy_check_mark:                                                                     | Raw, untransformed column values from the row, keyed by CSV header.                    |
| `errors`                                                                               | List\<[ImportRowValidationError](../../models/components/ImportRowValidationError.md)> | :heavy_check_mark:                                                                     | Field-level validation failures for this row.                                          |
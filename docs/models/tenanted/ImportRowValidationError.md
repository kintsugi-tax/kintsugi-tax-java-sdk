# ImportRowValidationError

One field-level validation failure on a previewed row.


## Fields

| Field                                          | Type                                           | Required                                       | Description                                    |
| ---------------------------------------------- | ---------------------------------------------- | ---------------------------------------------- | ---------------------------------------------- |
| `field`                                        | *String*                                       | :heavy_check_mark:                             | Name of the CSV column that failed validation. |
| `message`                                      | *String*                                       | :heavy_check_mark:                             | Human-readable reason the value failed.        |
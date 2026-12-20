# OrganizationDetailsTaxId

A tax identification number registered for the organization.


## Fields

| Field                                                        | Type                                                         | Required                                                     | Description                                                  | Example                                                      |
| ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ |
| `taxId`                                                      | *String*                                                     | :heavy_check_mark:                                           | Tax identification number.                                   | 12-3456789                                                   |
| `stateCode`                                                  | *String*                                                     | :heavy_check_mark:                                           | State or province code, or FD for federal jurisdictions.     | CA                                                           |
| `countryCode`                                                | *String*                                                     | :heavy_check_mark:                                           | ISO 3166-1 alpha-2 country code, such as `US`, `CA` or `GB`. | US                                                           |
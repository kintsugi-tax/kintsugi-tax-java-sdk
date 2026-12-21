# AddressUpdate

Business or mailing address. Omitted fields are unchanged; sent fields are written.

Null clears only fields documented as nullable; null on any other field is a 422.


## Fields

| Field                                                        | Type                                                         | Required                                                     | Description                                                  | Example                                                      |
| ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ |
| `address1`                                                   | *Optional\<String>*                                          | :heavy_minus_sign:                                           | First address line.                                          | 123 Main St                                                  |
| `address2`                                                   | *JsonNullable\<String>*                                      | :heavy_minus_sign:                                           | Second address line. Send null to clear it.                  | Suite 100                                                    |
| `city`                                                       | *Optional\<String>*                                          | :heavy_minus_sign:                                           | City or locality.                                            | San Francisco                                                |
| `state`                                                      | *Optional\<String>*                                          | :heavy_minus_sign:                                           | State or province code.                                      | CA                                                           |
| `postalCode`                                                 | *Optional\<String>*                                          | :heavy_minus_sign:                                           | Postal or ZIP code.                                          | 94105                                                        |
| `countryCode`                                                | *Optional\<String>*                                          | :heavy_minus_sign:                                           | ISO 3166-1 alpha-2 country code, such as `US`, `CA` or `GB`. | US                                                           |
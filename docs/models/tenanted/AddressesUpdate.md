# AddressesUpdate

Any subset of company / business / mailing addresses.


## Fields

| Field                                                                                  | Type                                                                                   | Required                                                                               | Description                                                                            |
| -------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| `company`                                                                              | [JsonNullable\<CompanyAddressUpdate>](../../models/components/CompanyAddressUpdate.md) | :heavy_minus_sign:                                                                     | Legal / company address. Absent means no change.                                       |
| `business`                                                                             | [JsonNullable\<AddressUpdate>](../../models/components/AddressUpdate.md)               | :heavy_minus_sign:                                                                     | Primary business address. Absent means no change.                                      |
| `mailing`                                                                              | [JsonNullable\<AddressUpdate>](../../models/components/AddressUpdate.md)               | :heavy_minus_sign:                                                                     | Mailing address. Absent means no change.                                               |
# OrganizationDetailsPatch

Partial update. Omitted sections and fields are unchanged. Unknown fields rejected.


## Fields

| Field                                                                                    | Type                                                                                     | Required                                                                                 | Description                                                                              |
| ---------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| `businessDetails`                                                                        | [JsonNullable\<BusinessDetailsUpdate>](../../models/components/BusinessDetailsUpdate.md) | :heavy_minus_sign:                                                                       | Identity and non-address business fields. Absent means no change.                        |
| `addresses`                                                                              | [JsonNullable\<AddressesUpdate>](../../models/components/AddressesUpdate.md)             | :heavy_minus_sign:                                                                       | Company, business, and/or mailing addresses. Absent means no change.                     |
| `contact`                                                                                | [JsonNullable\<ContactUpdate>](../../models/components/ContactUpdate.md)                 | :heavy_minus_sign:                                                                       | Primary business contact (no SSN or driver's license). Absent means no change.           |
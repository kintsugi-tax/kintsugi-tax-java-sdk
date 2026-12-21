# VatReturnSection

A group of boxes on the VAT return form.


## Fields

| Field                                                                                           | Type                                                                                            | Required                                                                                        | Description                                                                                     |
| ----------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| `sectionLabel`                                                                                  | *String*                                                                                        | :heavy_check_mark:                                                                              | Label of the section.                                                                           |
| `boxes`                                                                                         | List\<[VatReturnBox](../../models/components/VatReturnBox.md)>                                  | :heavy_check_mark:                                                                              | Boxes in this section.                                                                          |
| `note`                                                                                          | *JsonNullable\<String>*                                                                         | :heavy_minus_sign:                                                                              | Instruction for filing this section in the government portal. Null when the section needs none. |
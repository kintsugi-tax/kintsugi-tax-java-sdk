# ProductCategory

A top-level tax category and the subcategories valid under it.


## Fields

| Field                                                                             | Type                                                                              | Required                                                                          | Description                                                                       |
| --------------------------------------------------------------------------------- | --------------------------------------------------------------------------------- | --------------------------------------------------------------------------------- | --------------------------------------------------------------------------------- |
| `publicProductCategoryEnum`                                                       | [PublicProductCategoryEnum](../../models/components/PublicProductCategoryEnum.md) | :heavy_check_mark:                                                                | Top-level tax category for a product.                                             |
| `subcategories`                                                                   | List\<[ProductSubcategory](../../models/components/ProductSubcategory.md)>        | :heavy_check_mark:                                                                | Subcategories valid under this category. Never empty.                             |
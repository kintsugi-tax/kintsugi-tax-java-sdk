# Products

## Overview

### Available Operations

* [getProductsV1ProductsGet](#getproductsv1productsget) - Get products
* [createProductV1ProductsPost](#createproductv1productspost) - Create product
* [getProductCategoriesV1ProductsCategoriesGet](#getproductcategoriesv1productscategoriesget) - Get product categories
* [getById](#getbyid) - Get product by id
* [update](#update) - Update product

## getProductsV1ProductsGet

Retrieve a paginated list of products based on filters and search query.

### Example Usage

<!-- UsageSnippet language="java" operationID="get_products_v1_products_get" method="get" path="/v1/products" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.errors.BackendSrcProductsSchemasResponsesValidationErrorResponse;
import com.kintsugi.taxplatform.models.errors.ErrorResponse;
import com.kintsugi.taxplatform.models.operations.GetProductsV1ProductsGetRequest;
import com.kintsugi.taxplatform.models.operations.GetProductsV1ProductsGetResponse;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorResponse, BackendSrcProductsSchemasResponsesValidationErrorResponse, Exception {

        SDK sdk = SDK.builder()
                .apiKeyHeader(System.getenv().getOrDefault("API_KEY_HEADER", ""))
            .build();

        GetProductsV1ProductsGetRequest req = GetProductsV1ProductsGetRequest.builder()
                .xOrganizationId("org_12345")
                .build();

        GetProductsV1ProductsGetResponse res = sdk.products().getProductsV1ProductsGet()
                .request(req)
                .call();

        if (res.pageProductRead().isPresent()) {
            System.out.println(res.pageProductRead().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                     | Type                                                                                          | Required                                                                                      | Description                                                                                   |
| --------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `request`                                                                                     | [GetProductsV1ProductsGetRequest](../../models/operations/GetProductsV1ProductsGetRequest.md) | :heavy_check_mark:                                                                            | The request object to use for the request.                                                    |

### Response

**[GetProductsV1ProductsGetResponse](../../models/operations/GetProductsV1ProductsGetResponse.md)**

### Errors

| Error Type                                                              | Status Code                                                             | Content Type                                                            |
| ----------------------------------------------------------------------- | ----------------------------------------------------------------------- | ----------------------------------------------------------------------- |
| models/errors/ErrorResponse                                             | 401, 404                                                                | application/json                                                        |
| models/errors/BackendSrcProductsSchemasResponsesValidationErrorResponse | 422                                                                     | application/json                                                        |
| models/errors/ErrorResponse                                             | 500                                                                     | application/json                                                        |
| models/errors/APIException                                              | 4XX, 5XX                                                                | \*/\*                                                                   |

## createProductV1ProductsPost

The Create Product API allows users to manually create a new product
    in the system. This includes specifying product details such as category,
    subcategory, and tax exemption status, etc. You can
    retrieve supported categories and subcategories from the
    [GET /products/categories endpoint](/reference/api/products/get-product-categories),
    or browse the full catalog with descriptions and examples in the
    [Product Categories guide](/docs/guides/product-categories).

    Idempotent on ``(organization_id, external_id, source)`` for connectionless
    creates (CP-4726): a re-POST of an existing identity returns ``200``. A live
    match is unchanged; a previously deleted match is revived (status returns to
    ``PENDING``). Use PUT to update fields.

### Example Usage

<!-- UsageSnippet language="java" operationID="create_product_v1_products_post" method="post" path="/v1/products" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.components.*;
import com.kintsugi.taxplatform.models.errors.BackendSrcProductsSchemasResponsesValidationErrorResponse;
import com.kintsugi.taxplatform.models.errors.ErrorResponse;
import com.kintsugi.taxplatform.models.operations.CreateProductV1ProductsPostResponse;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorResponse, BackendSrcProductsSchemasResponsesValidationErrorResponse, Exception {

        SDK sdk = SDK.builder()
                .apiKeyHeader(System.getenv().getOrDefault("API_KEY_HEADER", ""))
            .build();

        CreateProductV1ProductsPostResponse res = sdk.products().createProductV1ProductsPost()
                .xOrganizationId("org_12345")
                .productCreateManual(ProductCreateManual.builder()
                    .externalId("prod_001")
                    .name("T-shirts")
                    .productCategory(PublicProductCategoryEnum.PHYSICAL)
                    .productSubcategory("General Clothing")
                    .taxExempt(false)
                    .description("Common items of everyday wearing apparel designed for human use, covering a wide variety of non-specialized garments.")
                    .status(ProductStatusEnum.APPROVED)
                    .source(SourceEnum.BIGCOMMERCE)
                    .build())
                .call();

        if (res.productRead().isPresent()) {
            System.out.println(res.productRead().get());
        }
    }
}
```

### Parameters

| Parameter                                                             | Type                                                                  | Required                                                              | Description                                                           | Example                                                               |
| --------------------------------------------------------------------- | --------------------------------------------------------------------- | --------------------------------------------------------------------- | --------------------------------------------------------------------- | --------------------------------------------------------------------- |
| `xOrganizationId`                                                     | *Optional\<String>*                                                   | :heavy_check_mark:                                                    | The unique identifier for the organization making the request         | org_12345                                                             |
| `productCreateManual`                                                 | [ProductCreateManual](../../models/components/ProductCreateManual.md) | :heavy_check_mark:                                                    | N/A                                                                   |                                                                       |

### Response

**[CreateProductV1ProductsPostResponse](../../models/operations/CreateProductV1ProductsPostResponse.md)**

### Errors

| Error Type                                                              | Status Code                                                             | Content Type                                                            |
| ----------------------------------------------------------------------- | ----------------------------------------------------------------------- | ----------------------------------------------------------------------- |
| models/errors/ErrorResponse                                             | 401                                                                     | application/json                                                        |
| models/errors/BackendSrcProductsSchemasResponsesValidationErrorResponse | 422                                                                     | application/json                                                        |
| models/errors/ErrorResponse                                             | 500                                                                     | application/json                                                        |
| models/errors/APIException                                              | 4XX, 5XX                                                                | \*/\*                                                                   |

## getProductCategoriesV1ProductsCategoriesGet

The Get Product Categories API retrieves all
    product categories.  This endpoint helps users understand and select the
    appropriate categories for their products.

### Example Usage

<!-- UsageSnippet language="java" operationID="get_product_categories_v1_products_categories_get" method="get" path="/v1/products/categories" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.errors.BackendSrcProductsSchemasResponsesValidationErrorResponse;
import com.kintsugi.taxplatform.models.errors.ErrorResponse;
import com.kintsugi.taxplatform.models.operations.GetProductCategoriesV1ProductsCategoriesGetResponse;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorResponse, BackendSrcProductsSchemasResponsesValidationErrorResponse, Exception {

        SDK sdk = SDK.builder()
                .apiKeyHeader(System.getenv().getOrDefault("API_KEY_HEADER", ""))
            .build();

        GetProductCategoriesV1ProductsCategoriesGetResponse res = sdk.products().getProductCategoriesV1ProductsCategoriesGet()
                .xOrganizationId("org_12345")
                .call();

        if (res.responseGetProductCategoriesV1ProductsCategoriesGet().isPresent()) {
            System.out.println(res.responseGetProductCategoriesV1ProductsCategoriesGet().get());
        }
    }
}
```

### Parameters

| Parameter                                                     | Type                                                          | Required                                                      | Description                                                   | Example                                                       |
| ------------------------------------------------------------- | ------------------------------------------------------------- | ------------------------------------------------------------- | ------------------------------------------------------------- | ------------------------------------------------------------- |
| `xOrganizationId`                                             | *Optional\<String>*                                           | :heavy_check_mark:                                            | The unique identifier for the organization making the request | org_12345                                                     |

### Response

**[GetProductCategoriesV1ProductsCategoriesGetResponse](../../models/operations/GetProductCategoriesV1ProductsCategoriesGetResponse.md)**

### Errors

| Error Type                                                              | Status Code                                                             | Content Type                                                            |
| ----------------------------------------------------------------------- | ----------------------------------------------------------------------- | ----------------------------------------------------------------------- |
| models/errors/ErrorResponse                                             | 401                                                                     | application/json                                                        |
| models/errors/BackendSrcProductsSchemasResponsesValidationErrorResponse | 422                                                                     | application/json                                                        |
| models/errors/ErrorResponse                                             | 500                                                                     | application/json                                                        |
| models/errors/APIException                                              | 4XX, 5XX                                                                | \*/\*                                                                   |

## getById

The Get Product By ID API retrieves detailed information about
    a single product by its unique ID. This API helps in viewing the specific details
    of a product, including its attributes, status, and categorization.

### Example Usage

<!-- UsageSnippet language="java" operationID="get_product_by_id_v1_products__product_id__get" method="get" path="/v1/products/{product_id}" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.errors.BackendSrcProductsSchemasResponsesValidationErrorResponse;
import com.kintsugi.taxplatform.models.errors.ErrorResponse;
import com.kintsugi.taxplatform.models.operations.GetProductByIdV1ProductsProductIdGetResponse;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorResponse, BackendSrcProductsSchemasResponsesValidationErrorResponse, Exception {

        SDK sdk = SDK.builder()
                .apiKeyHeader(System.getenv().getOrDefault("API_KEY_HEADER", ""))
            .build();

        GetProductByIdV1ProductsProductIdGetResponse res = sdk.products().getById()
                .productId("<id>")
                .xOrganizationId("org_12345")
                .call();

        if (res.productRead().isPresent()) {
            System.out.println(res.productRead().get());
        }
    }
}
```

### Parameters

| Parameter                                                     | Type                                                          | Required                                                      | Description                                                   | Example                                                       |
| ------------------------------------------------------------- | ------------------------------------------------------------- | ------------------------------------------------------------- | ------------------------------------------------------------- | ------------------------------------------------------------- |
| `productId`                                                   | *String*                                                      | :heavy_check_mark:                                            | The unique identifier for the product you want to retrieve.   |                                                               |
| `xOrganizationId`                                             | *Optional\<String>*                                           | :heavy_check_mark:                                            | The unique identifier for the organization making the request | org_12345                                                     |

### Response

**[GetProductByIdV1ProductsProductIdGetResponse](../../models/operations/GetProductByIdV1ProductsProductIdGetResponse.md)**

### Errors

| Error Type                                                              | Status Code                                                             | Content Type                                                            |
| ----------------------------------------------------------------------- | ----------------------------------------------------------------------- | ----------------------------------------------------------------------- |
| models/errors/ErrorResponse                                             | 401                                                                     | application/json                                                        |
| models/errors/BackendSrcProductsSchemasResponsesValidationErrorResponse | 422                                                                     | application/json                                                        |
| models/errors/ErrorResponse                                             | 500                                                                     | application/json                                                        |
| models/errors/APIException                                              | 4XX, 5XX                                                                | \*/\*                                                                   |

## update

The Update Product API allows users to modify the details of
    an existing product identified by its unique product_id. You can
    retrieve supported categories and subcategories from the
    [GET /products/categories endpoint](/reference/api/products/get-product-categories),
    or browse the full catalog with descriptions and examples in the
    [Product Categories guide](/docs/guides/product-categories)

### Example Usage

<!-- UsageSnippet language="java" operationID="update_product_v1_products__product_id__put" method="put" path="/v1/products/{product_id}" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.components.ProductStatusEnum;
import com.kintsugi.taxplatform.models.components.ProductUpdateV2;
import com.kintsugi.taxplatform.models.errors.BackendSrcProductsSchemasResponsesValidationErrorResponse;
import com.kintsugi.taxplatform.models.errors.ErrorResponse;
import com.kintsugi.taxplatform.models.operations.Product;
import com.kintsugi.taxplatform.models.operations.UpdateProductV1ProductsProductIdPutResponse;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorResponse, BackendSrcProductsSchemasResponsesValidationErrorResponse, Exception {

        SDK sdk = SDK.builder()
                .apiKeyHeader(System.getenv().getOrDefault("API_KEY_HEADER", ""))
            .build();

        UpdateProductV1ProductsProductIdPutResponse res = sdk.products().update()
                .productId("<id>")
                .xOrganizationId("org_12345")
                .requestBody(Product.of(ProductUpdateV2.builder()
                    .name("Updated T-Shirt")
                    .status(ProductStatusEnum.APPROVED)
                    .productCategory("Physical")
                    .productSubcategory("General Clothing")
                    .taxExempt(false)
                    .externalId("prod_001")
                    .description("An updated description for the product")
                    .classificationFailed(false)
                    .build()))
                .call();

        if (res.productRead().isPresent()) {
            System.out.println(res.productRead().get());
        }
    }
}
```

### Parameters

| Parameter                                                     | Type                                                          | Required                                                      | Description                                                   | Example                                                       |
| ------------------------------------------------------------- | ------------------------------------------------------------- | ------------------------------------------------------------- | ------------------------------------------------------------- | ------------------------------------------------------------- |
| `productId`                                                   | *String*                                                      | :heavy_check_mark:                                            | Unique identifier of the product to be updated.               |                                                               |
| `xOrganizationId`                                             | *Optional\<String>*                                           | :heavy_check_mark:                                            | The unique identifier for the organization making the request | org_12345                                                     |
| `requestBody`                                                 | [Product](../../models/operations/Product.md)                 | :heavy_check_mark:                                            | N/A                                                           |                                                               |

### Response

**[UpdateProductV1ProductsProductIdPutResponse](../../models/operations/UpdateProductV1ProductsProductIdPutResponse.md)**

### Errors

| Error Type                                                              | Status Code                                                             | Content Type                                                            |
| ----------------------------------------------------------------------- | ----------------------------------------------------------------------- | ----------------------------------------------------------------------- |
| models/errors/ErrorResponse                                             | 401                                                                     | application/json                                                        |
| models/errors/BackendSrcProductsSchemasResponsesValidationErrorResponse | 422                                                                     | application/json                                                        |
| models/errors/ErrorResponse                                             | 500                                                                     | application/json                                                        |
| models/errors/APIException                                              | 4XX, 5XX                                                                | \*/\*                                                                   |
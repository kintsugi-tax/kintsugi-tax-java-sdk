# Tenanted.Products

## Overview

### Available Operations

* [createProductProductsPost](#createproductproductspost) - Create a product
* [listProductsProductsGet](#listproductsproductsget) - List products
* [bulkApproveProductsProductsBulkApprovePost](#bulkapproveproductsproductsbulkapprovepost) - Approve partially-approved products in bulk
* [listProductCategoriesProductsCategoriesGet](#listproductcategoriesproductscategoriesget) - List the product category catalog
* [getProductProductsProductIdGet](#getproductproductsproductidget) - Get a product by id
* [updateProductProductsProductIdPatch](#updateproductproductsproductidpatch) - Update a product
* [archiveProductProductsProductIdDelete](#archiveproductproductsproductiddelete) - Archive a product

## createProductProductsPost

Create a product in the resolved organization. Idempotent on `externalId` and `source`: sending the same values again returns the existing product unchanged and responds `200` instead of creating a duplicate. If the match is a product you previously deleted, it is restored (not duplicated) so its tax history stays attached to it; a restored product re-enters classification and its `status` returns to `PENDING`, so it is not used in tax calculation until it is approved again. The product is not otherwise updated by this call; use `PATCH /products/{productId}` to update. `source` accepts only the curated public values. `status` does not accept ARCHIVED; archive an existing product with `DELETE /products/{productId}`.

### Example Usage

<!-- UsageSnippet language="java" operationID="create_product_products_post" method="post" path="/products" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.CreateProductProductsPostRequest;
import com.kintsugi.taxplatform.models.operations.CreateProductProductsPostResponse;
import com.kintsugi.taxplatform.models.tenanted.*;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        CreateProductProductsPostRequest req = CreateProductProductsPostRequest.builder()
                .productCreate(ProductCreate.builder()
                    .externalId("sku-1001")
                    .name("Blue T-Shirt")
                    .publicProductCategoryEnum(PublicProductCategoryEnum.DIGITAL)
                    .productSubcategory("General Clothing")
                    .taxExempt(false)
                    .source(ProductCreateSource.API)
                    .build())
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        CreateProductProductsPostResponse res = sdk.tenanted().products().createProductProductsPost()
                .request(req)
                .security(CreateProductProductsPostSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.product().isPresent()) {
            System.out.println(res.product().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                | Type                                                                                                                                     | Required                                                                                                                                 | Description                                                                                                                              |
| ---------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                | [CreateProductProductsPostRequest](../../models/operations/CreateProductProductsPostRequest.md)                                          | :heavy_check_mark:                                                                                                                       | The request object to use for the request.                                                                                               |
| `security`                                                                                                                               | [com.kintsugi.taxplatform.models.tenanted.CreateProductProductsPostSecurity](../../models/tenanted/CreateProductProductsPostSecurity.md) | :heavy_check_mark:                                                                                                                       | The security requirements to use for the request.                                                                                        |

### Response

**[CreateProductProductsPostResponse](../../models/operations/CreateProductProductsPostResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## listProductsProductsGet

List products, keyset-paginated. Covers every organization your credential owns; send an `Organization-Id`, `Connection-Id` or `Entity-Id` selector to narrow to one. Filter with `status`, `source` (comma-separated), `search`, `productCategory` and `productSubcategory`, and sort with `orderBy`/`order`; omit `orderBy` to page in the default id order. Pass `limit` and the opaque `cursor` from a prior response to page. A cursor is only valid for the sort, filters AND organization scope it was issued under, including any selector header: change any of them and start again from the first page.

### Example Usage

<!-- UsageSnippet language="java" operationID="list_products_products_get" method="get" path="/products" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.ListProductsProductsGetRequest;
import com.kintsugi.taxplatform.models.operations.ListProductsProductsGetResponse;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import com.kintsugi.taxplatform.models.tenanted.ListProductsProductsGetSecurity;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        ListProductsProductsGetRequest req = ListProductsProductsGetRequest.builder()
                .status("APPROVED,PENDING")
                .source("SHOPIFY,API")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        ListProductsProductsGetResponse res = sdk.tenanted().products().listProductsProductsGet()
                .request(req)
                .security(ListProductsProductsGetSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.cursorPageProduct().isPresent()) {
            System.out.println(res.cursorPageProduct().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                            | Type                                                                                                                                 | Required                                                                                                                             | Description                                                                                                                          |
| ------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------ |
| `request`                                                                                                                            | [ListProductsProductsGetRequest](../../models/operations/ListProductsProductsGetRequest.md)                                          | :heavy_check_mark:                                                                                                                   | The request object to use for the request.                                                                                           |
| `security`                                                                                                                           | [com.kintsugi.taxplatform.models.tenanted.ListProductsProductsGetSecurity](../../models/tenanted/ListProductsProductsGetSecurity.md) | :heavy_check_mark:                                                                                                                   | The security requirements to use for the request.                                                                                    |

### Response

**[ListProductsProductsGetResponse](../../models/operations/ListProductsProductsGetResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## bulkApproveProductsProductsBulkApprovePost

Approve partially-approved products in one organization, either by naming `productIds` (at most 100) or by `filters`. Provide exactly one of the two: sending both, or neither, returns 400. The approval is atomic: either every matched product is approved or none is. `approvedCount` and `skippedCount` report what actually changed, not how many you asked for. An id that is not partially-approved, does not exist, or belongs to an organization your credential cannot access is counted in `skippedCount`, never approved. Each approved product is marked as manually edited, so a later connector sync skips it. Send the target organization as `Organization-Id` when your credential owns more than one.

### Example Usage

<!-- UsageSnippet language="java" operationID="bulk_approve_products_products_bulk_approve_post" method="post" path="/products/bulk-approve" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.BulkApproveProductsProductsBulkApprovePostRequest;
import com.kintsugi.taxplatform.models.operations.BulkApproveProductsProductsBulkApprovePostResponse;
import com.kintsugi.taxplatform.models.tenanted.*;
import java.lang.Exception;
import java.util.List;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        BulkApproveProductsProductsBulkApprovePostRequest req = BulkApproveProductsProductsBulkApprovePostRequest.builder()
                .bulkApproveRequest(BulkApproveRequest.builder()
                    .productIds(List.of(
                        "prod_1",
                        "prod_2"))
                    .filters(BulkApproveFilters.builder()
                        .productSubcategory("General Clothing")
                        .source(BulkApproveFiltersSource.SHOPIFY)
                        .build())
                    .build())
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        BulkApproveProductsProductsBulkApprovePostResponse res = sdk.tenanted().products().bulkApproveProductsProductsBulkApprovePost()
                .request(req)
                .security(BulkApproveProductsProductsBulkApprovePostSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.bulkApproveResult().isPresent()) {
            System.out.println(res.bulkApproveResult().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                                  | Type                                                                                                                                                                       | Required                                                                                                                                                                   | Description                                                                                                                                                                |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                                                  | [BulkApproveProductsProductsBulkApprovePostRequest](../../models/operations/BulkApproveProductsProductsBulkApprovePostRequest.md)                                          | :heavy_check_mark:                                                                                                                                                         | The request object to use for the request.                                                                                                                                 |
| `security`                                                                                                                                                                 | [com.kintsugi.taxplatform.models.tenanted.BulkApproveProductsProductsBulkApprovePostSecurity](../../models/tenanted/BulkApproveProductsProductsBulkApprovePostSecurity.md) | :heavy_check_mark:                                                                                                                                                         | The security requirements to use for the request.                                                                                                                          |

### Response

**[BulkApproveProductsProductsBulkApprovePostResponse](../../models/operations/BulkApproveProductsProductsBulkApprovePostResponse.md)**

### Errors

| Error Type                  | Status Code                 | Content Type                |
| --------------------------- | --------------------------- | --------------------------- |
| models/errors/ErrorEnvelope | 400, 401, 403, 404, 422     | application/json            |
| models/errors/ErrorEnvelope | 503                         | application/json            |
| models/errors/APIException  | 4XX, 5XX                    | \*/\*                       |

## listProductCategoriesProductsCategoriesGet

List every tax category and the subcategory labels valid under it. Use it to build category/subcategory pickers: the `category` and each `label` are the exact values `productCategory` and `productSubcategory` accept on create, update and recategorize. The catalog is the same for every caller.

### Example Usage

<!-- UsageSnippet language="java" operationID="list_product_categories_products_categories_get" method="get" path="/products/categories" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.ListProductCategoriesProductsCategoriesGetResponse;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import com.kintsugi.taxplatform.models.tenanted.ListProductCategoriesProductsCategoriesGetSecurity;
import java.lang.Exception;
import java.time.LocalDate;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        ListProductCategoriesProductsCategoriesGetResponse res = sdk.tenanted().products().listProductCategoriesProductsCategoriesGet()
                .security(ListProductCategoriesProductsCategoriesGetSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .apiVersion(LocalDate.parse("2026-12-12"))
                .call();

        if (res.responseListProductCategoriesProductsCategoriesGet().isPresent()) {
            System.out.println(res.responseListProductCategoriesProductsCategoriesGet().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                                  | Type                                                                                                                                                                       | Required                                                                                                                                                                   | Description                                                                                                                                                                |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `security`                                                                                                                                                                 | [com.kintsugi.taxplatform.models.tenanted.ListProductCategoriesProductsCategoriesGetSecurity](../../models/tenanted/ListProductCategoriesProductsCategoriesGetSecurity.md) | :heavy_check_mark:                                                                                                                                                         | The security requirements to use for the request.                                                                                                                          |
| `apiVersion`                                                                                                                                                               | [LocalDate](https://docs.oracle.com/javase/8/docs/api/java/time/LocalDate.html)                                                                                            | :heavy_minus_sign:                                                                                                                                                         | N/A                                                                                                                                                                        |

### Response

**[ListProductCategoriesProductsCategoriesGetResponse](../../models/operations/ListProductCategoriesProductsCategoriesGetResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## getProductProductsProductIdGet

Fetch a single product by id. Searched across every organization your credential owns, so no selector is needed for a known id.

### Example Usage

<!-- UsageSnippet language="java" operationID="get_product_products__product_id__get" method="get" path="/products/{product_id}" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.GetProductProductsProductIdGetRequest;
import com.kintsugi.taxplatform.models.operations.GetProductProductsProductIdGetResponse;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import com.kintsugi.taxplatform.models.tenanted.GetProductProductsProductIdGetSecurity;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        GetProductProductsProductIdGetRequest req = GetProductProductsProductIdGetRequest.builder()
                .productId("<id>")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        GetProductProductsProductIdGetResponse res = sdk.tenanted().products().getProductProductsProductIdGet()
                .request(req)
                .security(GetProductProductsProductIdGetSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.product().isPresent()) {
            System.out.println(res.product().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                          | Type                                                                                                                                               | Required                                                                                                                                           | Description                                                                                                                                        |
| -------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                          | [GetProductProductsProductIdGetRequest](../../models/operations/GetProductProductsProductIdGetRequest.md)                                          | :heavy_check_mark:                                                                                                                                 | The request object to use for the request.                                                                                                         |
| `security`                                                                                                                                         | [com.kintsugi.taxplatform.models.tenanted.GetProductProductsProductIdGetSecurity](../../models/tenanted/GetProductProductsProductIdGetSecurity.md) | :heavy_check_mark:                                                                                                                                 | The security requirements to use for the request.                                                                                                  |

### Response

**[GetProductProductsProductIdGetResponse](../../models/operations/GetProductProductsProductIdGetResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## updateProductProductsProductIdPatch

Update a product's editable fields. This is a partial update: only the fields you send change, and any field you omit is left as-is. No field accepts null; null returns 422. `externalId` must stay unique per organization; reusing another product's value returns 409. `productCategory` and `productSubcategory` must resolve to a supported tax code or the request returns 400. `taxExempt` is honored when the category is unchanged; on a recategorize the exemption is derived from the new category and the sent value is ignored. A product on an exempt category stays exempt when the PATCH sends `taxExempt`. A PATCH that changes a field marks the product as manually edited, so a later connector sync skips it. A PATCH that changes nothing does not. `source` is not editable. Returns 404 if the product does not exist, is archived, or belongs to an organization your credential cannot access.

### Example Usage

<!-- UsageSnippet language="java" operationID="update_product_products__product_id__patch" method="patch" path="/products/{product_id}" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.UpdateProductProductsProductIdPatchRequest;
import com.kintsugi.taxplatform.models.operations.UpdateProductProductsProductIdPatchResponse;
import com.kintsugi.taxplatform.models.tenanted.*;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        UpdateProductProductsProductIdPatchRequest req = UpdateProductProductsProductIdPatchRequest.builder()
                .productId("<id>")
                .productUpdate(ProductUpdate.builder()
                    .externalId("sku-1001")
                    .name("Blue T-Shirt")
                    .productSubcategory("General Clothing")
                    .taxExempt(false)
                    .build())
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        UpdateProductProductsProductIdPatchResponse res = sdk.tenanted().products().updateProductProductsProductIdPatch()
                .request(req)
                .security(UpdateProductProductsProductIdPatchSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.product().isPresent()) {
            System.out.println(res.product().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                    | Type                                                                                                                                                         | Required                                                                                                                                                     | Description                                                                                                                                                  |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `request`                                                                                                                                                    | [UpdateProductProductsProductIdPatchRequest](../../models/operations/UpdateProductProductsProductIdPatchRequest.md)                                          | :heavy_check_mark:                                                                                                                                           | The request object to use for the request.                                                                                                                   |
| `security`                                                                                                                                                   | [com.kintsugi.taxplatform.models.tenanted.UpdateProductProductsProductIdPatchSecurity](../../models/tenanted/UpdateProductProductsProductIdPatchSecurity.md) | :heavy_check_mark:                                                                                                                                           | The security requirements to use for the request.                                                                                                            |

### Response

**[UpdateProductProductsProductIdPatchResponse](../../models/operations/UpdateProductProductsProductIdPatchResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## archiveProductProductsProductIdDelete

Archive a product. It is removed from this API: afterwards it is absent from `GET /products` and returns 404 from every read, exactly as a product that never existed does. The identity stays taken: creating a product again with the same `externalId` and `source` restores this product and returns it with `200`, and a transaction or sync that references the same `externalId` restores it too. Returns 404 if the product does not exist, is already archived, or belongs to an organization your credential cannot access.

### Example Usage

<!-- UsageSnippet language="java" operationID="archive_product_products__product_id__delete" method="delete" path="/products/{product_id}" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.ArchiveProductProductsProductIdDeleteRequest;
import com.kintsugi.taxplatform.models.operations.ArchiveProductProductsProductIdDeleteResponse;
import com.kintsugi.taxplatform.models.tenanted.ArchiveProductProductsProductIdDeleteSecurity;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        ArchiveProductProductsProductIdDeleteRequest req = ArchiveProductProductsProductIdDeleteRequest.builder()
                .productId("<id>")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        ArchiveProductProductsProductIdDeleteResponse res = sdk.tenanted().products().archiveProductProductsProductIdDelete()
                .request(req)
                .security(ArchiveProductProductsProductIdDeleteSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        // handle response
    }
}
```

### Parameters

| Parameter                                                                                                                                                        | Type                                                                                                                                                             | Required                                                                                                                                                         | Description                                                                                                                                                      |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                                        | [ArchiveProductProductsProductIdDeleteRequest](../../models/operations/ArchiveProductProductsProductIdDeleteRequest.md)                                          | :heavy_check_mark:                                                                                                                                               | The request object to use for the request.                                                                                                                       |
| `security`                                                                                                                                                       | [com.kintsugi.taxplatform.models.tenanted.ArchiveProductProductsProductIdDeleteSecurity](../../models/tenanted/ArchiveProductProductsProductIdDeleteSecurity.md) | :heavy_check_mark:                                                                                                                                               | The security requirements to use for the request.                                                                                                                |

### Response

**[ArchiveProductProductsProductIdDeleteResponse](../../models/operations/ArchiveProductProductsProductIdDeleteResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |
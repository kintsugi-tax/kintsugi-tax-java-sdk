# Tenanted.Connections

## Overview

### Available Operations

* [listConnectionsConnectionsGet](#listconnectionsconnectionsget) - List connections
* [enableTaxCollectionConnectionsConnIdEnableTaxCollectionPost](#enabletaxcollectionconnectionsconnidenabletaxcollectionpost) - Enable tax collection on a connection

## listConnectionsConnectionsGet

List connections across every organization your credential can access (portfolio-wide), keyset-paginated. Pass `limit` and the opaque `cursor` from a prior response's `nextCursor` to page forward; `hasMore` is false on the last page. Each connection maps a platform entity (`platformEntityId`) to an organization (`organizationId`), so an integration can discover which entity belongs to which org. Optionally narrow with `status` / `source` and order with `sort` / `order`; a cursor is only valid for the sort, the filters, AND the organization scope it was issued under -- change any of them and start again from the first page.

### Example Usage

<!-- UsageSnippet language="java" operationID="list_connections_connections_get" method="get" path="/connections" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.ListConnectionsConnectionsGetRequest;
import com.kintsugi.taxplatform.models.operations.ListConnectionsConnectionsGetResponse;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import com.kintsugi.taxplatform.models.tenanted.ListConnectionsConnectionsGetSecurity;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        ListConnectionsConnectionsGetRequest req = ListConnectionsConnectionsGetRequest.builder()
                .status("ACTIVE,CONNECTION_ERROR")
                .source("SHOPIFY,QUICKBOOKS")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        ListConnectionsConnectionsGetResponse res = sdk.tenanted().connections().listConnectionsConnectionsGet()
                .request(req)
                .security(ListConnectionsConnectionsGetSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.connectionPage().isPresent()) {
            System.out.println(res.connectionPage().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                        | Type                                                                                                                                             | Required                                                                                                                                         | Description                                                                                                                                      |
| ------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| `request`                                                                                                                                        | [ListConnectionsConnectionsGetRequest](../../models/operations/ListConnectionsConnectionsGetRequest.md)                                          | :heavy_check_mark:                                                                                                                               | The request object to use for the request.                                                                                                       |
| `security`                                                                                                                                       | [com.kintsugi.taxplatform.models.tenanted.ListConnectionsConnectionsGetSecurity](../../models/tenanted/ListConnectionsConnectionsGetSecurity.md) | :heavy_check_mark:                                                                                                                               | The security requirements to use for the request.                                                                                                |

### Response

**[ListConnectionsConnectionsGetResponse](../../models/operations/ListConnectionsConnectionsGetResponse.md)**

### Errors

| Error Type                  | Status Code                 | Content Type                |
| --------------------------- | --------------------------- | --------------------------- |
| models/errors/ErrorEnvelope | 400, 401, 403, 404, 422     | application/json            |
| models/errors/APIException  | 4XX, 5XX                    | \*/\*                       |

## enableTaxCollectionConnectionsConnIdEnableTaxCollectionPost

Enable tax calculation (L2) on a connection. A no-op that returns the connection's settings unchanged if it is already enabled. Returns 400 if the connection is not ready for tax calculation or has opted out of tax collection, or if the connected platform needs a setting changed first, such as a missing Saleor app permission. Returns 403 if the connection is an Ordway connection your credential is not permitted to enable L2 on. Returns 404 if the connection does not exist or belongs to an organization your credential cannot access. A multi-org credential must send an `Organization-Id`, `Connection-Id` or `Entity-Id` selector, or gets a 400. Returns 503 if a per-connector tax-provisioning call fails, or while another tax change for the same Saleor store is running; retrying may succeed. The optional body takes `viaL2Checklist` and `requestId`.

### Example Usage

<!-- UsageSnippet language="java" operationID="enable_tax_collection_connections__conn_id__enable_tax_collection_post" method="post" path="/connections/{conn_id}/enable-tax-collection" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.EnableTaxCollectionConnectionsConnIdEnableTaxCollectionPostRequest;
import com.kintsugi.taxplatform.models.operations.EnableTaxCollectionConnectionsConnIdEnableTaxCollectionPostResponse;
import com.kintsugi.taxplatform.models.tenanted.*;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        EnableTaxCollectionConnectionsConnIdEnableTaxCollectionPostRequest req = EnableTaxCollectionConnectionsConnIdEnableTaxCollectionPostRequest.builder()
                .connId("<id>")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .connectionTaxCollectionRequest(ConnectionTaxCollectionRequest.builder()
                    .requestId("b3f2c1a0-1e2d-4a3b-9c8d-7e6f5a4b3c2d")
                    .build())
                .build();

        EnableTaxCollectionConnectionsConnIdEnableTaxCollectionPostResponse res = sdk.tenanted().connections().enableTaxCollectionConnectionsConnIdEnableTaxCollectionPost()
                .request(req)
                .security(EnableTaxCollectionConnectionsConnIdEnableTaxCollectionPostSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.connectionSettings().isPresent()) {
            System.out.println(res.connectionSettings().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                                                                    | Type                                                                                                                                                                                                         | Required                                                                                                                                                                                                     | Description                                                                                                                                                                                                  |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `request`                                                                                                                                                                                                    | [EnableTaxCollectionConnectionsConnIdEnableTaxCollectionPostRequest](../../models/operations/EnableTaxCollectionConnectionsConnIdEnableTaxCollectionPostRequest.md)                                          | :heavy_check_mark:                                                                                                                                                                                           | The request object to use for the request.                                                                                                                                                                   |
| `security`                                                                                                                                                                                                   | [com.kintsugi.taxplatform.models.tenanted.EnableTaxCollectionConnectionsConnIdEnableTaxCollectionPostSecurity](../../models/tenanted/EnableTaxCollectionConnectionsConnIdEnableTaxCollectionPostSecurity.md) | :heavy_check_mark:                                                                                                                                                                                           | The security requirements to use for the request.                                                                                                                                                            |

### Response

**[EnableTaxCollectionConnectionsConnIdEnableTaxCollectionPostResponse](../../models/operations/EnableTaxCollectionConnectionsConnIdEnableTaxCollectionPostResponse.md)**

### Errors

| Error Type                  | Status Code                 | Content Type                |
| --------------------------- | --------------------------- | --------------------------- |
| models/errors/ErrorEnvelope | 400, 401, 403, 404, 422     | application/json            |
| models/errors/ErrorEnvelope | 503                         | application/json            |
| models/errors/APIException  | 4XX, 5XX                    | \*/\*                       |
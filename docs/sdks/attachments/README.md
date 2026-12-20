# Tenanted.Attachments

## Overview

### Available Operations

* [listAttachmentsAttachmentsGet](#listattachmentsattachmentsget) - List attachments for a related entity

## listAttachmentsAttachmentsGet

List the attachments held against one related entity, most recent first. Covers every organization your credential owns; send an `Organization-Id`, `Connection-Id` or `Entity-Id` selector to narrow to one. `relatedEntityId` and `relatedEntityType` are both required; the type is `EXEMPTION`, `FILING`, `FILING_DOCUMENT` or `REGISTRATION`. A `REGISTRATION` listing returns every attachment stored on that registration that your organizations own, whoever uploaded it. Returns an empty list when the entity has no attachments, or is not one your credential can access.

### Example Usage

<!-- UsageSnippet language="java" operationID="list_attachments_attachments_get" method="get" path="/attachments" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.ListAttachmentsAttachmentsGetRequest;
import com.kintsugi.taxplatform.models.operations.ListAttachmentsAttachmentsGetResponse;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import com.kintsugi.taxplatform.models.tenanted.ListAttachmentsAttachmentsGetSecurity;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        ListAttachmentsAttachmentsGetRequest req = ListAttachmentsAttachmentsGetRequest.builder()
                .relatedEntityId("exmp_2mNpQr7Ls8f3k")
                .relatedEntityType("EXEMPTION")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        ListAttachmentsAttachmentsGetResponse res = sdk.tenanted().attachments().listAttachmentsAttachmentsGet()
                .request(req)
                .security(ListAttachmentsAttachmentsGetSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.responseListAttachmentsAttachmentsGet().isPresent()) {
            System.out.println(res.responseListAttachmentsAttachmentsGet().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                        | Type                                                                                                                                             | Required                                                                                                                                         | Description                                                                                                                                      |
| ------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| `request`                                                                                                                                        | [ListAttachmentsAttachmentsGetRequest](../../models/operations/ListAttachmentsAttachmentsGetRequest.md)                                          | :heavy_check_mark:                                                                                                                               | The request object to use for the request.                                                                                                       |
| `security`                                                                                                                                       | [com.kintsugi.taxplatform.models.tenanted.ListAttachmentsAttachmentsGetSecurity](../../models/tenanted/ListAttachmentsAttachmentsGetSecurity.md) | :heavy_check_mark:                                                                                                                               | The security requirements to use for the request.                                                                                                |

### Response

**[ListAttachmentsAttachmentsGetResponse](../../models/operations/ListAttachmentsAttachmentsGetResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |
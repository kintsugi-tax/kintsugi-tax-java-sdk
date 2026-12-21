# Tenanted.Users

## Overview

### Available Operations

* [listUsersUsersGet](#listusersusersget) - List organization users

## listUsersUsersGet

List the people attached to one organization: its members, plus anyone who has been invited and has not accepted yet (`status` `PENDING`). Rows are ordered by email. Requires a user credential (an API key is rejected) that is an Owner or Admin of the organization. Select a client organization with `Organization-Id`; omit `Organization-Id` when the bearer is an Owner or Admin of exactly one portfolio to list the partner firm team instead. Pass `limit` and the opaque `cursor` from a prior response's `nextCursor` to page forward; `hasMore` is false on the last page.

### Example Usage

<!-- UsageSnippet language="java" operationID="list_users_users_get" method="get" path="/users" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.*;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        ListUsersUsersGetRequest req = ListUsersUsersGetRequest.builder()
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        ListUsersUsersGetResponse res = sdk.tenanted().users().listUsersUsersGet()
                .request(req)
                .security(ListUsersUsersGetSecurity.builder()
                    .httpBearer(System.getenv().getOrDefault("HTTP_BEARER", ""))
                    .build())
                .call();

        if (res.orgUserPage().isPresent()) {
            System.out.println(res.orgUserPage().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                    | Type                                                                                                                         | Required                                                                                                                     | Description                                                                                                                  |
| ---------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                    | [ListUsersUsersGetRequest](../../models/operations/ListUsersUsersGetRequest.md)                                              | :heavy_check_mark:                                                                                                           | The request object to use for the request.                                                                                   |
| `security`                                                                                                                   | [com.kintsugi.taxplatform.models.operations.ListUsersUsersGetSecurity](../../models/operations/ListUsersUsersGetSecurity.md) | :heavy_check_mark:                                                                                                           | The security requirements to use for the request.                                                                            |

### Response

**[ListUsersUsersGetResponse](../../models/operations/ListUsersUsersGetResponse.md)**

### Errors

| Error Type                  | Status Code                 | Content Type                |
| --------------------------- | --------------------------- | --------------------------- |
| models/errors/ErrorEnvelope | 400, 401, 403, 404, 422     | application/json            |
| models/errors/ErrorEnvelope | 503                         | application/json            |
| models/errors/APIException  | 4XX, 5XX                    | \*/\*                       |
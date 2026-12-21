# Tenanted.ApiKeys

## Overview

### Available Operations

* [listApiKeysApiKeysGet](#listapikeysapikeysget) - List API keys
* [createApiKey](#createapikey) - Create an API key
* [updateApiKeyApiKeysApiKeyIdPatch](#updateapikeyapikeysapikeyidpatch) - Update an API key
* [deleteApiKey](#deleteapikey) - Revoke an API key

## listApiKeysApiKeysGet

List API keys. Requires a user credential (an Owner or Admin) or a PORTFOLIO-scope Api-Key. Select an organization with an `Organization-Id` to list that organization's keys (`active` toggles current vs archived); omit it to list a portfolio's keys if you are a portfolio Owner or Admin bearer. Paging is forward-only and offset-backed (the cursor encodes a page number, not a keyset bound): pass `limit` and the opaque `cursor` from a prior response's `nextCursor` to page forward; `hasMore` is false on the last page, and `previousCursor` / `hasPrevious` are always null/false. An organization listing also includes the organization's keys that have no user (`kind` `SERVICE`), and a page can hold fewer than `limit` keys, even none, while `hasMore` is still true: keep following `nextCursor` until `hasMore` is false. On a portfolio listing, optional `scope` (`PORTFOLIO` or `ORGANIZATION`) splits the mixed set for dual-table UIs; omit it for every key. A cursor is only valid for the `limit`, `active`, `scope`, and organization or portfolio it was issued under; change any of those and start from the first page.

### Example Usage

<!-- UsageSnippet language="java" operationID="list_api_keys_api_keys_get" method="get" path="/api-keys" example="default" -->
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

        ListApiKeysApiKeysGetRequest req = ListApiKeysApiKeysGetRequest.builder()
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        ListApiKeysApiKeysGetResponse res = sdk.tenanted().apiKeys().listApiKeysApiKeysGet()
                .request(req)
                .security(ListApiKeysApiKeysGetSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.apiKeyPage().isPresent()) {
            System.out.println(res.apiKeyPage().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                            | Type                                                                                                                                 | Required                                                                                                                             | Description                                                                                                                          |
| ------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------ |
| `request`                                                                                                                            | [ListApiKeysApiKeysGetRequest](../../models/operations/ListApiKeysApiKeysGetRequest.md)                                              | :heavy_check_mark:                                                                                                                   | The request object to use for the request.                                                                                           |
| `security`                                                                                                                           | [com.kintsugi.taxplatform.models.operations.ListApiKeysApiKeysGetSecurity](../../models/operations/ListApiKeysApiKeysGetSecurity.md) | :heavy_check_mark:                                                                                                                   | The security requirements to use for the request.                                                                                    |

### Response

**[ListApiKeysApiKeysGetResponse](../../models/operations/ListApiKeysApiKeysGetResponse.md)**

### Errors

| Error Type                  | Status Code                 | Content Type                |
| --------------------------- | --------------------------- | --------------------------- |
| models/errors/ErrorEnvelope | 400, 401, 403, 404, 422     | application/json            |
| models/errors/ErrorEnvelope | 503                         | application/json            |
| models/errors/APIException  | 4XX, 5XX                    | \*/\*                       |

## createApiKey

Create an API key and return its one-time secret token (shown only here). Requires a user credential (an Owner or Admin) or a PORTFOLIO-scope Api-Key. Select an organization with an `Organization-Id` to create an organization key (a portfolio Owner/Admin bearer, or a portfolio Api-Key, selecting a client org creates a client-scoped key); omit it to create a portfolio-wide key if you are a portfolio Owner or Admin bearer. Portfolio and client keys are capped per user: creating one past the cap returns 409. Send `kind` as `SERVICE` to create a key with no user, for server-to-server use. Only a signed-in Owner or Admin can do this (a portfolio Api-Key gets 403; any other Api-Key gets 401), and not while impersonating a user (403). It needs an `Organization-Id` (an organization key, or a client-scoped key), never a portfolio-wide key. It is not counted against the per-user cap; instead an organization can hold at most 10 active service keys created through this endpoint (a client organization's count is its own), and the 11th returns 409. Omit `kind` for the default user-bound key. An organization key returns 403 `plan_upgrade_required` when the organization needs a paid plan, or 403 `forbidden` when its plan does not include API keys. Client-scoped and portfolio-wide keys are not plan-gated.

### Example Usage

<!-- UsageSnippet language="java" operationID="create_api_key" method="post" path="/api-keys" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.*;
import com.kintsugi.taxplatform.models.tenanted.ApiKeyCreate;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import java.lang.Exception;
import java.time.OffsetDateTime;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        CreateApiKeyRequest req = CreateApiKeyRequest.builder()
                .apiKeyCreate(ApiKeyCreate.builder()
                    .expiresAt(OffsetDateTime.parse("2050-01-01T00:00:00Z"))
                    .build())
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        CreateApiKeyResponse res = sdk.tenanted().apiKeys().createApiKey()
                .request(req)
                .security(CreateApiKeySecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.apiKeyCreated().isPresent()) {
            System.out.println(res.apiKeyCreated().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                          | Type                                                                                                               | Required                                                                                                           | Description                                                                                                        |
| ------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------ |
| `request`                                                                                                          | [CreateApiKeyRequest](../../models/operations/CreateApiKeyRequest.md)                                              | :heavy_check_mark:                                                                                                 | The request object to use for the request.                                                                         |
| `security`                                                                                                         | [com.kintsugi.taxplatform.models.operations.CreateApiKeySecurity](../../models/operations/CreateApiKeySecurity.md) | :heavy_check_mark:                                                                                                 | The security requirements to use for the request.                                                                  |

### Response

**[CreateApiKeyResponse](../../models/operations/CreateApiKeyResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/ErrorEnvelope  | 503                          | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## updateApiKeyApiKeysApiKeyIdPatch

Update an organization API key's expiry. Requires a user credential (an Owner or Admin of the organization, selected with an `Organization-Id`). A PORTFOLIO-scope Api-Key caller still must select a target (403 without one, matching every other verb on this family) but is always refused once it has (404), since client-scoped keys have no update capability for any caller. Only a direct organization key can be updated; any other key returns 404. Send `expiresAt` to set a new expiry or null to remove it; an empty body returns 400. The response is empty on success.

### Example Usage

<!-- UsageSnippet language="java" operationID="update_api_key_api_keys__api_key_id__patch" method="patch" path="/api-keys/{api_key_id}" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.*;
import com.kintsugi.taxplatform.models.tenanted.ApiKeyUpdate;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import java.lang.Exception;
import java.time.OffsetDateTime;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        UpdateApiKeyApiKeysApiKeyIdPatchRequest req = UpdateApiKeyApiKeysApiKeyIdPatchRequest.builder()
                .apiKeyId("<id>")
                .apiKeyUpdate(ApiKeyUpdate.builder()
                    .expiresAt(OffsetDateTime.parse("2050-01-01T00:00:00Z"))
                    .build())
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        UpdateApiKeyApiKeysApiKeyIdPatchResponse res = sdk.tenanted().apiKeys().updateApiKeyApiKeysApiKeyIdPatch()
                .request(req)
                .security(UpdateApiKeyApiKeysApiKeyIdPatchSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        // handle response
    }
}
```

### Parameters

| Parameter                                                                                                                                                  | Type                                                                                                                                                       | Required                                                                                                                                                   | Description                                                                                                                                                |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                                  | [UpdateApiKeyApiKeysApiKeyIdPatchRequest](../../models/operations/UpdateApiKeyApiKeysApiKeyIdPatchRequest.md)                                              | :heavy_check_mark:                                                                                                                                         | The request object to use for the request.                                                                                                                 |
| `security`                                                                                                                                                 | [com.kintsugi.taxplatform.models.operations.UpdateApiKeyApiKeysApiKeyIdPatchSecurity](../../models/operations/UpdateApiKeyApiKeysApiKeyIdPatchSecurity.md) | :heavy_check_mark:                                                                                                                                         | The security requirements to use for the request.                                                                                                          |

### Response

**[UpdateApiKeyApiKeysApiKeyIdPatchResponse](../../models/operations/UpdateApiKeyApiKeysApiKeyIdPatchResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/ErrorEnvelope  | 503                          | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## deleteApiKey

Revoke an API key. Requires a user credential (an Owner or Admin) or a PORTFOLIO-scope Api-Key. Select an organization with an `Organization-Id` to revoke one of its keys; omit it to revoke a portfolio key if you are a portfolio Owner or Admin bearer. A PORTFOLIO Api-Key caller must always send `Organization-Id` naming a client in its own portfolio and can revoke only that client's keys; it can never revoke the portfolio's own portfolio-wide key. A service key (`kind` `SERVICE`) created through this API may also revoke itself: send its own token as the Api-Key and its own id in the path. The selector headers are ignored for that request. A service key that names any other id gets 401, the same as any other Api-Key that is not a PORTFOLIO key. Every other caller gets 404 if the key is not one you can revoke; the response is empty on success.

### Example Usage

<!-- UsageSnippet language="java" operationID="delete_api_key" method="delete" path="/api-keys/{api_key_id}" -->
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

        DeleteApiKeyRequest req = DeleteApiKeyRequest.builder()
                .apiKeyId("<id>")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        DeleteApiKeyResponse res = sdk.tenanted().apiKeys().deleteApiKey()
                .request(req)
                .security(DeleteApiKeySecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        // handle response
    }
}
```

### Parameters

| Parameter                                                                                                          | Type                                                                                                               | Required                                                                                                           | Description                                                                                                        |
| ------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------ |
| `request`                                                                                                          | [DeleteApiKeyRequest](../../models/operations/DeleteApiKeyRequest.md)                                              | :heavy_check_mark:                                                                                                 | The request object to use for the request.                                                                         |
| `security`                                                                                                         | [com.kintsugi.taxplatform.models.operations.DeleteApiKeySecurity](../../models/operations/DeleteApiKeySecurity.md) | :heavy_check_mark:                                                                                                 | The security requirements to use for the request.                                                                  |

### Response

**[DeleteApiKeyResponse](../../models/operations/DeleteApiKeyResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/ErrorEnvelope  | 503                          | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |
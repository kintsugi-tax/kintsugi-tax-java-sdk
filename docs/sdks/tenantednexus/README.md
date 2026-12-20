# Tenanted.Nexus

## Overview

### Available Operations

* [listNexus](#listnexus) - List nexus determinations
* [getNexusNexusNexusIdGet](#getnexusnexusnexusidget) - Get a nexus determination

## listNexus

Returns a keyset page of nexus determinations for organizations your credential owns. Send `Organization-Id`, `Connection-Id`, or `Entity-Id` to narrow to one organization. A cursor is valid only for the filters and organization scope that issued it. Each row is lean by default; pass `expand=periods` to embed its period history under `periods`, or get a nexus by ID for typed periods and transaction totals. `hasPeriods` tells a row with history from one without. `registration` embeds the registration that covers the nexus, or `null`.

### Example Usage

<!-- UsageSnippet language="java" operationID="list_nexus" method="get" path="/nexus" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.ListNexusRequest;
import com.kintsugi.taxplatform.models.operations.ListNexusResponse;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import com.kintsugi.taxplatform.models.tenanted.ListNexusSecurity;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        ListNexusRequest req = ListNexusRequest.builder()
                .status("EXPOSED,APPROACHING")
                .countryCode("US,CA")
                .stateCode("CA,NY")
                .taxType("SALES_TAX,USE_TAX")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        ListNexusResponse res = sdk.tenanted().nexus().listNexus()
                .request(req)
                .security(ListNexusSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.nexusPage().isPresent()) {
            System.out.println(res.nexusPage().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                | Type                                                                                                     | Required                                                                                                 | Description                                                                                              |
| -------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                | [ListNexusRequest](../../models/operations/ListNexusRequest.md)                                          | :heavy_check_mark:                                                                                       | The request object to use for the request.                                                               |
| `security`                                                                                               | [com.kintsugi.taxplatform.models.tenanted.ListNexusSecurity](../../models/tenanted/ListNexusSecurity.md) | :heavy_check_mark:                                                                                       | The security requirements to use for the request.                                                        |

### Response

**[ListNexusResponse](../../models/operations/ListNexusResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## getNexusNexusNexusIdGet

Returns one nexus determination, including typed period history. Searches every organization your credential owns. Returns 404 if the nexus does not exist or is not visible to your credential.

### Example Usage

<!-- UsageSnippet language="java" operationID="get_nexus_nexus__nexus_id__get" method="get" path="/nexus/{nexus_id}" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.GetNexusNexusNexusIdGetRequest;
import com.kintsugi.taxplatform.models.operations.GetNexusNexusNexusIdGetResponse;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import com.kintsugi.taxplatform.models.tenanted.GetNexusNexusNexusIdGetSecurity;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        GetNexusNexusNexusIdGetRequest req = GetNexusNexusNexusIdGetRequest.builder()
                .nexusId("<id>")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        GetNexusNexusNexusIdGetResponse res = sdk.tenanted().nexus().getNexusNexusNexusIdGet()
                .request(req)
                .security(GetNexusNexusNexusIdGetSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.nexus().isPresent()) {
            System.out.println(res.nexus().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                            | Type                                                                                                                                 | Required                                                                                                                             | Description                                                                                                                          |
| ------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------ |
| `request`                                                                                                                            | [GetNexusNexusNexusIdGetRequest](../../models/operations/GetNexusNexusNexusIdGetRequest.md)                                          | :heavy_check_mark:                                                                                                                   | The request object to use for the request.                                                                                           |
| `security`                                                                                                                           | [com.kintsugi.taxplatform.models.tenanted.GetNexusNexusNexusIdGetSecurity](../../models/tenanted/GetNexusNexusNexusIdGetSecurity.md) | :heavy_check_mark:                                                                                                                   | The security requirements to use for the request.                                                                                    |

### Response

**[GetNexusNexusNexusIdGetResponse](../../models/operations/GetNexusNexusNexusIdGetResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |
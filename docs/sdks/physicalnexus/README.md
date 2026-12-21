# Tenanted.PhysicalNexus

## Overview

### Available Operations

* [listPhysicalNexus](#listphysicalnexus) - List physical presences
* [createPhysicalNexus](#createphysicalnexus) - Record a physical presence
* [listPhysicalNexusCategories](#listphysicalnexuscategories) - List the physical presence category catalog
* [getPhysicalNexusPhysicalNexusPhysicalNexusIdGet](#getphysicalnexusphysicalnexusphysicalnexusidget) - Get a physical presence
* [updatePhysicalNexusPhysicalNexusPhysicalNexusIdPatch](#updatephysicalnexusphysicalnexusphysicalnexusidpatch) - Update a physical presence
* [deletePhysicalNexusPhysicalNexusPhysicalNexusIdDelete](#deletephysicalnexusphysicalnexusphysicalnexusiddelete) - Delete a physical presence

## listPhysicalNexus

Returns a keyset page of the physical presences recorded for organizations your credential owns. Defaults to country, then state, then category order; sort with `orderBy`/`order`, and omit `orderBy` to page in that default order. Send `Organization-Id`, `Connection-Id`, or `Entity-Id` to narrow to one organization. A cursor is valid only for the sort, filters and organization scope that issued it.

### Example Usage

<!-- UsageSnippet language="java" operationID="list_physical_nexus" method="get" path="/physical-nexus" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.ListPhysicalNexusRequest;
import com.kintsugi.taxplatform.models.operations.ListPhysicalNexusResponse;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import com.kintsugi.taxplatform.models.tenanted.ListPhysicalNexusSecurity;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        ListPhysicalNexusRequest req = ListPhysicalNexusRequest.builder()
                .countryCode("US,CA")
                .stateCode("CA,NY")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        ListPhysicalNexusResponse res = sdk.tenanted().physicalNexus().listPhysicalNexus()
                .request(req)
                .security(ListPhysicalNexusSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.physicalNexusPage().isPresent()) {
            System.out.println(res.physicalNexusPage().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                | Type                                                                                                                     | Required                                                                                                                 | Description                                                                                                              |
| ------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------ |
| `request`                                                                                                                | [ListPhysicalNexusRequest](../../models/operations/ListPhysicalNexusRequest.md)                                          | :heavy_check_mark:                                                                                                       | The request object to use for the request.                                                                               |
| `security`                                                                                                               | [com.kintsugi.taxplatform.models.tenanted.ListPhysicalNexusSecurity](../../models/tenanted/ListPhysicalNexusSecurity.md) | :heavy_check_mark:                                                                                                       | The security requirements to use for the request.                                                                        |

### Response

**[ListPhysicalNexusResponse](../../models/operations/ListPhysicalNexusResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## createPhysicalNexus

Record a physical presence in one jurisdiction. Recording a presence can establish nexus there, so the jurisdiction's exposure is recalculated. One record exists per organization, jurisdiction and category: a second create for the same three returns 200. A category the jurisdiction does not accept returns 400; get the accepted set from `GET /physical-nexus/categories`.

### Example Usage

<!-- UsageSnippet language="java" operationID="create_physical_nexus" method="post" path="/physical-nexus" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.CreatePhysicalNexusRequest;
import com.kintsugi.taxplatform.models.operations.CreatePhysicalNexusResponse;
import com.kintsugi.taxplatform.models.tenanted.*;
import java.lang.Exception;
import java.time.LocalDate;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        CreatePhysicalNexusRequest req = CreatePhysicalNexusRequest.builder()
                .physicalNexusCreate(PhysicalNexusCreate.builder()
                    .countryCode("US")
                    .stateCode("CA")
                    .publicPhysicalNexusCategoryEnum(PublicPhysicalNexusCategoryEnum.DELIVERY_BY_OWN_VEHICLES)
                    .startDate(LocalDate.parse("2026-01-01"))
                    .endDate(LocalDate.parse("2026-12-31"))
                    .externalId("hris-4471")
                    .build())
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        CreatePhysicalNexusResponse res = sdk.tenanted().physicalNexus().createPhysicalNexus()
                .request(req)
                .security(CreatePhysicalNexusSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.physicalNexus().isPresent()) {
            System.out.println(res.physicalNexus().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                    | Type                                                                                                                         | Required                                                                                                                     | Description                                                                                                                  |
| ---------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                    | [CreatePhysicalNexusRequest](../../models/operations/CreatePhysicalNexusRequest.md)                                          | :heavy_check_mark:                                                                                                           | The request object to use for the request.                                                                                   |
| `security`                                                                                                                   | [com.kintsugi.taxplatform.models.tenanted.CreatePhysicalNexusSecurity](../../models/tenanted/CreatePhysicalNexusSecurity.md) | :heavy_check_mark:                                                                                                           | The security requirements to use for the request.                                                                            |

### Response

**[CreatePhysicalNexusResponse](../../models/operations/CreatePhysicalNexusResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## listPhysicalNexusCategories

List the physical presence categories a jurisdiction accepts. Each `name` is a value `category` accepts on a create or an update, and `isCategoryAssigned` reports whether the organization already records that category in this jurisdiction. Because that flag is organization data, this route needs exactly one organization: send `Organization-Id`, `Connection-Id`, or `Entity-Id` if your credential reaches more than one.

### Example Usage

<!-- UsageSnippet language="java" operationID="list_physical_nexus_categories" method="get" path="/physical-nexus/categories" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.ListPhysicalNexusCategoriesRequest;
import com.kintsugi.taxplatform.models.operations.ListPhysicalNexusCategoriesResponse;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import com.kintsugi.taxplatform.models.tenanted.ListPhysicalNexusCategoriesSecurity;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        ListPhysicalNexusCategoriesRequest req = ListPhysicalNexusCategoriesRequest.builder()
                .countryCode("US")
                .stateCode("CA")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        ListPhysicalNexusCategoriesResponse res = sdk.tenanted().physicalNexus().listPhysicalNexusCategories()
                .request(req)
                .security(ListPhysicalNexusCategoriesSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.responseListPhysicalNexusCategories().isPresent()) {
            System.out.println(res.responseListPhysicalNexusCategories().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                    | Type                                                                                                                                         | Required                                                                                                                                     | Description                                                                                                                                  |
| -------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                    | [ListPhysicalNexusCategoriesRequest](../../models/operations/ListPhysicalNexusCategoriesRequest.md)                                          | :heavy_check_mark:                                                                                                                           | The request object to use for the request.                                                                                                   |
| `security`                                                                                                                                   | [com.kintsugi.taxplatform.models.tenanted.ListPhysicalNexusCategoriesSecurity](../../models/tenanted/ListPhysicalNexusCategoriesSecurity.md) | :heavy_check_mark:                                                                                                                           | The security requirements to use for the request.                                                                                            |

### Response

**[ListPhysicalNexusCategoriesResponse](../../models/operations/ListPhysicalNexusCategoriesResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## getPhysicalNexusPhysicalNexusPhysicalNexusIdGet

Returns one physical presence. Searches every organization your credential owns, so no selector is needed for a known id. Returns 404 if the record does not exist or is not visible to your credential.

### Example Usage

<!-- UsageSnippet language="java" operationID="get_physical_nexus_physical_nexus__physical_nexus_id__get" method="get" path="/physical-nexus/{physical_nexus_id}" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.GetPhysicalNexusPhysicalNexusPhysicalNexusIdGetRequest;
import com.kintsugi.taxplatform.models.operations.GetPhysicalNexusPhysicalNexusPhysicalNexusIdGetResponse;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import com.kintsugi.taxplatform.models.tenanted.GetPhysicalNexusPhysicalNexusPhysicalNexusIdGetSecurity;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        GetPhysicalNexusPhysicalNexusPhysicalNexusIdGetRequest req = GetPhysicalNexusPhysicalNexusPhysicalNexusIdGetRequest.builder()
                .physicalNexusId("<id>")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        GetPhysicalNexusPhysicalNexusPhysicalNexusIdGetResponse res = sdk.tenanted().physicalNexus().getPhysicalNexusPhysicalNexusPhysicalNexusIdGet()
                .request(req)
                .security(GetPhysicalNexusPhysicalNexusPhysicalNexusIdGetSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.physicalNexus().isPresent()) {
            System.out.println(res.physicalNexus().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                                            | Type                                                                                                                                                                                 | Required                                                                                                                                                                             | Description                                                                                                                                                                          |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `request`                                                                                                                                                                            | [GetPhysicalNexusPhysicalNexusPhysicalNexusIdGetRequest](../../models/operations/GetPhysicalNexusPhysicalNexusPhysicalNexusIdGetRequest.md)                                          | :heavy_check_mark:                                                                                                                                                                   | The request object to use for the request.                                                                                                                                           |
| `security`                                                                                                                                                                           | [com.kintsugi.taxplatform.models.tenanted.GetPhysicalNexusPhysicalNexusPhysicalNexusIdGetSecurity](../../models/tenanted/GetPhysicalNexusPhysicalNexusPhysicalNexusIdGetSecurity.md) | :heavy_check_mark:                                                                                                                                                                   | The security requirements to use for the request.                                                                                                                                    |

### Response

**[GetPhysicalNexusPhysicalNexusPhysicalNexusIdGetResponse](../../models/operations/GetPhysicalNexusPhysicalNexusPhysicalNexusIdGetResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## updatePhysicalNexusPhysicalNexusPhysicalNexusIdPatch

Update a physical presence. A field you omit is left unchanged. Send `endDate` as null to reopen a closed presence; null on any other field returns 422. Changing the category or the dates can change whether the jurisdiction has nexus, so its exposure is recalculated. The jurisdiction itself is not editable: delete the record and create it under the country and state you want. A category the jurisdiction does not accept returns 400, and a category already recorded for this jurisdiction returns 409.

### Example Usage

<!-- UsageSnippet language="java" operationID="update_physical_nexus_physical_nexus__physical_nexus_id__patch" method="patch" path="/physical-nexus/{physical_nexus_id}" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.UpdatePhysicalNexusPhysicalNexusPhysicalNexusIdPatchRequest;
import com.kintsugi.taxplatform.models.operations.UpdatePhysicalNexusPhysicalNexusPhysicalNexusIdPatchResponse;
import com.kintsugi.taxplatform.models.tenanted.*;
import java.lang.Exception;
import java.time.LocalDate;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        UpdatePhysicalNexusPhysicalNexusPhysicalNexusIdPatchRequest req = UpdatePhysicalNexusPhysicalNexusPhysicalNexusIdPatchRequest.builder()
                .physicalNexusId("<id>")
                .physicalNexusUpdate(PhysicalNexusUpdate.builder()
                    .startDate(LocalDate.parse("2026-01-01"))
                    .endDate(LocalDate.parse("2026-12-31"))
                    .build())
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        UpdatePhysicalNexusPhysicalNexusPhysicalNexusIdPatchResponse res = sdk.tenanted().physicalNexus().updatePhysicalNexusPhysicalNexusPhysicalNexusIdPatch()
                .request(req)
                .security(UpdatePhysicalNexusPhysicalNexusPhysicalNexusIdPatchSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.physicalNexus().isPresent()) {
            System.out.println(res.physicalNexus().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                                                      | Type                                                                                                                                                                                           | Required                                                                                                                                                                                       | Description                                                                                                                                                                                    |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                                                                      | [UpdatePhysicalNexusPhysicalNexusPhysicalNexusIdPatchRequest](../../models/operations/UpdatePhysicalNexusPhysicalNexusPhysicalNexusIdPatchRequest.md)                                          | :heavy_check_mark:                                                                                                                                                                             | The request object to use for the request.                                                                                                                                                     |
| `security`                                                                                                                                                                                     | [com.kintsugi.taxplatform.models.tenanted.UpdatePhysicalNexusPhysicalNexusPhysicalNexusIdPatchSecurity](../../models/tenanted/UpdatePhysicalNexusPhysicalNexusPhysicalNexusIdPatchSecurity.md) | :heavy_check_mark:                                                                                                                                                                             | The security requirements to use for the request.                                                                                                                                              |

### Response

**[UpdatePhysicalNexusPhysicalNexusPhysicalNexusIdPatchResponse](../../models/operations/UpdatePhysicalNexusPhysicalNexusPhysicalNexusIdPatchResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## deletePhysicalNexusPhysicalNexusPhysicalNexusIdDelete

Delete a physical presence. Removing it can end nexus in that jurisdiction, so the jurisdiction's exposure is recalculated. Returns 404 if the record does not exist or belongs to an organization your credential cannot access.

### Example Usage

<!-- UsageSnippet language="java" operationID="delete_physical_nexus_physical_nexus__physical_nexus_id__delete" method="delete" path="/physical-nexus/{physical_nexus_id}" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.DeletePhysicalNexusPhysicalNexusPhysicalNexusIdDeleteRequest;
import com.kintsugi.taxplatform.models.operations.DeletePhysicalNexusPhysicalNexusPhysicalNexusIdDeleteResponse;
import com.kintsugi.taxplatform.models.tenanted.DeletePhysicalNexusPhysicalNexusPhysicalNexusIdDeleteSecurity;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        DeletePhysicalNexusPhysicalNexusPhysicalNexusIdDeleteRequest req = DeletePhysicalNexusPhysicalNexusPhysicalNexusIdDeleteRequest.builder()
                .physicalNexusId("<id>")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        DeletePhysicalNexusPhysicalNexusPhysicalNexusIdDeleteResponse res = sdk.tenanted().physicalNexus().deletePhysicalNexusPhysicalNexusPhysicalNexusIdDelete()
                .request(req)
                .security(DeletePhysicalNexusPhysicalNexusPhysicalNexusIdDeleteSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        // handle response
    }
}
```

### Parameters

| Parameter                                                                                                                                                                                        | Type                                                                                                                                                                                             | Required                                                                                                                                                                                         | Description                                                                                                                                                                                      |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `request`                                                                                                                                                                                        | [DeletePhysicalNexusPhysicalNexusPhysicalNexusIdDeleteRequest](../../models/operations/DeletePhysicalNexusPhysicalNexusPhysicalNexusIdDeleteRequest.md)                                          | :heavy_check_mark:                                                                                                                                                                               | The request object to use for the request.                                                                                                                                                       |
| `security`                                                                                                                                                                                       | [com.kintsugi.taxplatform.models.tenanted.DeletePhysicalNexusPhysicalNexusPhysicalNexusIdDeleteSecurity](../../models/tenanted/DeletePhysicalNexusPhysicalNexusPhysicalNexusIdDeleteSecurity.md) | :heavy_check_mark:                                                                                                                                                                               | The security requirements to use for the request.                                                                                                                                                |

### Response

**[DeletePhysicalNexusPhysicalNexusPhysicalNexusIdDeleteResponse](../../models/operations/DeletePhysicalNexusPhysicalNexusPhysicalNexusIdDeleteResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |
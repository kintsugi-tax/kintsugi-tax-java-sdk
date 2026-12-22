# Tenanted.Customers

## Overview

### Available Operations

* [createCustomerCustomersPost](#createcustomercustomerspost) - Create a customer
* [listCustomersCustomersGet](#listcustomerscustomersget) - List customers
* [getCustomerCustomersCustomerIdGet](#getcustomercustomerscustomeridget) - Get a customer by id
* [updateCustomerCustomersCustomerIdPatch](#updatecustomercustomerscustomeridpatch) - Update a customer
* [archiveCustomerCustomersCustomerIdDelete](#archivecustomercustomerscustomeriddelete) - Archive a customer
* [upsertCustomerTaxRegistrationCustomersCustomerIdTaxRegistrationsPost](#upsertcustomertaxregistrationcustomerscustomeridtaxregistrationspost) - Upsert a customer tax registration by tax id

## createCustomerCustomersPost

Create a customer in the resolved organization. Idempotent on `externalId` and `source`, and additionally on `connectionId` when you send one: sending the same values again returns the existing customer unchanged and responds `200` instead of creating a duplicate. The customer is not updated by this call; use `PATCH /customers/{customerId}` to update. Omitting `connectionId` matches an existing customer with that `externalId` and `source` whatever its connection. If the match is a customer you previously deleted, it is restored (not duplicated) so its transactions and exemptions stay attached to it. A new customer is always `ACTIVE`; delete one with `DELETE`.

### Example Usage

<!-- UsageSnippet language="java" operationID="create_customer_customers_post" method="post" path="/customers" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.CreateCustomerCustomersPostRequest;
import com.kintsugi.taxplatform.models.operations.CreateCustomerCustomersPostResponse;
import com.kintsugi.taxplatform.models.tenanted.*;
import java.lang.Exception;
import java.util.List;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        CreateCustomerCustomersPostRequest req = CreateCustomerCustomersPostRequest.builder()
                .customerCreate(CustomerCreate.builder()
                    .externalId("cust-1001")
                    .name("Acme Corp")
                    .source(CustomerCreateSource.API)
                    .taxRegistrations(List.of(
                        CustomerTaxRegistrationWrite.builder()
                            .countryCode("CA")
                            .publicCustomerTaxTypeEnum(PublicCustomerTaxTypeEnum.UNKNOWN)
                            .taxId("123456789RT0001")
                            .build()))
                    .state("CA")
                    .postalCode("94105")
                    .countryCode("US")
                    .build())
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        CreateCustomerCustomersPostResponse res = sdk.tenanted().customers().createCustomerCustomersPost()
                .request(req)
                .security(CreateCustomerCustomersPostSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.customer().isPresent()) {
            System.out.println(res.customer().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                    | Type                                                                                                                                         | Required                                                                                                                                     | Description                                                                                                                                  |
| -------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                    | [CreateCustomerCustomersPostRequest](../../models/operations/CreateCustomerCustomersPostRequest.md)                                          | :heavy_check_mark:                                                                                                                           | The request object to use for the request.                                                                                                   |
| `security`                                                                                                                                   | [com.kintsugi.taxplatform.models.tenanted.CreateCustomerCustomersPostSecurity](../../models/tenanted/CreateCustomerCustomersPostSecurity.md) | :heavy_check_mark:                                                                                                                           | The security requirements to use for the request.                                                                                            |

### Response

**[CreateCustomerCustomersPostResponse](../../models/operations/CreateCustomerCustomersPostResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## listCustomersCustomersGet

List customers, keyset-paginated. Covers every organization your credential can access; pass an `Organization-Id`, `Connection-Id` or `Entity-Id` selector to narrow to one. Pass `limit` and the opaque `cursor` from a prior response's `nextCursor` or `previousCursor` to page; Archived customers are excluded. `hasMore` and `hasPrevious` report whether a page exists that way. A cursor is only valid for the sort, the filters AND the organization scope it was issued under, including any selector header: change any of them and start again from the first page.

### Example Usage

<!-- UsageSnippet language="java" operationID="list_customers_customers_get" method="get" path="/customers" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.ListCustomersCustomersGetRequest;
import com.kintsugi.taxplatform.models.operations.ListCustomersCustomersGetResponse;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import com.kintsugi.taxplatform.models.tenanted.ListCustomersCustomersGetSecurity;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        ListCustomersCustomersGetRequest req = ListCustomersCustomersGetRequest.builder()
                .country("US,CA")
                .state("CA,NY")
                .source("SHOPIFY,API")
                .taxIdValidationStatus("invalid,unable_to_check")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        ListCustomersCustomersGetResponse res = sdk.tenanted().customers().listCustomersCustomersGet()
                .request(req)
                .security(ListCustomersCustomersGetSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.customerPage().isPresent()) {
            System.out.println(res.customerPage().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                | Type                                                                                                                                     | Required                                                                                                                                 | Description                                                                                                                              |
| ---------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                | [ListCustomersCustomersGetRequest](../../models/operations/ListCustomersCustomersGetRequest.md)                                          | :heavy_check_mark:                                                                                                                       | The request object to use for the request.                                                                                               |
| `security`                                                                                                                               | [com.kintsugi.taxplatform.models.tenanted.ListCustomersCustomersGetSecurity](../../models/tenanted/ListCustomersCustomersGetSecurity.md) | :heavy_check_mark:                                                                                                                       | The security requirements to use for the request.                                                                                        |

### Response

**[ListCustomersCustomersGetResponse](../../models/operations/ListCustomersCustomersGetResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## getCustomerCustomersCustomerIdGet

Fetch a single customer by id. Returns 404 if the customer does not exist, is archived, or belongs to an organization your credential cannot access. A customer you cannot access and one that does not exist return the same 404, so the API never confirms an id exists.

### Example Usage

<!-- UsageSnippet language="java" operationID="get_customer_customers__customer_id__get" method="get" path="/customers/{customer_id}" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.GetCustomerCustomersCustomerIdGetRequest;
import com.kintsugi.taxplatform.models.operations.GetCustomerCustomersCustomerIdGetResponse;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import com.kintsugi.taxplatform.models.tenanted.GetCustomerCustomersCustomerIdGetSecurity;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        GetCustomerCustomersCustomerIdGetRequest req = GetCustomerCustomersCustomerIdGetRequest.builder()
                .customerId("<id>")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        GetCustomerCustomersCustomerIdGetResponse res = sdk.tenanted().customers().getCustomerCustomersCustomerIdGet()
                .request(req)
                .security(GetCustomerCustomersCustomerIdGetSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.customer().isPresent()) {
            System.out.println(res.customer().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                | Type                                                                                                                                                     | Required                                                                                                                                                 | Description                                                                                                                                              |
| -------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                                | [GetCustomerCustomersCustomerIdGetRequest](../../models/operations/GetCustomerCustomersCustomerIdGetRequest.md)                                          | :heavy_check_mark:                                                                                                                                       | The request object to use for the request.                                                                                                               |
| `security`                                                                                                                                               | [com.kintsugi.taxplatform.models.tenanted.GetCustomerCustomersCustomerIdGetSecurity](../../models/tenanted/GetCustomerCustomersCustomerIdGetSecurity.md) | :heavy_check_mark:                                                                                                                                       | The security requirements to use for the request.                                                                                                        |

### Response

**[GetCustomerCustomersCustomerIdGetResponse](../../models/operations/GetCustomerCustomersCustomerIdGetResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## updateCustomerCustomersCustomerIdPatch

Update a customer in the resolved organization. Only the fields you send are applied. Sending any address field resets `addressStatus` to `UNVERIFIED`; the new address is validated the next time the customer is processed, not during this call. `taxRegistrations` upserts each entry on its `(countryCode, taxType)` pair and leaves unlisted registrations alone; it cannot remove one, and `null` is rejected. With `countryCode` `US` or `CA`, an unrecognized `state` is rejected with 422.

### Example Usage

<!-- UsageSnippet language="java" operationID="update_customer_customers__customer_id__patch" method="patch" path="/customers/{customer_id}" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.UpdateCustomerCustomersCustomerIdPatchRequest;
import com.kintsugi.taxplatform.models.operations.UpdateCustomerCustomersCustomerIdPatchResponse;
import com.kintsugi.taxplatform.models.tenanted.*;
import java.lang.Exception;
import java.util.List;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        UpdateCustomerCustomersCustomerIdPatchRequest req = UpdateCustomerCustomersCustomerIdPatchRequest.builder()
                .customerId("<id>")
                .customerUpdate(CustomerUpdate.builder()
                    .countryCode("US")
                    .taxRegistrations(List.of(
                        CustomerTaxRegistrationWrite.builder()
                            .countryCode("CA")
                            .publicCustomerTaxTypeEnum(PublicCustomerTaxTypeEnum.PST)
                            .taxId("123456789RT0001")
                            .build()))
                    .build())
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        UpdateCustomerCustomersCustomerIdPatchResponse res = sdk.tenanted().customers().updateCustomerCustomersCustomerIdPatch()
                .request(req)
                .security(UpdateCustomerCustomersCustomerIdPatchSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.customer().isPresent()) {
            System.out.println(res.customer().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                          | Type                                                                                                                                                               | Required                                                                                                                                                           | Description                                                                                                                                                        |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `request`                                                                                                                                                          | [UpdateCustomerCustomersCustomerIdPatchRequest](../../models/operations/UpdateCustomerCustomersCustomerIdPatchRequest.md)                                          | :heavy_check_mark:                                                                                                                                                 | The request object to use for the request.                                                                                                                         |
| `security`                                                                                                                                                         | [com.kintsugi.taxplatform.models.tenanted.UpdateCustomerCustomersCustomerIdPatchSecurity](../../models/tenanted/UpdateCustomerCustomersCustomerIdPatchSecurity.md) | :heavy_check_mark:                                                                                                                                                 | The security requirements to use for the request.                                                                                                                  |

### Response

**[UpdateCustomerCustomersCustomerIdPatchResponse](../../models/operations/UpdateCustomerCustomersCustomerIdPatchResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## archiveCustomerCustomersCustomerIdDelete

Delete a customer. It is removed from this API: afterwards it is absent from `GET /customers` and returns 404 from every read and write, exactly as a customer that never existed does. Creating a customer again with the same `externalId` and `source` restores this one instead of making a second, so its transactions and exemptions stay attached to it. Returns 404 if the customer does not exist, is already deleted, or belongs to an organization your credential cannot access.

### Example Usage

<!-- UsageSnippet language="java" operationID="archive_customer_customers__customer_id__delete" method="delete" path="/customers/{customer_id}" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.ArchiveCustomerCustomersCustomerIdDeleteRequest;
import com.kintsugi.taxplatform.models.operations.ArchiveCustomerCustomersCustomerIdDeleteResponse;
import com.kintsugi.taxplatform.models.tenanted.ArchiveCustomerCustomersCustomerIdDeleteSecurity;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        ArchiveCustomerCustomersCustomerIdDeleteRequest req = ArchiveCustomerCustomersCustomerIdDeleteRequest.builder()
                .customerId("<id>")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        ArchiveCustomerCustomersCustomerIdDeleteResponse res = sdk.tenanted().customers().archiveCustomerCustomersCustomerIdDelete()
                .request(req)
                .security(ArchiveCustomerCustomersCustomerIdDeleteSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        // handle response
    }
}
```

### Parameters

| Parameter                                                                                                                                                              | Type                                                                                                                                                                   | Required                                                                                                                                                               | Description                                                                                                                                                            |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                                              | [ArchiveCustomerCustomersCustomerIdDeleteRequest](../../models/operations/ArchiveCustomerCustomersCustomerIdDeleteRequest.md)                                          | :heavy_check_mark:                                                                                                                                                     | The request object to use for the request.                                                                                                                             |
| `security`                                                                                                                                                             | [com.kintsugi.taxplatform.models.tenanted.ArchiveCustomerCustomersCustomerIdDeleteSecurity](../../models/tenanted/ArchiveCustomerCustomersCustomerIdDeleteSecurity.md) | :heavy_check_mark:                                                                                                                                                     | The security requirements to use for the request.                                                                                                                      |

### Response

**[ArchiveCustomerCustomersCustomerIdDeleteResponse](../../models/operations/ArchiveCustomerCustomersCustomerIdDeleteResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## upsertCustomerTaxRegistrationCustomersCustomerIdTaxRegistrationsPost

Create or update a tax registration. Send `countryCode` and `taxType` together to validate `taxId` against that pair; omit both to derive from `taxId` and the customer's country. Always `200`. `400` if `taxId` is invalid, mismatched, or only one field is sent. `404` if the customer doesn't exist.

### Example Usage

<!-- UsageSnippet language="java" operationID="upsert_customer_tax_registration_customers__customer_id__tax_registrations_post" method="post" path="/customers/{customer_id}/tax-registrations" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.UpsertCustomerTaxRegistrationCustomersCustomerIdTaxRegistrationsPostRequest;
import com.kintsugi.taxplatform.models.operations.UpsertCustomerTaxRegistrationCustomersCustomerIdTaxRegistrationsPostResponse;
import com.kintsugi.taxplatform.models.tenanted.*;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        UpsertCustomerTaxRegistrationCustomersCustomerIdTaxRegistrationsPostRequest req = UpsertCustomerTaxRegistrationCustomersCustomerIdTaxRegistrationsPostRequest.builder()
                .customerId("<id>")
                .customerTaxRegistrationUpsert(CustomerTaxRegistrationUpsert.builder()
                    .taxId("123456789RT0001")
                    .countryCode("CA")
                    .taxType(TenantedPublicCustomerTaxTypeEnumPublicCustomerTaxTypeEnum.GST_HST)
                    .build())
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        UpsertCustomerTaxRegistrationCustomersCustomerIdTaxRegistrationsPostResponse res = sdk.tenanted().customers().upsertCustomerTaxRegistrationCustomersCustomerIdTaxRegistrationsPost()
                .request(req)
                .security(UpsertCustomerTaxRegistrationCustomersCustomerIdTaxRegistrationsPostSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.customerTaxRegistration().isPresent()) {
            System.out.println(res.customerTaxRegistration().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                                                                                      | Type                                                                                                                                                                                                                           | Required                                                                                                                                                                                                                       | Description                                                                                                                                                                                                                    |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `request`                                                                                                                                                                                                                      | [UpsertCustomerTaxRegistrationCustomersCustomerIdTaxRegistrationsPostRequest](../../models/operations/UpsertCustomerTaxRegistrationCustomersCustomerIdTaxRegistrationsPostRequest.md)                                          | :heavy_check_mark:                                                                                                                                                                                                             | The request object to use for the request.                                                                                                                                                                                     |
| `security`                                                                                                                                                                                                                     | [com.kintsugi.taxplatform.models.tenanted.UpsertCustomerTaxRegistrationCustomersCustomerIdTaxRegistrationsPostSecurity](../../models/tenanted/UpsertCustomerTaxRegistrationCustomersCustomerIdTaxRegistrationsPostSecurity.md) | :heavy_check_mark:                                                                                                                                                                                                             | The security requirements to use for the request.                                                                                                                                                                              |

### Response

**[UpsertCustomerTaxRegistrationCustomersCustomerIdTaxRegistrationsPostResponse](../../models/operations/UpsertCustomerTaxRegistrationCustomersCustomerIdTaxRegistrationsPostResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |
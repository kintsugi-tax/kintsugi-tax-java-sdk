# Tenanted.Organizations

## Overview

### Available Operations

* [getOrganizationDetails](#getorganizationdetails) - Get organization details
* [patchOrganizationDetails](#patchorganizationdetails) - Update organization details
* [listOrganizations](#listorganizations) - List organizations

## getOrganizationDetails

Returns the organization details for the org selected by Organization-Id, Connection-Id, or Entity-Id. Owners and contact SSN/DL are not included.

### Example Usage

<!-- UsageSnippet language="java" operationID="get_organization_details" method="get" path="/organization-details" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.GetOrganizationDetailsRequest;
import com.kintsugi.taxplatform.models.operations.GetOrganizationDetailsResponse;
import com.kintsugi.taxplatform.models.tenanted.*;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, HTTPValidationError, Exception {

        SDK sdk = SDK.builder()
            .build();

        GetOrganizationDetailsRequest req = GetOrganizationDetailsRequest.builder()
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        GetOrganizationDetailsResponse res = sdk.tenanted().organizations().getOrganizationDetails()
                .request(req)
                .security(GetOrganizationDetailsSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.organizationProfile().isPresent()) {
            System.out.println(res.organizationProfile().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                          | Type                                                                                                                               | Required                                                                                                                           | Description                                                                                                                        |
| ---------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                          | [GetOrganizationDetailsRequest](../../models/operations/GetOrganizationDetailsRequest.md)                                          | :heavy_check_mark:                                                                                                                 | The request object to use for the request.                                                                                         |
| `security`                                                                                                                         | [com.kintsugi.taxplatform.models.tenanted.GetOrganizationDetailsSecurity](../../models/tenanted/GetOrganizationDetailsSecurity.md) | :heavy_check_mark:                                                                                                                 | The security requirements to use for the request.                                                                                  |

### Response

**[GetOrganizationDetailsResponse](../../models/operations/GetOrganizationDetailsResponse.md)**

### Errors

| Error Type                        | Status Code                       | Content Type                      |
| --------------------------------- | --------------------------------- | --------------------------------- |
| models/errors/ErrorEnvelope       | 400, 401, 404                     | application/json                  |
| models/errors/HTTPValidationError | 422                               | application/json                  |
| models/errors/APIException        | 4XX, 5XX                          | \*/\*                             |

## patchOrganizationDetails

Partial update of business details, addresses, and contact. Send only the fields you want to change: an omitted section or field is left unchanged, and a sent field is written exactly as sent. Send null to clear a field whose description says it accepts null; null on any other field returns 422. Send null for `taxId` to remove the tax id. `taxId` needs an incorporation country, sent or stored, or the request returns 400. A US `ein` that fails the format or all-zero check returns 400. Creates the details row on the first write. Contact SSN/DL and auto-file flags are not accepted.

### Example Usage

<!-- UsageSnippet language="java" operationID="patch_organization_details" method="patch" path="/organization-details" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.PatchOrganizationDetailsRequest;
import com.kintsugi.taxplatform.models.operations.PatchOrganizationDetailsResponse;
import com.kintsugi.taxplatform.models.tenanted.*;
import java.lang.Exception;
import java.time.LocalDate;
import java.util.List;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        PatchOrganizationDetailsRequest req = PatchOrganizationDetailsRequest.builder()
                .organizationDetailsPatch(OrganizationDetailsPatch.builder()
                    .businessDetails(BusinessDetailsUpdate.builder()
                        .businessName("Acme Inc")
                        .publicEntityTypeEnum(PublicEntityTypeEnum.LLC)
                        .dba("Acme")
                        .incorporationState("DE")
                        .incorporationCountryCode("US")
                        .ein("12-3456789")
                        .businessDescription("Sells software")
                        .firstOperationsDate(LocalDate.parse("2020-01-15"))
                        .taxId("12-3456789")
                        .homeStateRegistration("HS-001")
                        .naics("541511")
                        .businessPhone("+1-415-555-0100")
                        .businessEmail("ops@acme.example")
                        .businessFiscalYearEnd(LocalDate.parse("2026-12-31"))
                        .publicAccountingModelEnum(PublicAccountingModelEnum.ACCRUAL)
                        .businessWebsites(List.of(
                            "acme.com",
                            "https://shop.acme.com"))
                        .build())
                    .addresses(AddressesUpdate.builder()
                        .company(CompanyAddressUpdate.builder()
                            .address1("123 Main St")
                            .address2("Suite 100")
                            .city("San Francisco")
                            .state("CA")
                            .postalCode("94105")
                            .countryCode("US")
                            .cityIsUnincorporated(false)
                            .build())
                        .business(AddressUpdate.builder()
                            .address1("123 Main St")
                            .address2("Suite 100")
                            .city("San Francisco")
                            .state("CA")
                            .postalCode("94105")
                            .countryCode("US")
                            .build())
                        .mailing(AddressUpdate.builder()
                            .address1("123 Main St")
                            .address2("Suite 100")
                            .city("San Francisco")
                            .state("CA")
                            .postalCode("94105")
                            .countryCode("US")
                            .build())
                        .build())
                    .contact(ContactUpdate.builder()
                        .name("Jane Doe")
                        .phone("+1-415-555-0101")
                        .email("jane@acme.example")
                        .dob(LocalDate.parse("1985-04-12"))
                        .title("CEO")
                        .address1("456 Oak Ave")
                        .city("Oakland")
                        .state("CA")
                        .postalCode("94607")
                        .countryCode("US")
                        .build())
                    .build())
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        PatchOrganizationDetailsResponse res = sdk.tenanted().organizations().patchOrganizationDetails()
                .request(req)
                .security(PatchOrganizationDetailsSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.organizationProfile().isPresent()) {
            System.out.println(res.organizationProfile().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                              | Type                                                                                                                                   | Required                                                                                                                               | Description                                                                                                                            |
| -------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                              | [PatchOrganizationDetailsRequest](../../models/operations/PatchOrganizationDetailsRequest.md)                                          | :heavy_check_mark:                                                                                                                     | The request object to use for the request.                                                                                             |
| `security`                                                                                                                             | [com.kintsugi.taxplatform.models.tenanted.PatchOrganizationDetailsSecurity](../../models/tenanted/PatchOrganizationDetailsSecurity.md) | :heavy_check_mark:                                                                                                                     | The security requirements to use for the request.                                                                                      |

### Response

**[PatchOrganizationDetailsResponse](../../models/operations/PatchOrganizationDetailsResponse.md)**

### Errors

| Error Type                  | Status Code                 | Content Type                |
| --------------------------- | --------------------------- | --------------------------- |
| models/errors/ErrorEnvelope | 400, 401, 404, 422          | application/json            |
| models/errors/APIException  | 4XX, 5XX                    | \*/\*                       |

## listOrganizations

List the organizations your credential can access, keyset-paginated and ordered by name. A portfolio credential lists every organization it owns; narrow to one with an `Organization-Id` selector. A user session can pass `membersOnly` to list the organizations it belongs to directly (`true`) or those plus its portfolio organizations (`false`), and `selectedOrganizationId` to show one organization first. Pass `limit` and the opaque `cursor` from a prior response's `nextCursor` to page forward; `hasMore` is false on the last page. Optionally filter by `search` (name substring) and `status`. Each row is lean by default; pass `expand=details` to embed the directory-detail fields (entity type, masked EIN, industry, primary contact, registered-state count, portfolio join date) under `details` in the same call. Pass `expand=filingMetrics` to embed each organization's filing rollup (total, filed, pending approval, overdue and total liability) under `filingMetrics`. Repeat `expand` to embed both.

### Example Usage

<!-- UsageSnippet language="java" operationID="list_organizations" method="get" path="/organizations" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.ListOrganizationsRequest;
import com.kintsugi.taxplatform.models.operations.ListOrganizationsResponse;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import com.kintsugi.taxplatform.models.tenanted.ListOrganizationsSecurity;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        ListOrganizationsRequest req = ListOrganizationsRequest.builder()
                .selectedOrganizationId("orgn_12345")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        ListOrganizationsResponse res = sdk.tenanted().organizations().listOrganizations()
                .request(req)
                .security(ListOrganizationsSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.organizationPage().isPresent()) {
            System.out.println(res.organizationPage().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                | Type                                                                                                                     | Required                                                                                                                 | Description                                                                                                              |
| ------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------ |
| `request`                                                                                                                | [ListOrganizationsRequest](../../models/operations/ListOrganizationsRequest.md)                                          | :heavy_check_mark:                                                                                                       | The request object to use for the request.                                                                               |
| `security`                                                                                                               | [com.kintsugi.taxplatform.models.tenanted.ListOrganizationsSecurity](../../models/tenanted/ListOrganizationsSecurity.md) | :heavy_check_mark:                                                                                                       | The security requirements to use for the request.                                                                        |

### Response

**[ListOrganizationsResponse](../../models/operations/ListOrganizationsResponse.md)**

### Errors

| Error Type                  | Status Code                 | Content Type                |
| --------------------------- | --------------------------- | --------------------------- |
| models/errors/ErrorEnvelope | 400, 401, 403, 404, 422     | application/json            |
| models/errors/APIException  | 4XX, 5XX                    | \*/\*                       |
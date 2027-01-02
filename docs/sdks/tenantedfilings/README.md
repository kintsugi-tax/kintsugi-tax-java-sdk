# Tenanted.Filings

## Overview

### Available Operations

* [listFilingsFilingsGet](#listfilingsfilingsget) - List filings
* [createBackFilingRequestFilingsBackFilingRequestPost](#createbackfilingrequestfilingsbackfilingrequestpost) - Request back-filings
* [getBackFilingRequestOptionsFilingsBackFilingRequestOptionsGet](#getbackfilingrequestoptionsfilingsbackfilingrequestoptionsget) - List back-filing request options
* [getBackFilingTermsFilingsBackFilingTermsCurrentGet](#getbackfilingtermsfilingsbackfilingtermscurrentget) - Get the current back-filing terms
* [getFilingsSummaryFilingsSummaryGet](#getfilingssummaryfilingssummaryget) - Summarize filings
* [getFilingFilingsFilingIdGet](#getfilingfilingsfilingidget) - Get a filing by id
* [approveFilingFilingsFilingIdApprovePost](#approvefilingfilingsfilingidapprovepost) - Approve a filing
* [getPaymentInstructionsFilingsFilingIdPaymentInstructionsGet](#getpaymentinstructionsfilingsfilingidpaymentinstructionsget) - Get a filing's payment instructions

## listFilingsFilingsGet

List filings, keyset-paginated. Covers every organization your credential owns; send an `Organization-Id`, `Connection-Id` or `Entity-Id` selector to narrow to one. Every list filter takes a comma-separated list and matches any of the values you send. Pass `limit` and the opaque `cursor` from a prior response's `nextCursor`/`previousCursor` to page. Pass `search` to match organization name, state name or state code. Pass `sort` and `order` to order the list; omit `sort` to keep the default order. None of the sort keys is index-backed, so sorting a large scope sorts the whole matching set. Pass `expand=salesBreakdown`, `expand=vatRecovery`, `expand=artifacts` and/or `expand=preparedReturn` to embed those buckets on each row; omitted otherwise. A cursor is only valid for the sort, the filters, the search AND the organization scope it was issued under; change any of them and start again from the first page. `expand` does not affect which filings are returned, so a cursor stays valid whether or not you pass it. Filings marked do-not-file (skipped under an organization or registration do-not-file setting) are excluded from this list and from the summary counts.

### Example Usage

<!-- UsageSnippet language="java" operationID="list_filings_filings_get" method="get" path="/filings" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.ListFilingsFilingsGetRequest;
import com.kintsugi.taxplatform.models.operations.ListFilingsFilingsGetResponse;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import com.kintsugi.taxplatform.models.tenanted.ListFilingsFilingsGetSecurity;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        ListFilingsFilingsGetRequest req = ListFilingsFilingsGetRequest.builder()
                .status("UNFILED,FILING")
                .countryCode("US,CA")
                .stateCode("CA,NY")
                .filingCategory("REGULAR,BACK_FILING")
                .taxType("SALES_TAX")
                .managedBy("PARTNER")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        ListFilingsFilingsGetResponse res = sdk.tenanted().filings().listFilingsFilingsGet()
                .request(req)
                .security(ListFilingsFilingsGetSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.filingPage().isPresent()) {
            System.out.println(res.filingPage().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                        | Type                                                                                                                             | Required                                                                                                                         | Description                                                                                                                      |
| -------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                        | [ListFilingsFilingsGetRequest](../../models/operations/ListFilingsFilingsGetRequest.md)                                          | :heavy_check_mark:                                                                                                               | The request object to use for the request.                                                                                       |
| `security`                                                                                                                       | [com.kintsugi.taxplatform.models.tenanted.ListFilingsFilingsGetSecurity](../../models/tenanted/ListFilingsFilingsGetSecurity.md) | :heavy_check_mark:                                                                                                               | The security requirements to use for the request.                                                                                |

### Response

**[ListFilingsFilingsGetResponse](../../models/operations/ListFilingsFilingsGetResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## createBackFilingRequestFilingsBackFilingRequestPost

Create unapproved BACK_FILING rows for the requested registrations and periods. Send an `Organization-Id`, `Connection-Id` or `Entity-Id` selector to say which organization to create them in; the periods must be within the eligible options from `GET /filings/backFilingRequest/options`. Returns 404 when a registration is not visible, 400 when a requested period is invalid or out of bounds, 403 PLAN_UPGRADE_REQUIRED when the organization is on a free plan, and 403 FORBIDDEN when the organization's plan does not include managed filings.

### Example Usage

<!-- UsageSnippet language="java" operationID="create_back_filing_request_filings_backFilingRequest_post" method="post" path="/filings/backFilingRequest" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.CreateBackFilingRequestFilingsBackFilingRequestPostRequest;
import com.kintsugi.taxplatform.models.operations.CreateBackFilingRequestFilingsBackFilingRequestPostResponse;
import com.kintsugi.taxplatform.models.tenanted.*;
import java.lang.Exception;
import java.util.List;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        CreateBackFilingRequestFilingsBackFilingRequestPostRequest req = CreateBackFilingRequestFilingsBackFilingRequestPostRequest.builder()
                .backFilingRequestCreate(BackFilingRequestCreate.builder()
                    .requests(List.of())
                    .build())
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        CreateBackFilingRequestFilingsBackFilingRequestPostResponse res = sdk.tenanted().filings().createBackFilingRequestFilingsBackFilingRequestPost()
                .request(req)
                .security(CreateBackFilingRequestFilingsBackFilingRequestPostSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.backFilingRequestResult().isPresent()) {
            System.out.println(res.backFilingRequestResult().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                                                    | Type                                                                                                                                                                                         | Required                                                                                                                                                                                     | Description                                                                                                                                                                                  |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                                                                    | [CreateBackFilingRequestFilingsBackFilingRequestPostRequest](../../models/operations/CreateBackFilingRequestFilingsBackFilingRequestPostRequest.md)                                          | :heavy_check_mark:                                                                                                                                                                           | The request object to use for the request.                                                                                                                                                   |
| `security`                                                                                                                                                                                   | [com.kintsugi.taxplatform.models.tenanted.CreateBackFilingRequestFilingsBackFilingRequestPostSecurity](../../models/tenanted/CreateBackFilingRequestFilingsBackFilingRequestPostSecurity.md) | :heavy_check_mark:                                                                                                                                                                           | The security requirements to use for the request.                                                                                                                                            |

### Response

**[CreateBackFilingRequestFilingsBackFilingRequestPostResponse](../../models/operations/CreateBackFilingRequestFilingsBackFilingRequestPostResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## getBackFilingRequestOptionsFilingsBackFilingRequestOptionsGet

List the registrations and open periods eligible for a customer back-filing request, across every organization your credential owns; send an `Organization-Id` selector to narrow to one. An organization with nothing eligible contributes no registrations rather than failing the read.

### Example Usage

<!-- UsageSnippet language="java" operationID="get_back_filing_request_options_filings_backFilingRequest_options_get" method="get" path="/filings/backFilingRequest/options" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.GetBackFilingRequestOptionsFilingsBackFilingRequestOptionsGetRequest;
import com.kintsugi.taxplatform.models.operations.GetBackFilingRequestOptionsFilingsBackFilingRequestOptionsGetResponse;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import com.kintsugi.taxplatform.models.tenanted.GetBackFilingRequestOptionsFilingsBackFilingRequestOptionsGetSecurity;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        GetBackFilingRequestOptionsFilingsBackFilingRequestOptionsGetRequest req = GetBackFilingRequestOptionsFilingsBackFilingRequestOptionsGetRequest.builder()
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        GetBackFilingRequestOptionsFilingsBackFilingRequestOptionsGetResponse res = sdk.tenanted().filings().getBackFilingRequestOptionsFilingsBackFilingRequestOptionsGet()
                .request(req)
                .security(GetBackFilingRequestOptionsFilingsBackFilingRequestOptionsGetSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.backFilingRequestOptions().isPresent()) {
            System.out.println(res.backFilingRequestOptions().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                                                                        | Type                                                                                                                                                                                                             | Required                                                                                                                                                                                                         | Description                                                                                                                                                                                                      |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                                                                                        | [GetBackFilingRequestOptionsFilingsBackFilingRequestOptionsGetRequest](../../models/operations/GetBackFilingRequestOptionsFilingsBackFilingRequestOptionsGetRequest.md)                                          | :heavy_check_mark:                                                                                                                                                                                               | The request object to use for the request.                                                                                                                                                                       |
| `security`                                                                                                                                                                                                       | [com.kintsugi.taxplatform.models.tenanted.GetBackFilingRequestOptionsFilingsBackFilingRequestOptionsGetSecurity](../../models/tenanted/GetBackFilingRequestOptionsFilingsBackFilingRequestOptionsGetSecurity.md) | :heavy_check_mark:                                                                                                                                                                                               | The security requirements to use for the request.                                                                                                                                                                |

### Response

**[GetBackFilingRequestOptionsFilingsBackFilingRequestOptionsGetResponse](../../models/operations/GetBackFilingRequestOptionsFilingsBackFilingRequestOptionsGetResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## getBackFilingTermsFilingsBackFilingTermsCurrentGet

Return the current back-filing terms shown before approving a BACK_FILING. This is global reference data, but a valid credential is still required. Returns 404 when no terms are published.

### Example Usage

<!-- UsageSnippet language="java" operationID="get_back_filing_terms_filings_backFilingTerms_current_get" method="get" path="/filings/backFilingTerms/current" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.GetBackFilingTermsFilingsBackFilingTermsCurrentGetRequest;
import com.kintsugi.taxplatform.models.operations.GetBackFilingTermsFilingsBackFilingTermsCurrentGetResponse;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import com.kintsugi.taxplatform.models.tenanted.GetBackFilingTermsFilingsBackFilingTermsCurrentGetSecurity;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        GetBackFilingTermsFilingsBackFilingTermsCurrentGetRequest req = GetBackFilingTermsFilingsBackFilingTermsCurrentGetRequest.builder()
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        GetBackFilingTermsFilingsBackFilingTermsCurrentGetResponse res = sdk.tenanted().filings().getBackFilingTermsFilingsBackFilingTermsCurrentGet()
                .request(req)
                .security(GetBackFilingTermsFilingsBackFilingTermsCurrentGetSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.backFilingTerms().isPresent()) {
            System.out.println(res.backFilingTerms().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                                                  | Type                                                                                                                                                                                       | Required                                                                                                                                                                                   | Description                                                                                                                                                                                |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `request`                                                                                                                                                                                  | [GetBackFilingTermsFilingsBackFilingTermsCurrentGetRequest](../../models/operations/GetBackFilingTermsFilingsBackFilingTermsCurrentGetRequest.md)                                          | :heavy_check_mark:                                                                                                                                                                         | The request object to use for the request.                                                                                                                                                 |
| `security`                                                                                                                                                                                 | [com.kintsugi.taxplatform.models.tenanted.GetBackFilingTermsFilingsBackFilingTermsCurrentGetSecurity](../../models/tenanted/GetBackFilingTermsFilingsBackFilingTermsCurrentGetSecurity.md) | :heavy_check_mark:                                                                                                                                                                         | The security requirements to use for the request.                                                                                                                                          |

### Response

**[GetBackFilingTermsFilingsBackFilingTermsCurrentGetResponse](../../models/operations/GetBackFilingTermsFilingsBackFilingTermsCurrentGetResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## getFilingsSummaryFilingsSummaryGet

Count filings by lifecycle status and total the scope's tax across every organization your credential owns; send an `Organization-Id`, `Connection-Id` or `Entity-Id` selector to narrow to one. A status with no filings is omitted rather than reported as zero. Pass `managedBy` to count only the filings that one party files. For a portfolio caller, `managedBy=PARTNER` counts only the filings that one of the caller's portfolios files. A portfolio caller whose portfolios all fail the plan check gets 403 when only `PARTNER` is sent.

### Example Usage

<!-- UsageSnippet language="java" operationID="get_filings_summary_filings_summary_get" method="get" path="/filings/summary" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.GetFilingsSummaryFilingsSummaryGetRequest;
import com.kintsugi.taxplatform.models.operations.GetFilingsSummaryFilingsSummaryGetResponse;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import com.kintsugi.taxplatform.models.tenanted.GetFilingsSummaryFilingsSummaryGetSecurity;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        GetFilingsSummaryFilingsSummaryGetRequest req = GetFilingsSummaryFilingsSummaryGetRequest.builder()
                .managedBy("PARTNER")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        GetFilingsSummaryFilingsSummaryGetResponse res = sdk.tenanted().filings().getFilingsSummaryFilingsSummaryGet()
                .request(req)
                .security(GetFilingsSummaryFilingsSummaryGetSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.filingsSummary().isPresent()) {
            System.out.println(res.filingsSummary().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                  | Type                                                                                                                                                       | Required                                                                                                                                                   | Description                                                                                                                                                |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                                  | [GetFilingsSummaryFilingsSummaryGetRequest](../../models/operations/GetFilingsSummaryFilingsSummaryGetRequest.md)                                          | :heavy_check_mark:                                                                                                                                         | The request object to use for the request.                                                                                                                 |
| `security`                                                                                                                                                 | [com.kintsugi.taxplatform.models.tenanted.GetFilingsSummaryFilingsSummaryGetSecurity](../../models/tenanted/GetFilingsSummaryFilingsSummaryGetSecurity.md) | :heavy_check_mark:                                                                                                                                         | The security requirements to use for the request.                                                                                                          |

### Response

**[GetFilingsSummaryFilingsSummaryGetResponse](../../models/operations/GetFilingsSummaryFilingsSummaryGetResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## getFilingFilingsFilingIdGet

Fetch a single filing by id. Searched across every organization your credential owns, so no selector is needed for a known id. Pass `expand=salesBreakdown`, `expand=vatRecovery`, `expand=artifacts` and/or `expand=preparedReturn` to embed those buckets; omitted otherwise. Returns 404 if the filing does not exist or belongs to an organization your credential cannot access.

### Example Usage

<!-- UsageSnippet language="java" operationID="get_filing_filings__filing_id__get" method="get" path="/filings/{filing_id}" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.GetFilingFilingsFilingIdGetRequest;
import com.kintsugi.taxplatform.models.operations.GetFilingFilingsFilingIdGetResponse;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import com.kintsugi.taxplatform.models.tenanted.GetFilingFilingsFilingIdGetSecurity;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        GetFilingFilingsFilingIdGetRequest req = GetFilingFilingsFilingIdGetRequest.builder()
                .filingId("<id>")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        GetFilingFilingsFilingIdGetResponse res = sdk.tenanted().filings().getFilingFilingsFilingIdGet()
                .request(req)
                .security(GetFilingFilingsFilingIdGetSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.filing().isPresent()) {
            System.out.println(res.filing().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                    | Type                                                                                                                                         | Required                                                                                                                                     | Description                                                                                                                                  |
| -------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                    | [GetFilingFilingsFilingIdGetRequest](../../models/operations/GetFilingFilingsFilingIdGetRequest.md)                                          | :heavy_check_mark:                                                                                                                           | The request object to use for the request.                                                                                                   |
| `security`                                                                                                                                   | [com.kintsugi.taxplatform.models.tenanted.GetFilingFilingsFilingIdGetSecurity](../../models/tenanted/GetFilingFilingsFilingIdGetSecurity.md) | :heavy_check_mark:                                                                                                                           | The security requirements to use for the request.                                                                                            |

### Response

**[GetFilingFilingsFilingIdGetResponse](../../models/operations/GetFilingFilingsFilingIdGetResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## approveFilingFilingsFilingIdApprovePost

Approve a filing, moving it into the FILING lifecycle and locking its transactions. Requires an ADMIN or OWNER credential; send an `Organization-Id`, `Connection-Id` or `Entity-Id` selector to say which organization it belongs to. Approving a BACK_FILING with published terms requires `backFilingTermsId`. Pass `autoFile: true` to also turn on the organization's auto-file setting as part of the approval (applied only after it succeeds); omit it to leave the setting unchanged.

Approving a filing that is not UNFILED or PAUSED is a no-op and returns the filing unchanged. Returns 404 if the filing does not exist or belongs to an organization your credential cannot access, 403 if its jurisdiction is not enabled, 403 PLAN_UPGRADE_REQUIRED when the organization is on a free plan, 403 FORBIDDEN when the organization's plan does not include managed filings, 409 `conflict` if a filing already exists for the period, and 409 `recalculation_in_progress` while the filing is being recalculated or updated; retry that one after a moment.

### Example Usage

<!-- UsageSnippet language="java" operationID="approve_filing_filings__filing_id__approve_post" method="post" path="/filings/{filing_id}/approve" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.ApproveFilingFilingsFilingIdApprovePostRequest;
import com.kintsugi.taxplatform.models.operations.ApproveFilingFilingsFilingIdApprovePostResponse;
import com.kintsugi.taxplatform.models.tenanted.ApproveFilingFilingsFilingIdApprovePostSecurity;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        ApproveFilingFilingsFilingIdApprovePostRequest req = ApproveFilingFilingsFilingIdApprovePostRequest.builder()
                .filingId("<id>")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        ApproveFilingFilingsFilingIdApprovePostResponse res = sdk.tenanted().filings().approveFilingFilingsFilingIdApprovePost()
                .request(req)
                .security(ApproveFilingFilingsFilingIdApprovePostSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.filing().isPresent()) {
            System.out.println(res.filing().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                            | Type                                                                                                                                                                 | Required                                                                                                                                                             | Description                                                                                                                                                          |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                                            | [ApproveFilingFilingsFilingIdApprovePostRequest](../../models/operations/ApproveFilingFilingsFilingIdApprovePostRequest.md)                                          | :heavy_check_mark:                                                                                                                                                   | The request object to use for the request.                                                                                                                           |
| `security`                                                                                                                                                           | [com.kintsugi.taxplatform.models.tenanted.ApproveFilingFilingsFilingIdApprovePostSecurity](../../models/tenanted/ApproveFilingFilingsFilingIdApprovePostSecurity.md) | :heavy_check_mark:                                                                                                                                                   | The security requirements to use for the request.                                                                                                                    |

### Response

**[ApproveFilingFilingsFilingIdApprovePostResponse](../../models/operations/ApproveFilingFilingsFilingIdApprovePostResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## getPaymentInstructionsFilingsFilingIdPaymentInstructionsGet

Fetch the latest payment instructions sent for a filing whose tax you pay to the tax authority yourself, with every payment receipt uploaded for the filing. Searched across every organization your credential owns, so no selector is needed for a known id. Download a receipt through `GET /attachments/{id}/download`. Returns 404 if the filing does not exist, belongs to an organization your credential cannot access, or has no payment instructions.

### Example Usage

<!-- UsageSnippet language="java" operationID="get_payment_instructions_filings__filing_id__paymentInstructions_get" method="get" path="/filings/{filing_id}/paymentInstructions" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.GetPaymentInstructionsFilingsFilingIdPaymentInstructionsGetRequest;
import com.kintsugi.taxplatform.models.operations.GetPaymentInstructionsFilingsFilingIdPaymentInstructionsGetResponse;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import com.kintsugi.taxplatform.models.tenanted.GetPaymentInstructionsFilingsFilingIdPaymentInstructionsGetSecurity;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        GetPaymentInstructionsFilingsFilingIdPaymentInstructionsGetRequest req = GetPaymentInstructionsFilingsFilingIdPaymentInstructionsGetRequest.builder()
                .filingId("<id>")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        GetPaymentInstructionsFilingsFilingIdPaymentInstructionsGetResponse res = sdk.tenanted().filings().getPaymentInstructionsFilingsFilingIdPaymentInstructionsGet()
                .request(req)
                .security(GetPaymentInstructionsFilingsFilingIdPaymentInstructionsGetSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.filingPaymentInstructions().isPresent()) {
            System.out.println(res.filingPaymentInstructions().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                                                                    | Type                                                                                                                                                                                                         | Required                                                                                                                                                                                                     | Description                                                                                                                                                                                                  |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `request`                                                                                                                                                                                                    | [GetPaymentInstructionsFilingsFilingIdPaymentInstructionsGetRequest](../../models/operations/GetPaymentInstructionsFilingsFilingIdPaymentInstructionsGetRequest.md)                                          | :heavy_check_mark:                                                                                                                                                                                           | The request object to use for the request.                                                                                                                                                                   |
| `security`                                                                                                                                                                                                   | [com.kintsugi.taxplatform.models.tenanted.GetPaymentInstructionsFilingsFilingIdPaymentInstructionsGetSecurity](../../models/tenanted/GetPaymentInstructionsFilingsFilingIdPaymentInstructionsGetSecurity.md) | :heavy_check_mark:                                                                                                                                                                                           | The security requirements to use for the request.                                                                                                                                                            |

### Response

**[GetPaymentInstructionsFilingsFilingIdPaymentInstructionsGetResponse](../../models/operations/GetPaymentInstructionsFilingsFilingIdPaymentInstructionsGetResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |
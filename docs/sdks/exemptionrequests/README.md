# Tenanted.ExemptionRequests

## Overview

### Available Operations

* [createExemptionRequestExemptionRequestsPost](#createexemptionrequestexemptionrequestspost) - Create an exemption request
* [listExemptionRequestsExemptionRequestsGet](#listexemptionrequestsexemptionrequestsget) - List exemption requests
* [listExemptionRequestCertificatesExemptionRequestsRequestIdCertificatesGet](#listexemptionrequestcertificatesexemptionrequestsrequestidcertificatesget) - List an exemption request's certificates
* [resendExemptionRequestExemptionRequestsRequestIdResendPost](#resendexemptionrequestexemptionrequestsrequestidresendpost) - Resend an exemption request's upload link

## createExemptionRequestExemptionRequestsPost

Create an exemption-certificate request in the resolved organization and email the customer at `customerEmail` a link to upload their certificate. `customerId` links the request to a customer in that organization. Returns 403 `plan_upgrade_required` when the organization needs a paid plan, or 403 `forbidden` when its plan does not include exemption certificate management. The returned request starts in status `SENT` with every jurisdiction `PENDING_NO_SUBMISSION`.

### Example Usage

<!-- UsageSnippet language="java" operationID="create_exemption_request_exemption_requests_post" method="post" path="/exemption-requests" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.CreateExemptionRequestExemptionRequestsPostRequest;
import com.kintsugi.taxplatform.models.operations.CreateExemptionRequestExemptionRequestsPostResponse;
import com.kintsugi.taxplatform.models.tenanted.*;
import java.lang.Exception;
import java.util.List;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        CreateExemptionRequestExemptionRequestsPostRequest req = CreateExemptionRequestExemptionRequestsPostRequest.builder()
                .exemptionRequestCreate(ExemptionRequestCreate.builder()
                    .customerId("cust_2mNpQr7Ls8f3k")
                    .customerEmail("buyer@example.com")
                    .jurisdictions(List.of(
                        "CA",
                        "NY"))
                    .notesForCustomer("Please upload your resale certificate.")
                    .build())
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        CreateExemptionRequestExemptionRequestsPostResponse res = sdk.tenanted().exemptionRequests().createExemptionRequestExemptionRequestsPost()
                .request(req)
                .security(CreateExemptionRequestExemptionRequestsPostSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.exemptionRequest().isPresent()) {
            System.out.println(res.exemptionRequest().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                                    | Type                                                                                                                                                                         | Required                                                                                                                                                                     | Description                                                                                                                                                                  |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                                                    | [CreateExemptionRequestExemptionRequestsPostRequest](../../models/operations/CreateExemptionRequestExemptionRequestsPostRequest.md)                                          | :heavy_check_mark:                                                                                                                                                           | The request object to use for the request.                                                                                                                                   |
| `security`                                                                                                                                                                   | [com.kintsugi.taxplatform.models.tenanted.CreateExemptionRequestExemptionRequestsPostSecurity](../../models/tenanted/CreateExemptionRequestExemptionRequestsPostSecurity.md) | :heavy_check_mark:                                                                                                                                                           | The security requirements to use for the request.                                                                                                                            |

### Response

**[CreateExemptionRequestExemptionRequestsPostResponse](../../models/operations/CreateExemptionRequestExemptionRequestsPostResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## listExemptionRequestsExemptionRequestsGet

List exemption requests, newest first. Covers every organization your credential owns; send an `Organization-Id`, `Connection-Id` or `Entity-Id` selector to narrow to one. Optional `status` filters by lifecycle status, and optional `jurisdiction` (a two-letter US state code) returns only requests that include it. Returns an empty list when there are no matching requests.

### Example Usage

<!-- UsageSnippet language="java" operationID="list_exemption_requests_exemption_requests_get" method="get" path="/exemption-requests" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.ListExemptionRequestsExemptionRequestsGetRequest;
import com.kintsugi.taxplatform.models.operations.ListExemptionRequestsExemptionRequestsGetResponse;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import com.kintsugi.taxplatform.models.tenanted.ListExemptionRequestsExemptionRequestsGetSecurity;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        ListExemptionRequestsExemptionRequestsGetRequest req = ListExemptionRequestsExemptionRequestsGetRequest.builder()
                .status("SENT")
                .jurisdiction("CA")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        ListExemptionRequestsExemptionRequestsGetResponse res = sdk.tenanted().exemptionRequests().listExemptionRequestsExemptionRequestsGet()
                .request(req)
                .security(ListExemptionRequestsExemptionRequestsGetSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.responseListExemptionRequestsExemptionRequestsGet().isPresent()) {
            System.out.println(res.responseListExemptionRequestsExemptionRequestsGet().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                                | Type                                                                                                                                                                     | Required                                                                                                                                                                 | Description                                                                                                                                                              |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `request`                                                                                                                                                                | [ListExemptionRequestsExemptionRequestsGetRequest](../../models/operations/ListExemptionRequestsExemptionRequestsGetRequest.md)                                          | :heavy_check_mark:                                                                                                                                                       | The request object to use for the request.                                                                                                                               |
| `security`                                                                                                                                                               | [com.kintsugi.taxplatform.models.tenanted.ListExemptionRequestsExemptionRequestsGetSecurity](../../models/tenanted/ListExemptionRequestsExemptionRequestsGetSecurity.md) | :heavy_check_mark:                                                                                                                                                       | The security requirements to use for the request.                                                                                                                        |

### Response

**[ListExemptionRequestsExemptionRequestsGetResponse](../../models/operations/ListExemptionRequestsExemptionRequestsGetResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## listExemptionRequestCertificatesExemptionRequestsRequestIdCertificatesGet

List the certificates uploaded against one exemption request, newest first. Searched across every organization your credential owns, so no selector is needed for a known request. Returns an empty list when the request has no certificates, and 404 if the request does not exist or belongs to an organization your credential cannot access.

### Example Usage

<!-- UsageSnippet language="java" operationID="list_exemption_request_certificates_exemption_requests__request_id__certificates_get" method="get" path="/exemption-requests/{request_id}/certificates" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.ListExemptionRequestCertificatesExemptionRequestsRequestIdCertificatesGetRequest;
import com.kintsugi.taxplatform.models.operations.ListExemptionRequestCertificatesExemptionRequestsRequestIdCertificatesGetResponse;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import com.kintsugi.taxplatform.models.tenanted.ListExemptionRequestCertificatesExemptionRequestsRequestIdCertificatesGetSecurity;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        ListExemptionRequestCertificatesExemptionRequestsRequestIdCertificatesGetRequest req = ListExemptionRequestCertificatesExemptionRequestsRequestIdCertificatesGetRequest.builder()
                .requestId("<id>")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        ListExemptionRequestCertificatesExemptionRequestsRequestIdCertificatesGetResponse res = sdk.tenanted().exemptionRequests().listExemptionRequestCertificatesExemptionRequestsRequestIdCertificatesGet()
                .request(req)
                .security(ListExemptionRequestCertificatesExemptionRequestsRequestIdCertificatesGetSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.responseListExemptionRequestCertificatesExemptionRequestsRequestIdCertificatesGet().isPresent()) {
            System.out.println(res.responseListExemptionRequestCertificatesExemptionRequestsRequestIdCertificatesGet().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                                                                                                | Type                                                                                                                                                                                                                                     | Required                                                                                                                                                                                                                                 | Description                                                                                                                                                                                                                              |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                                                                                                                | [ListExemptionRequestCertificatesExemptionRequestsRequestIdCertificatesGetRequest](../../models/operations/ListExemptionRequestCertificatesExemptionRequestsRequestIdCertificatesGetRequest.md)                                          | :heavy_check_mark:                                                                                                                                                                                                                       | The request object to use for the request.                                                                                                                                                                                               |
| `security`                                                                                                                                                                                                                               | [com.kintsugi.taxplatform.models.tenanted.ListExemptionRequestCertificatesExemptionRequestsRequestIdCertificatesGetSecurity](../../models/tenanted/ListExemptionRequestCertificatesExemptionRequestsRequestIdCertificatesGetSecurity.md) | :heavy_check_mark:                                                                                                                                                                                                                       | The security requirements to use for the request.                                                                                                                                                                                        |

### Response

**[ListExemptionRequestCertificatesExemptionRequestsRequestIdCertificatesGetResponse](../../models/operations/ListExemptionRequestCertificatesExemptionRequestsRequestIdCertificatesGetResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## resendExemptionRequestExemptionRequestsRequestIdResendPost

Mint a fresh upload link, extend it for another 60 days, email it to the customer, and return the updated request. Allowed once per request, and only while the request is partially completed; the status is unchanged. Send an optional `notesForCustomer` in the body to replace the note in the resend email (a `null` clears it); omit the body to reuse the request's stored note. Returns 409 if the request is ineligible or has already been resent, 403 `plan_upgrade_required` when the organization needs a paid plan, or 403 `forbidden` when its plan does not include exemption certificate management, and 503 if the email could not be sent (the request is left resendable).

### Example Usage

<!-- UsageSnippet language="java" operationID="resend_exemption_request_exemption_requests__request_id__resend_post" method="post" path="/exemption-requests/{request_id}/resend" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.ResendExemptionRequestExemptionRequestsRequestIdResendPostRequest;
import com.kintsugi.taxplatform.models.operations.ResendExemptionRequestExemptionRequestsRequestIdResendPostResponse;
import com.kintsugi.taxplatform.models.tenanted.*;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        ResendExemptionRequestExemptionRequestsRequestIdResendPostRequest req = ResendExemptionRequestExemptionRequestsRequestIdResendPostRequest.builder()
                .requestId("<id>")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .exemptionRequestResend(ExemptionRequestResend.builder()
                    .notesForCustomer("Reminder: please upload your resale certificate.")
                    .build())
                .build();

        ResendExemptionRequestExemptionRequestsRequestIdResendPostResponse res = sdk.tenanted().exemptionRequests().resendExemptionRequestExemptionRequestsRequestIdResendPost()
                .request(req)
                .security(ResendExemptionRequestExemptionRequestsRequestIdResendPostSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.exemptionRequest().isPresent()) {
            System.out.println(res.exemptionRequest().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                                                                  | Type                                                                                                                                                                                                       | Required                                                                                                                                                                                                   | Description                                                                                                                                                                                                |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                                                                                  | [ResendExemptionRequestExemptionRequestsRequestIdResendPostRequest](../../models/operations/ResendExemptionRequestExemptionRequestsRequestIdResendPostRequest.md)                                          | :heavy_check_mark:                                                                                                                                                                                         | The request object to use for the request.                                                                                                                                                                 |
| `security`                                                                                                                                                                                                 | [com.kintsugi.taxplatform.models.tenanted.ResendExemptionRequestExemptionRequestsRequestIdResendPostSecurity](../../models/tenanted/ResendExemptionRequestExemptionRequestsRequestIdResendPostSecurity.md) | :heavy_check_mark:                                                                                                                                                                                         | The security requirements to use for the request.                                                                                                                                                          |

### Response

**[ResendExemptionRequestExemptionRequestsRequestIdResendPostResponse](../../models/operations/ResendExemptionRequestExemptionRequestsRequestIdResendPostResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/ErrorEnvelope  | 503                          | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |
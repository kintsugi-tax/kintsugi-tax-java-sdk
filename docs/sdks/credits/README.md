# Tenanted.Credits

## Overview

### Available Operations

* [listCreditsCreditsGet](#listcreditscreditsget) - List credits
* [createCreditCreditsPost](#createcreditcreditspost) - Create a credit

## listCreditsCreditsGet

List credits, keyset-paginated. Covers every organization your credential owns, send an `Organization-Id`, `Connection-Id` or `Entity-Id` header to narrow to one. Filter to one registration's credits with `registrationId`. A cursor is only valid for the filters AND the organization scope it was issued under, including any selector header.

### Example Usage

<!-- UsageSnippet language="java" operationID="list_credits_credits_get" method="get" path="/credits" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.ListCreditsCreditsGetRequest;
import com.kintsugi.taxplatform.models.operations.ListCreditsCreditsGetResponse;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import com.kintsugi.taxplatform.models.tenanted.ListCreditsCreditsGetSecurity;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        ListCreditsCreditsGetRequest req = ListCreditsCreditsGetRequest.builder()
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        ListCreditsCreditsGetResponse res = sdk.tenanted().credits().listCreditsCreditsGet()
                .request(req)
                .security(ListCreditsCreditsGetSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.creditPage().isPresent()) {
            System.out.println(res.creditPage().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                        | Type                                                                                                                             | Required                                                                                                                         | Description                                                                                                                      |
| -------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                        | [ListCreditsCreditsGetRequest](../../models/operations/ListCreditsCreditsGetRequest.md)                                          | :heavy_check_mark:                                                                                                               | The request object to use for the request.                                                                                       |
| `security`                                                                                                                       | [com.kintsugi.taxplatform.models.tenanted.ListCreditsCreditsGetSecurity](../../models/tenanted/ListCreditsCreditsGetSecurity.md) | :heavy_check_mark:                                                                                                               | The security requirements to use for the request.                                                                                |

### Response

**[ListCreditsCreditsGetResponse](../../models/operations/ListCreditsCreditsGetResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## createCreditCreditsPost

Create a credit against a registration in the given organization. `registrationId` is required and must belong to that organization. The credit `type` and `currency` are derived from the registration, an EU OSS registration produces an IVT credit in EUR (and requires `ossRegistrationCountryId`), any other supported jurisdiction produces an ITC credit in the registration country's currency. A credit for an unsupported jurisdiction is rejected.

### Example Usage

<!-- UsageSnippet language="java" operationID="create_credit_credits_post" method="post" path="/credits" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.CreateCreditCreditsPostRequest;
import com.kintsugi.taxplatform.models.operations.CreateCreditCreditsPostResponse;
import com.kintsugi.taxplatform.models.tenanted.*;
import java.lang.Exception;
import java.time.LocalDate;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        CreateCreditCreditsPostRequest req = CreateCreditCreditsPostRequest.builder()
                .creditCreate(CreditCreate.builder()
                    .registrationId("<id>")
                    .amount("100.00")
                    .endDate(LocalDate.parse("2026-12-31"))
                    .build())
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        CreateCreditCreditsPostResponse res = sdk.tenanted().credits().createCreditCreditsPost()
                .request(req)
                .security(CreateCreditCreditsPostSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.credit().isPresent()) {
            System.out.println(res.credit().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                            | Type                                                                                                                                 | Required                                                                                                                             | Description                                                                                                                          |
| ------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------ |
| `request`                                                                                                                            | [CreateCreditCreditsPostRequest](../../models/operations/CreateCreditCreditsPostRequest.md)                                          | :heavy_check_mark:                                                                                                                   | The request object to use for the request.                                                                                           |
| `security`                                                                                                                           | [com.kintsugi.taxplatform.models.tenanted.CreateCreditCreditsPostSecurity](../../models/tenanted/CreateCreditCreditsPostSecurity.md) | :heavy_check_mark:                                                                                                                   | The security requirements to use for the request.                                                                                    |

### Response

**[CreateCreditCreditsPostResponse](../../models/operations/CreateCreditCreditsPostResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |
# Exemptions

## Overview

### Available Operations

* [get](#get) - Get exemptions
* [create](#create) - Create exemption
* [listPartialCertificateTypesV1ExemptionsPartialCertificateTypesGet](#listpartialcertificatetypesv1exemptionspartialcertificatetypesget) - List partial certificate types
* [getById](#getbyid) - Get exemption by id
* [getAttachments](#getattachments) - Get attachments for exemption
* [uploadCertificate](#uploadcertificate) - Upload exemption certificate

## get

Retrieve a list of exemptions based on filters.

### Example Usage

<!-- UsageSnippet language="java" operationID="get_exemptions_v1_exemptions_get" method="get" path="/v1/exemptions" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.errors.BackendSrcExemptionsResponsesValidationErrorResponse;
import com.kintsugi.taxplatform.models.errors.ErrorResponse;
import com.kintsugi.taxplatform.models.operations.*;
import java.lang.Exception;
import java.time.LocalDate;
import java.util.List;

public class Application {

    public static void main(String[] args) throws ErrorResponse, BackendSrcExemptionsResponsesValidationErrorResponse, Exception {

        SDK sdk = SDK.builder()
                .apiKeyHeader(System.getenv().getOrDefault("API_KEY_HEADER", ""))
            .build();

        GetExemptionsV1ExemptionsGetRequest req = GetExemptionsV1ExemptionsGetRequest.builder()
                .xOrganizationId("org_12345")
                .searchQuery("John")
                .statusIn("ACTIVE,INACTIVE,EXPIRED")
                .countryCode(List.of(
                    GetExemptionsV1ExemptionsGetCountryCode.of("U"),
                    GetExemptionsV1ExemptionsGetCountryCode.of("S")))
                .jurisdiction("CA")
                .startDate(LocalDate.parse("2024-01-01"))
                .endDate(LocalDate.parse("2024-01-01"))
                .customerId("cust_1234")
                .transactionId("trans_1234")
                .connectionIdIn("conn_abc123,conn_def456")
                .orderBy("end_date,FEIN,sales_tax_id,status")
                .build();

        GetExemptionsV1ExemptionsGetResponse res = sdk.exemptions().get()
                .request(req)
                .call();

        if (res.fastapiPaginationDefaultPageExemptionRead2().isPresent()) {
            System.out.println(res.fastapiPaginationDefaultPageExemptionRead2().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                             | Type                                                                                                  | Required                                                                                              | Description                                                                                           |
| ----------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| `request`                                                                                             | [GetExemptionsV1ExemptionsGetRequest](../../models/operations/GetExemptionsV1ExemptionsGetRequest.md) | :heavy_check_mark:                                                                                    | The request object to use for the request.                                                            |

### Response

**[GetExemptionsV1ExemptionsGetResponse](../../models/operations/GetExemptionsV1ExemptionsGetResponse.md)**

### Errors

| Error Type                                                         | Status Code                                                        | Content Type                                                       |
| ------------------------------------------------------------------ | ------------------------------------------------------------------ | ------------------------------------------------------------------ |
| models/errors/ErrorResponse                                        | 401                                                                | application/json                                                   |
| models/errors/BackendSrcExemptionsResponsesValidationErrorResponse | 422                                                                | application/json                                                   |
| models/errors/ErrorResponse                                        | 500                                                                | application/json                                                   |
| models/errors/APIException                                         | 4XX, 5XX                                                           | \*/\*                                                              |

## create

The Create Exemption API allows you to create a new exemption record.
    This includes defining details such as exemption type, jurisdiction,
    Country, State, validity dates, etc.

### Example Usage

<!-- UsageSnippet language="java" operationID="create_exemption_v1_exemptions_post" method="post" path="/v1/exemptions" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.components.*;
import com.kintsugi.taxplatform.models.errors.BackendSrcExemptionsResponsesValidationErrorResponse;
import com.kintsugi.taxplatform.models.errors.ErrorResponse;
import com.kintsugi.taxplatform.models.operations.CreateExemptionV1ExemptionsPostResponse;
import java.lang.Exception;
import java.time.LocalDate;

public class Application {

    public static void main(String[] args) throws ErrorResponse, BackendSrcExemptionsResponsesValidationErrorResponse, Exception {

        SDK sdk = SDK.builder()
                .apiKeyHeader(System.getenv().getOrDefault("API_KEY_HEADER", ""))
            .build();

        CreateExemptionV1ExemptionsPostResponse res = sdk.exemptions().create()
                .xOrganizationId("org_12345")
                .exemptionCreate(ExemptionCreate.builder()
                    .exemptionType(ExemptionType.WHOLESALE)
                    .startDate(LocalDate.parse("2024-01-01"))
                    .customerId("cust_001")
                    .fein("12-3456789")
                    .salesTaxId("ST-98765")
                    .status(ExemptionStatus.ACTIVE)
                    .jurisdiction("CA")
                    .countryCode(CountryCodeEnum.US)
                    .endDate(LocalDate.parse("2026-01-01"))
                    .transactionId("txn_123")
                    .reseller(true)
                    .build())
                .call();

        if (res.backendSrcExemptionsSerializersExemptionRead().isPresent()) {
            System.out.println(res.backendSrcExemptionsSerializersExemptionRead().get());
        }
    }
}
```

### Parameters

| Parameter                                                     | Type                                                          | Required                                                      | Description                                                   | Example                                                       |
| ------------------------------------------------------------- | ------------------------------------------------------------- | ------------------------------------------------------------- | ------------------------------------------------------------- | ------------------------------------------------------------- |
| `xOrganizationId`                                             | *Optional\<String>*                                           | :heavy_check_mark:                                            | The unique identifier for the organization making the request | org_12345                                                     |
| `exemptionCreate`                                             | [ExemptionCreate](../../models/components/ExemptionCreate.md) | :heavy_check_mark:                                            | N/A                                                           |                                                               |

### Response

**[CreateExemptionV1ExemptionsPostResponse](../../models/operations/CreateExemptionV1ExemptionsPostResponse.md)**

### Errors

| Error Type                                                         | Status Code                                                        | Content Type                                                       |
| ------------------------------------------------------------------ | ------------------------------------------------------------------ | ------------------------------------------------------------------ |
| models/errors/ErrorResponse                                        | 401                                                                | application/json                                                   |
| models/errors/BackendSrcExemptionsResponsesValidationErrorResponse | 422                                                                | application/json                                                   |
| models/errors/ErrorResponse                                        | 500                                                                | application/json                                                   |
| models/errors/APIException                                         | 4XX, 5XX                                                           | \*/\*                                                              |

## listPartialCertificateTypesV1ExemptionsPartialCertificateTypesGet

Certificate forms a partial exemption may use. Pass jurisdiction to limit the list to that state.

### Example Usage

<!-- UsageSnippet language="java" operationID="list_partial_certificate_types_v1_exemptions_partial_certificate_types_get" method="get" path="/v1/exemptions/partial-certificate-types" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.errors.HTTPValidationError;
import com.kintsugi.taxplatform.models.operations.ListPartialCertificateTypesV1ExemptionsPartialCertificateTypesGetResponse;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws HTTPValidationError, Exception {

        SDK sdk = SDK.builder()
                .apiKeyHeader(System.getenv().getOrDefault("API_KEY_HEADER", ""))
            .build();

        ListPartialCertificateTypesV1ExemptionsPartialCertificateTypesGetResponse res = sdk.exemptions().listPartialCertificateTypesV1ExemptionsPartialCertificateTypesGet()
                .jurisdiction("CA")
                .xOrganizationId("org_12345")
                .call();

        if (res.responseListPartialCertificateTypesV1ExemptionsPartialCertificateTypesGet().isPresent()) {
            System.out.println(res.responseListPartialCertificateTypesV1ExemptionsPartialCertificateTypesGet().get());
        }
    }
}
```

### Parameters

| Parameter                                                         | Type                                                              | Required                                                          | Description                                                       | Example                                                           |
| ----------------------------------------------------------------- | ----------------------------------------------------------------- | ----------------------------------------------------------------- | ----------------------------------------------------------------- | ----------------------------------------------------------------- |
| `jurisdiction`                                                    | *JsonNullable\<String>*                                           | :heavy_minus_sign:                                                | Jurisdiction code. Only forms for this jurisdiction are returned. | CA                                                                |
| `xOrganizationId`                                                 | *Optional\<String>*                                               | :heavy_check_mark:                                                | The unique identifier for the organization making the request     | org_12345                                                         |

### Response

**[ListPartialCertificateTypesV1ExemptionsPartialCertificateTypesGetResponse](../../models/operations/ListPartialCertificateTypesV1ExemptionsPartialCertificateTypesGetResponse.md)**

### Errors

| Error Type                        | Status Code                       | Content Type                      |
| --------------------------------- | --------------------------------- | --------------------------------- |
| models/errors/HTTPValidationError | 422                               | application/json                  |
| models/errors/APIException        | 4XX, 5XX                          | \*/\*                             |

## getById

The Get Exemption By ID API retrieves a specific exemption record by
    its unique ID. This API is useful for retrieving detailed information
    about a particular exemption, including its associated
    customer, organisation id, status, etc.

### Example Usage

<!-- UsageSnippet language="java" operationID="get_exemption_by_id_v1_exemptions__exemption_id__get" method="get" path="/v1/exemptions/{exemption_id}" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.errors.BackendSrcExemptionsResponsesValidationErrorResponse;
import com.kintsugi.taxplatform.models.errors.ErrorResponse;
import com.kintsugi.taxplatform.models.operations.GetExemptionByIdV1ExemptionsExemptionIdGetResponse;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorResponse, BackendSrcExemptionsResponsesValidationErrorResponse, Exception {

        SDK sdk = SDK.builder()
                .apiKeyHeader(System.getenv().getOrDefault("API_KEY_HEADER", ""))
            .build();

        GetExemptionByIdV1ExemptionsExemptionIdGetResponse res = sdk.exemptions().getById()
                .exemptionId("<id>")
                .xOrganizationId("org_12345")
                .call();

        if (res.backendSrcExemptionsSchemasExemptionExemptionRead().isPresent()) {
            System.out.println(res.backendSrcExemptionsSchemasExemptionExemptionRead().get());
        }
    }
}
```

### Parameters

| Parameter                                                     | Type                                                          | Required                                                      | Description                                                   | Example                                                       |
| ------------------------------------------------------------- | ------------------------------------------------------------- | ------------------------------------------------------------- | ------------------------------------------------------------- | ------------------------------------------------------------- |
| `exemptionId`                                                 | *String*                                                      | :heavy_check_mark:                                            | The unique identifier for the exemption being retrieved.      |                                                               |
| `xOrganizationId`                                             | *Optional\<String>*                                           | :heavy_check_mark:                                            | The unique identifier for the organization making the request | org_12345                                                     |

### Response

**[GetExemptionByIdV1ExemptionsExemptionIdGetResponse](../../models/operations/GetExemptionByIdV1ExemptionsExemptionIdGetResponse.md)**

### Errors

| Error Type                                                         | Status Code                                                        | Content Type                                                       |
| ------------------------------------------------------------------ | ------------------------------------------------------------------ | ------------------------------------------------------------------ |
| models/errors/ErrorResponse                                        | 404                                                                | application/json                                                   |
| models/errors/BackendSrcExemptionsResponsesValidationErrorResponse | 422                                                                | application/json                                                   |
| models/errors/ErrorResponse                                        | 500                                                                | application/json                                                   |
| models/errors/APIException                                         | 4XX, 5XX                                                           | \*/\*                                                              |

## getAttachments

The Get Attachments for Exemption API retrieves all
    attachments associated with a specific exemption.
    This is used to view and manage supporting documents
    like exemption certificates uploaded for a particular exemption record.

### Example Usage

<!-- UsageSnippet language="java" operationID="get_attachments_for_exemption_v1_exemptions__exemption_id__attachments_get" method="get" path="/v1/exemptions/{exemption_id}/attachments" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.errors.BackendSrcExemptionsResponsesValidationErrorResponse;
import com.kintsugi.taxplatform.models.errors.ErrorResponse;
import com.kintsugi.taxplatform.models.operations.GetAttachmentsForExemptionV1ExemptionsExemptionIdAttachmentsGetResponse;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorResponse, BackendSrcExemptionsResponsesValidationErrorResponse, Exception {

        SDK sdk = SDK.builder()
                .apiKeyHeader(System.getenv().getOrDefault("API_KEY_HEADER", ""))
            .build();

        GetAttachmentsForExemptionV1ExemptionsExemptionIdAttachmentsGetResponse res = sdk.exemptions().getAttachments()
                .exemptionId("<id>")
                .xOrganizationId("org_12345")
                .call();

        if (res.response200GetAttachmentsForExemptionV1ExemptionsExemptionIdAttachmentsGet().isPresent()) {
            System.out.println(res.response200GetAttachmentsForExemptionV1ExemptionsExemptionIdAttachmentsGet().get());
        }
    }
}
```

### Parameters

| Parameter                                                                              | Type                                                                                   | Required                                                                               | Description                                                                            | Example                                                                                |
| -------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| `exemptionId`                                                                          | *String*                                                                               | :heavy_check_mark:                                                                     | The unique identifier for the exemption<br/>        whose attachments are being retrieved. |                                                                                        |
| `xOrganizationId`                                                                      | *Optional\<String>*                                                                    | :heavy_check_mark:                                                                     | The unique identifier for the organization making the request                          | org_12345                                                                              |

### Response

**[GetAttachmentsForExemptionV1ExemptionsExemptionIdAttachmentsGetResponse](../../models/operations/GetAttachmentsForExemptionV1ExemptionsExemptionIdAttachmentsGetResponse.md)**

### Errors

| Error Type                                                         | Status Code                                                        | Content Type                                                       |
| ------------------------------------------------------------------ | ------------------------------------------------------------------ | ------------------------------------------------------------------ |
| models/errors/ErrorResponse                                        | 401                                                                | application/json                                                   |
| models/errors/BackendSrcExemptionsResponsesValidationErrorResponse | 422                                                                | application/json                                                   |
| models/errors/APIException                                         | 4XX, 5XX                                                           | \*/\*                                                              |

## uploadCertificate

The Upload Exemption Certificate API allows you
    to upload a file attachment (e.g., exemption certificate) for a specific exemption.
    This is primarily used to associate supporting documents with an exemption record
    to ensure compliance and facilitate verification.

### Example Usage

<!-- UsageSnippet language="java" operationID="upload_exemption_certificate_v1_exemptions__exemption_id__attachments_post" method="post" path="/v1/exemptions/{exemption_id}/attachments" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.components.BodyUploadExemptionCertificateV1ExemptionsExemptionIdAttachmentsPost;
import com.kintsugi.taxplatform.models.components.BodyUploadExemptionCertificateV1ExemptionsExemptionIdAttachmentsPostFile;
import com.kintsugi.taxplatform.models.errors.BackendSrcExemptionsResponsesValidationErrorResponse;
import com.kintsugi.taxplatform.models.errors.ErrorResponse;
import com.kintsugi.taxplatform.models.operations.UploadExemptionCertificateV1ExemptionsExemptionIdAttachmentsPostResponse;
import com.kintsugi.taxplatform.utils.Utils;
import java.io.FileInputStream;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorResponse, BackendSrcExemptionsResponsesValidationErrorResponse, Exception {

        SDK sdk = SDK.builder()
                .apiKeyHeader(System.getenv().getOrDefault("API_KEY_HEADER", ""))
            .build();

        UploadExemptionCertificateV1ExemptionsExemptionIdAttachmentsPostResponse res = sdk.exemptions().uploadCertificate()
                .exemptionId("<id>")
                .xOrganizationId("org_12345")
                .bodyUploadExemptionCertificateV1ExemptionsExemptionIdAttachmentsPost(BodyUploadExemptionCertificateV1ExemptionsExemptionIdAttachmentsPost.builder()
                    .file(BodyUploadExemptionCertificateV1ExemptionsExemptionIdAttachmentsPostFile.builder()
                        .fileName("example.file")
                        .content(Utils.readBytesAndClose(new FileInputStream("example.file")))
                        .build())
                    .build())
                .call();

    }
}
```

### Parameters

| Parameter                                                                                                                                                               | Type                                                                                                                                                                    | Required                                                                                                                                                                | Description                                                                                                                                                             | Example                                                                                                                                                                 |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `exemptionId`                                                                                                                                                           | *String*                                                                                                                                                                | :heavy_check_mark:                                                                                                                                                      | The unique identifier for the exemption to which the attachment will be associated.                                                                                     |                                                                                                                                                                         |
| `xOrganizationId`                                                                                                                                                       | *Optional\<String>*                                                                                                                                                     | :heavy_check_mark:                                                                                                                                                      | The unique identifier for the organization making the request                                                                                                           | org_12345                                                                                                                                                               |
| `bodyUploadExemptionCertificateV1ExemptionsExemptionIdAttachmentsPost`                                                                                                  | [BodyUploadExemptionCertificateV1ExemptionsExemptionIdAttachmentsPost](../../models/components/BodyUploadExemptionCertificateV1ExemptionsExemptionIdAttachmentsPost.md) | :heavy_check_mark:                                                                                                                                                      | N/A                                                                                                                                                                     |                                                                                                                                                                         |

### Response

**[UploadExemptionCertificateV1ExemptionsExemptionIdAttachmentsPostResponse](../../models/operations/UploadExemptionCertificateV1ExemptionsExemptionIdAttachmentsPostResponse.md)**

### Errors

| Error Type                                                         | Status Code                                                        | Content Type                                                       |
| ------------------------------------------------------------------ | ------------------------------------------------------------------ | ------------------------------------------------------------------ |
| models/errors/ErrorResponse                                        | 401                                                                | application/json                                                   |
| models/errors/BackendSrcExemptionsResponsesValidationErrorResponse | 422                                                                | application/json                                                   |
| models/errors/ErrorResponse                                        | 500                                                                | application/json                                                   |
| models/errors/APIException                                         | 4XX, 5XX                                                           | \*/\*                                                              |
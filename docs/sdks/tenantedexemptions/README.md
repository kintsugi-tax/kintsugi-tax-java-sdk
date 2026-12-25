# Tenanted.Exemptions

## Overview

### Available Operations

* [createExemptionExemptionsPost](#createexemptionexemptionspost) - Create an exemption
* [listExemptionsExemptionsGet](#listexemptionsexemptionsget) - List exemptions
* [getExemptionExemptionsExemptionIdGet](#getexemptionexemptionsexemptionidget) - Get an exemption by id
* [updateExemptionExemptionsExemptionIdPatch](#updateexemptionexemptionsexemptionidpatch) - Update an exemption
* [archiveExemptionExemptionsExemptionIdDelete](#archiveexemptionexemptionsexemptioniddelete) - Archive an exemption
* [uploadExemptionCertificateExemptionsExemptionIdCertificatesPost](#uploadexemptioncertificateexemptionsexemptionidcertificatespost) - Upload an exemption certificate
* [downloadExemptionCertificateExemptionsExemptionIdCertificatesCertificateIdGet](#downloadexemptioncertificateexemptionsexemptionidcertificatescertificateidget) - Download an exemption certificate

## createExemptionExemptionsPost

Create an exemption in the resolved organization. `customerId` is required and must belong to that organization; so must `transactionId` when you send one. `source` is not accepted on the body: an exemption created through this API is always recorded with source API. ARCHIVED is not an accepted `status` here; an archived exemption is absent from every read on this API.

### Example Usage

<!-- UsageSnippet language="java" operationID="create_exemption_exemptions_post" method="post" path="/exemptions" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.CreateExemptionExemptionsPostRequest;
import com.kintsugi.taxplatform.models.operations.CreateExemptionExemptionsPostResponse;
import com.kintsugi.taxplatform.models.tenanted.*;
import java.lang.Exception;
import java.time.LocalDate;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        CreateExemptionExemptionsPostRequest req = CreateExemptionExemptionsPostRequest.builder()
                .exemptionCreate(ExemptionCreate.builder()
                    .publicExemptionTypeEnum(PublicExemptionTypeEnum.CUSTOMER)
                    .startDate(LocalDate.parse("2026-01-01"))
                    .customerId("cust_2mNpQr7Ls8f3k")
                    .jurisdictionUsePercent("25.00")
                    .endDate(LocalDate.parse("2026-12-31"))
                    .countryCode("US")
                    .jurisdiction("CA")
                    .fein("12-3456789")
                    .salesTaxId("ST-98765")
                    .build())
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        CreateExemptionExemptionsPostResponse res = sdk.tenanted().exemptions().createExemptionExemptionsPost()
                .request(req)
                .security(CreateExemptionExemptionsPostSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.exemption().isPresent()) {
            System.out.println(res.exemption().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                        | Type                                                                                                                                             | Required                                                                                                                                         | Description                                                                                                                                      |
| ------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| `request`                                                                                                                                        | [CreateExemptionExemptionsPostRequest](../../models/operations/CreateExemptionExemptionsPostRequest.md)                                          | :heavy_check_mark:                                                                                                                               | The request object to use for the request.                                                                                                       |
| `security`                                                                                                                                       | [com.kintsugi.taxplatform.models.tenanted.CreateExemptionExemptionsPostSecurity](../../models/tenanted/CreateExemptionExemptionsPostSecurity.md) | :heavy_check_mark:                                                                                                                               | The security requirements to use for the request.                                                                                                |

### Response

**[CreateExemptionExemptionsPostResponse](../../models/operations/CreateExemptionExemptionsPostResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## listExemptionsExemptionsGet

List exemptions, keyset-paginated. Covers every organization your credential owns; send an `Organization-Id`, `Connection-Id` or `Entity-Id` selector to narrow to one. Filter to one customer's exemptions with `customerId`, and to a country, jurisdiction, validity start or end date, connection, or a customer name / email substring with the matching parameter. Pass `sort` and `order` to order the list; omit `sort` to keep the default order. `sort=customerName` orders by the owning customer's name. Pass `expand=customer` to embed the owning customer's `companyName` and `customerName` under `customer` on each row. Pass `limit` and the opaque `cursor` from a prior response's `nextCursor` or `previousCursor` to page; `hasMore` and `hasPrevious` report whether a page exists that way. Archived exemptions are excluded. A cursor is only valid for the sort, the filters AND the organization scope it was issued under, including any selector header: change any of them and start again from the first page. `expand` does not affect which exemptions are returned, so a cursor stays valid whether or not you pass it.

### Example Usage

<!-- UsageSnippet language="java" operationID="list_exemptions_exemptions_get" method="get" path="/exemptions" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.ListExemptionsExemptionsGetRequest;
import com.kintsugi.taxplatform.models.operations.ListExemptionsExemptionsGetResponse;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import com.kintsugi.taxplatform.models.tenanted.ListExemptionsExemptionsGetSecurity;
import java.lang.Exception;
import java.time.LocalDate;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        ListExemptionsExemptionsGetRequest req = ListExemptionsExemptionsGetRequest.builder()
                .status("ACTIVE,EXPIRED")
                .exemptionType("customer,wholesale")
                .country("US,CA")
                .jurisdiction("CA")
                .startDate(LocalDate.parse("2026-01-01"))
                .endDate(LocalDate.parse("2026-12-31"))
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        ListExemptionsExemptionsGetResponse res = sdk.tenanted().exemptions().listExemptionsExemptionsGet()
                .request(req)
                .security(ListExemptionsExemptionsGetSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.exemptionPage().isPresent()) {
            System.out.println(res.exemptionPage().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                    | Type                                                                                                                                         | Required                                                                                                                                     | Description                                                                                                                                  |
| -------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                    | [ListExemptionsExemptionsGetRequest](../../models/operations/ListExemptionsExemptionsGetRequest.md)                                          | :heavy_check_mark:                                                                                                                           | The request object to use for the request.                                                                                                   |
| `security`                                                                                                                                   | [com.kintsugi.taxplatform.models.tenanted.ListExemptionsExemptionsGetSecurity](../../models/tenanted/ListExemptionsExemptionsGetSecurity.md) | :heavy_check_mark:                                                                                                                           | The security requirements to use for the request.                                                                                            |

### Response

**[ListExemptionsExemptionsGetResponse](../../models/operations/ListExemptionsExemptionsGetResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## getExemptionExemptionsExemptionIdGet

Fetch a single exemption by id. Searched across every organization your credential owns, so no selector is needed for a known id. Pass `expand=customer` to embed the owning customer's `companyName` and `customerName` under `customer`. Returns 404 if the exemption does not exist, is archived, or belongs to an organization your credential cannot access, so the API never confirms an id exists.

### Example Usage

<!-- UsageSnippet language="java" operationID="get_exemption_exemptions__exemption_id__get" method="get" path="/exemptions/{exemption_id}" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.GetExemptionExemptionsExemptionIdGetRequest;
import com.kintsugi.taxplatform.models.operations.GetExemptionExemptionsExemptionIdGetResponse;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import com.kintsugi.taxplatform.models.tenanted.GetExemptionExemptionsExemptionIdGetSecurity;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        GetExemptionExemptionsExemptionIdGetRequest req = GetExemptionExemptionsExemptionIdGetRequest.builder()
                .exemptionId("<id>")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        GetExemptionExemptionsExemptionIdGetResponse res = sdk.tenanted().exemptions().getExemptionExemptionsExemptionIdGet()
                .request(req)
                .security(GetExemptionExemptionsExemptionIdGetSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.exemption().isPresent()) {
            System.out.println(res.exemption().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                      | Type                                                                                                                                                           | Required                                                                                                                                                       | Description                                                                                                                                                    |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                                      | [GetExemptionExemptionsExemptionIdGetRequest](../../models/operations/GetExemptionExemptionsExemptionIdGetRequest.md)                                          | :heavy_check_mark:                                                                                                                                             | The request object to use for the request.                                                                                                                     |
| `security`                                                                                                                                                     | [com.kintsugi.taxplatform.models.tenanted.GetExemptionExemptionsExemptionIdGetSecurity](../../models/tenanted/GetExemptionExemptionsExemptionIdGetSecurity.md) | :heavy_check_mark:                                                                                                                                             | The security requirements to use for the request.                                                                                                              |

### Response

**[GetExemptionExemptionsExemptionIdGetResponse](../../models/operations/GetExemptionExemptionsExemptionIdGetResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## updateExemptionExemptionsExemptionIdPatch

Update an exemption in the resolved organization. Only the fields you send are applied, except `status` and `endDate`, which can also follow from other changes (see each field); send `endDate`, `fein` or `salesTaxId` as `null` to clear it. A Regular long-term MPU exemption cannot clear `endDate`. `customerId`, `exemptionType`, `countryCode` and `jurisdiction` cannot be changed, since they define which exemption this is: create a new exemption instead. Sending `reseller` as `true` on an ACTIVE exemption marks its customer a reseller, which can change the `exemptionType` of this and the customer's other active exemptions to `wholesale`. An exemption that is or becomes ACTIVE has the transactions it covers requeued for tax recalculation, which happens after this call returns.

### Example Usage

<!-- UsageSnippet language="java" operationID="update_exemption_exemptions__exemption_id__patch" method="patch" path="/exemptions/{exemption_id}" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.UpdateExemptionExemptionsExemptionIdPatchRequest;
import com.kintsugi.taxplatform.models.operations.UpdateExemptionExemptionsExemptionIdPatchResponse;
import com.kintsugi.taxplatform.models.tenanted.*;
import java.lang.Exception;
import java.time.LocalDate;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        UpdateExemptionExemptionsExemptionIdPatchRequest req = UpdateExemptionExemptionsExemptionIdPatchRequest.builder()
                .exemptionId("<id>")
                .exemptionUpdate(ExemptionUpdate.builder()
                    .startDate(LocalDate.parse("2026-01-01"))
                    .endDate(LocalDate.parse("2026-12-31"))
                    .fein("12-3456789")
                    .salesTaxId("ST-98765")
                    .build())
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        UpdateExemptionExemptionsExemptionIdPatchResponse res = sdk.tenanted().exemptions().updateExemptionExemptionsExemptionIdPatch()
                .request(req)
                .security(UpdateExemptionExemptionsExemptionIdPatchSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.exemption().isPresent()) {
            System.out.println(res.exemption().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                                | Type                                                                                                                                                                     | Required                                                                                                                                                                 | Description                                                                                                                                                              |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `request`                                                                                                                                                                | [UpdateExemptionExemptionsExemptionIdPatchRequest](../../models/operations/UpdateExemptionExemptionsExemptionIdPatchRequest.md)                                          | :heavy_check_mark:                                                                                                                                                       | The request object to use for the request.                                                                                                                               |
| `security`                                                                                                                                                               | [com.kintsugi.taxplatform.models.tenanted.UpdateExemptionExemptionsExemptionIdPatchSecurity](../../models/tenanted/UpdateExemptionExemptionsExemptionIdPatchSecurity.md) | :heavy_check_mark:                                                                                                                                                       | The security requirements to use for the request.                                                                                                                        |

### Response

**[UpdateExemptionExemptionsExemptionIdPatchResponse](../../models/operations/UpdateExemptionExemptionsExemptionIdPatchResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## archiveExemptionExemptionsExemptionIdDelete

Archive an exemption in the resolved organization. Archiving is a soft delete: the exemption is retained but removed from this API, so afterwards it is absent from `GET /exemptions` and returns 404 from every read and write, and it stops being applied by tax calculation. Returns 404 if the exemption does not exist, is already archived, or belongs to an organization your credential cannot access.

### Example Usage

<!-- UsageSnippet language="java" operationID="archive_exemption_exemptions__exemption_id__delete" method="delete" path="/exemptions/{exemption_id}" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.ArchiveExemptionExemptionsExemptionIdDeleteRequest;
import com.kintsugi.taxplatform.models.operations.ArchiveExemptionExemptionsExemptionIdDeleteResponse;
import com.kintsugi.taxplatform.models.tenanted.ArchiveExemptionExemptionsExemptionIdDeleteSecurity;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        ArchiveExemptionExemptionsExemptionIdDeleteRequest req = ArchiveExemptionExemptionsExemptionIdDeleteRequest.builder()
                .exemptionId("<id>")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        ArchiveExemptionExemptionsExemptionIdDeleteResponse res = sdk.tenanted().exemptions().archiveExemptionExemptionsExemptionIdDelete()
                .request(req)
                .security(ArchiveExemptionExemptionsExemptionIdDeleteSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        // handle response
    }
}
```

### Parameters

| Parameter                                                                                                                                                                    | Type                                                                                                                                                                         | Required                                                                                                                                                                     | Description                                                                                                                                                                  |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                                                    | [ArchiveExemptionExemptionsExemptionIdDeleteRequest](../../models/operations/ArchiveExemptionExemptionsExemptionIdDeleteRequest.md)                                          | :heavy_check_mark:                                                                                                                                                           | The request object to use for the request.                                                                                                                                   |
| `security`                                                                                                                                                                   | [com.kintsugi.taxplatform.models.tenanted.ArchiveExemptionExemptionsExemptionIdDeleteSecurity](../../models/tenanted/ArchiveExemptionExemptionsExemptionIdDeleteSecurity.md) | :heavy_check_mark:                                                                                                                                                           | The security requirements to use for the request.                                                                                                                            |

### Response

**[ArchiveExemptionExemptionsExemptionIdDeleteResponse](../../models/operations/ArchiveExemptionExemptionsExemptionIdDeleteResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## uploadExemptionCertificateExemptionsExemptionIdCertificatesPost

Attach a certificate document to an exemption in the resolved organization, as `multipart/form-data` with the file in the `file` part. The file must be a PDF and at most 10 MB. Returns the stored certificate's metadata; fetch its bytes with `GET /exemptions/{exemptionId}/certificates/{certificateId}`. Returns 404 if the exemption does not exist, is archived, or belongs to an organization your credential cannot access.

### Example Usage

<!-- UsageSnippet language="java" operationID="upload_exemption_certificate_exemptions__exemption_id__certificates_post" method="post" path="/exemptions/{exemption_id}/certificates" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.UploadExemptionCertificateExemptionsExemptionIdCertificatesPostRequest;
import com.kintsugi.taxplatform.models.operations.UploadExemptionCertificateExemptionsExemptionIdCertificatesPostResponse;
import com.kintsugi.taxplatform.models.tenanted.*;
import com.kintsugi.taxplatform.utils.Utils;
import java.io.FileInputStream;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        UploadExemptionCertificateExemptionsExemptionIdCertificatesPostRequest req = UploadExemptionCertificateExemptionsExemptionIdCertificatesPostRequest.builder()
                .exemptionId("<id>")
                .bodyUploadExemptionCertificateExemptionsExemptionIdCertificatesPost(BodyUploadExemptionCertificateExemptionsExemptionIdCertificatesPost.builder()
                    .file(BodyUploadExemptionCertificateExemptionsExemptionIdCertificatesPostFile.builder()
                        .fileName("example.file")
                        .content(Utils.readBytesAndClose(new FileInputStream("example.file")))
                        .build())
                    .build())
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        UploadExemptionCertificateExemptionsExemptionIdCertificatesPostResponse res = sdk.tenanted().exemptions().uploadExemptionCertificateExemptionsExemptionIdCertificatesPost()
                .request(req)
                .security(UploadExemptionCertificateExemptionsExemptionIdCertificatesPostSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

    }
}
```

### Parameters

| Parameter                                                                                                                                                                                                            | Type                                                                                                                                                                                                                 | Required                                                                                                                                                                                                             | Description                                                                                                                                                                                                          |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                                                                                            | [UploadExemptionCertificateExemptionsExemptionIdCertificatesPostRequest](../../models/operations/UploadExemptionCertificateExemptionsExemptionIdCertificatesPostRequest.md)                                          | :heavy_check_mark:                                                                                                                                                                                                   | The request object to use for the request.                                                                                                                                                                           |
| `security`                                                                                                                                                                                                           | [com.kintsugi.taxplatform.models.tenanted.UploadExemptionCertificateExemptionsExemptionIdCertificatesPostSecurity](../../models/tenanted/UploadExemptionCertificateExemptionsExemptionIdCertificatesPostSecurity.md) | :heavy_check_mark:                                                                                                                                                                                                   | The security requirements to use for the request.                                                                                                                                                                    |

### Response

**[UploadExemptionCertificateExemptionsExemptionIdCertificatesPostResponse](../../models/operations/UploadExemptionCertificateExemptionsExemptionIdCertificatesPostResponse.md)**

### Errors

| Error Type                        | Status Code                       | Content Type                      |
| --------------------------------- | --------------------------------- | --------------------------------- |
| models/errors/ErrorEnvelope       | 400, 401, 403, 404, 409, 413, 422 | application/json                  |
| models/errors/APIException        | 4XX, 5XX                          | \*/\*                             |

## downloadExemptionCertificateExemptionsExemptionIdCertificatesCertificateIdGet

Return a certificate's metadata and a short-lived URL to download its bytes. Searched across every organization your credential owns, so no selector is needed for a known id. Fetch `downloadUrl` directly with a GET; it expires after `expiresInSeconds`. Returns 404 if the exemption or the certificate does not exist, is archived, or belongs to an organization your credential cannot access, or if the certificate is not attached to this exemption.

### Example Usage

<!-- UsageSnippet language="java" operationID="download_exemption_certificate_exemptions__exemption_id__certificates__certificate_id__get" method="get" path="/exemptions/{exemption_id}/certificates/{certificate_id}" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.DownloadExemptionCertificateExemptionsExemptionIdCertificatesCertificateIdGetRequest;
import com.kintsugi.taxplatform.models.operations.DownloadExemptionCertificateExemptionsExemptionIdCertificatesCertificateIdGetResponse;
import com.kintsugi.taxplatform.models.tenanted.DownloadExemptionCertificateExemptionsExemptionIdCertificatesCertificateIdGetSecurity;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        DownloadExemptionCertificateExemptionsExemptionIdCertificatesCertificateIdGetRequest req = DownloadExemptionCertificateExemptionsExemptionIdCertificatesCertificateIdGetRequest.builder()
                .exemptionId("<id>")
                .certificateId("<id>")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        DownloadExemptionCertificateExemptionsExemptionIdCertificatesCertificateIdGetResponse res = sdk.tenanted().exemptions().downloadExemptionCertificateExemptionsExemptionIdCertificatesCertificateIdGet()
                .request(req)
                .security(DownloadExemptionCertificateExemptionsExemptionIdCertificatesCertificateIdGetSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.exemptionCertificateDownload().isPresent()) {
            System.out.println(res.exemptionCertificateDownload().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                                                                                                        | Type                                                                                                                                                                                                                                             | Required                                                                                                                                                                                                                                         | Description                                                                                                                                                                                                                                      |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `request`                                                                                                                                                                                                                                        | [DownloadExemptionCertificateExemptionsExemptionIdCertificatesCertificateIdGetRequest](../../models/operations/DownloadExemptionCertificateExemptionsExemptionIdCertificatesCertificateIdGetRequest.md)                                          | :heavy_check_mark:                                                                                                                                                                                                                               | The request object to use for the request.                                                                                                                                                                                                       |
| `security`                                                                                                                                                                                                                                       | [com.kintsugi.taxplatform.models.tenanted.DownloadExemptionCertificateExemptionsExemptionIdCertificatesCertificateIdGetSecurity](../../models/tenanted/DownloadExemptionCertificateExemptionsExemptionIdCertificatesCertificateIdGetSecurity.md) | :heavy_check_mark:                                                                                                                                                                                                                               | The security requirements to use for the request.                                                                                                                                                                                                |

### Response

**[DownloadExemptionCertificateExemptionsExemptionIdCertificatesCertificateIdGetResponse](../../models/operations/DownloadExemptionCertificateExemptionsExemptionIdCertificatesCertificateIdGetResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |
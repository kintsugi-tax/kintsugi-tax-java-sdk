# Tenanted.Registrations

## Overview

### Available Operations

* [getRegistrationJurisdictionFieldsRegistrationJurisdictionFieldsGet](#getregistrationjurisdictionfieldsregistrationjurisdictionfieldsget) - Get a jurisdiction's registration form
* [listRegistrationJurisdictionsRegistrationJurisdictionsGet](#listregistrationjurisdictionsregistrationjurisdictionsget) - List registration jurisdictions
* [listRegistrationsRegistrationsGet](#listregistrationsregistrationsget) - List registrations
* [createRegistrationRegistrationsPost](#createregistrationregistrationspost) - Create a registration
* [getRegistrationRegistrationsRegistrationIdGet](#getregistrationregistrationsregistrationidget) - Get a registration by id
* [updateRegistrationRegistrationsRegistrationIdPatch](#updateregistrationregistrationsregistrationidpatch) - Update a registration
* [uploadRegistrationAttachmentRegistrationsRegistrationIdAttachmentsPost](#uploadregistrationattachmentregistrationsregistrationidattachmentspost) - Upload an attachment for a registration
* [deregisterRegistrationRegistrationsRegistrationIdDeregisterPost](#deregisterregistrationregistrationsregistrationidderegisterpost) - Deregister a registration
* [listRegistrationOssCountriesRegistrationsRegistrationIdOssCountriesGet](#listregistrationosscountriesregistrationsregistrationidosscountriesget) - List a registration's OSS countries

## getRegistrationJurisdictionFieldsRegistrationJurisdictionFieldsGet

Return the fields a jurisdiction requires on a registration: a JSON Schema plus UI metadata for rendering the form. This is reference data shared by every organization, but a valid credential is still required. The schema's property names match the `jurisdictionSpecificFields` you send on a registration create. When the jurisdiction needs no jurisdiction-specific fields, `defaultForm` is `true`, the schema is an empty object and `metadata` is `null`.

### Example Usage

<!-- UsageSnippet language="java" operationID="get_registration_jurisdiction_fields_registration_jurisdiction_fields_get" method="get" path="/registration-jurisdiction-fields" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.GetRegistrationJurisdictionFieldsRegistrationJurisdictionFieldsGetRequest;
import com.kintsugi.taxplatform.models.operations.GetRegistrationJurisdictionFieldsRegistrationJurisdictionFieldsGetResponse;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import com.kintsugi.taxplatform.models.tenanted.GetRegistrationJurisdictionFieldsRegistrationJurisdictionFieldsGetSecurity;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        GetRegistrationJurisdictionFieldsRegistrationJurisdictionFieldsGetRequest req = GetRegistrationJurisdictionFieldsRegistrationJurisdictionFieldsGetRequest.builder()
                .countryCode("US")
                .stateCode("AL")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        GetRegistrationJurisdictionFieldsRegistrationJurisdictionFieldsGetResponse res = sdk.tenanted().registrations().getRegistrationJurisdictionFieldsRegistrationJurisdictionFieldsGet()
                .request(req)
                .security(GetRegistrationJurisdictionFieldsRegistrationJurisdictionFieldsGetSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.jurisdictionFields().isPresent()) {
            System.out.println(res.jurisdictionFields().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                                                                                  | Type                                                                                                                                                                                                                       | Required                                                                                                                                                                                                                   | Description                                                                                                                                                                                                                |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                                                                                                  | [GetRegistrationJurisdictionFieldsRegistrationJurisdictionFieldsGetRequest](../../models/operations/GetRegistrationJurisdictionFieldsRegistrationJurisdictionFieldsGetRequest.md)                                          | :heavy_check_mark:                                                                                                                                                                                                         | The request object to use for the request.                                                                                                                                                                                 |
| `security`                                                                                                                                                                                                                 | [com.kintsugi.taxplatform.models.tenanted.GetRegistrationJurisdictionFieldsRegistrationJurisdictionFieldsGetSecurity](../../models/tenanted/GetRegistrationJurisdictionFieldsRegistrationJurisdictionFieldsGetSecurity.md) | :heavy_check_mark:                                                                                                                                                                                                         | The security requirements to use for the request.                                                                                                                                                                          |

### Response

**[GetRegistrationJurisdictionFieldsRegistrationJurisdictionFieldsGetResponse](../../models/operations/GetRegistrationJurisdictionFieldsRegistrationJurisdictionFieldsGetResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## listRegistrationJurisdictionsRegistrationJurisdictionsGet

List the country/state jurisdictions your organizations hold registrations in. Covers every organization your credential owns; send an `Organization-Id`, `Connection-Id` or `Entity-Id` header to narrow to one. The whole set is returned in one response. `status` takes a comma-separated list and keeps only jurisdictions with a registration in one of those statuses; omit it to include every status.

### Example Usage

<!-- UsageSnippet language="java" operationID="list_registration_jurisdictions_registration_jurisdictions_get" method="get" path="/registration-jurisdictions" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.ListRegistrationJurisdictionsRegistrationJurisdictionsGetRequest;
import com.kintsugi.taxplatform.models.operations.ListRegistrationJurisdictionsRegistrationJurisdictionsGetResponse;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import com.kintsugi.taxplatform.models.tenanted.ListRegistrationJurisdictionsRegistrationJurisdictionsGetSecurity;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        ListRegistrationJurisdictionsRegistrationJurisdictionsGetRequest req = ListRegistrationJurisdictionsRegistrationJurisdictionsGetRequest.builder()
                .status("REGISTERED,PROCESSING")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        ListRegistrationJurisdictionsRegistrationJurisdictionsGetResponse res = sdk.tenanted().registrations().listRegistrationJurisdictionsRegistrationJurisdictionsGet()
                .request(req)
                .security(ListRegistrationJurisdictionsRegistrationJurisdictionsGetSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.registrationJurisdictionList().isPresent()) {
            System.out.println(res.registrationJurisdictionList().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                                                                | Type                                                                                                                                                                                                     | Required                                                                                                                                                                                                 | Description                                                                                                                                                                                              |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                                                                                | [ListRegistrationJurisdictionsRegistrationJurisdictionsGetRequest](../../models/operations/ListRegistrationJurisdictionsRegistrationJurisdictionsGetRequest.md)                                          | :heavy_check_mark:                                                                                                                                                                                       | The request object to use for the request.                                                                                                                                                               |
| `security`                                                                                                                                                                                               | [com.kintsugi.taxplatform.models.tenanted.ListRegistrationJurisdictionsRegistrationJurisdictionsGetSecurity](../../models/tenanted/ListRegistrationJurisdictionsRegistrationJurisdictionsGetSecurity.md) | :heavy_check_mark:                                                                                                                                                                                       | The security requirements to use for the request.                                                                                                                                                        |

### Response

**[ListRegistrationJurisdictionsRegistrationJurisdictionsGetResponse](../../models/operations/ListRegistrationJurisdictionsRegistrationJurisdictionsGetResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## listRegistrationsRegistrationsGet

List tax registrations, keyset-paginated. Covers every organization your credential owns; send an `Organization-Id`, `Connection-Id` or `Entity-Id` selector to narrow to one. Every filter takes a comma-separated list and matches any of the values you send. Pass `limit` and the opaque `cursor` from a prior response's `nextCursor` or `previousCursor` to page; `hasMore` and `hasPrevious` report whether a page exists that way. Pass `sort` and `order` to order the list; omit `sort` to keep the default order. None of the sort keys is index-backed, so sorting a large organization's registrations sorts the whole matching set. A cursor is only valid for the sort, the filters AND the organization scope it was issued under, including any selector header: change any of them and start again from the first page.

### Example Usage

<!-- UsageSnippet language="java" operationID="list_registrations_registrations_get" method="get" path="/registrations" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.ListRegistrationsRegistrationsGetRequest;
import com.kintsugi.taxplatform.models.operations.ListRegistrationsRegistrationsGetResponse;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import com.kintsugi.taxplatform.models.tenanted.ListRegistrationsRegistrationsGetSecurity;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        ListRegistrationsRegistrationsGetRequest req = ListRegistrationsRegistrationsGetRequest.builder()
                .status("REGISTERED,PROCESSING")
                .countryCode("US,CA")
                .stateCode("CA,NY")
                .filingFrequency("MONTHLY,QUARTERLY")
                .taxType("SALES_TAX,SALES_AND_USE_TAX")
                .managedBy("PARTNER")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        ListRegistrationsRegistrationsGetResponse res = sdk.tenanted().registrations().listRegistrationsRegistrationsGet()
                .request(req)
                .security(ListRegistrationsRegistrationsGetSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.registrationPage().isPresent()) {
            System.out.println(res.registrationPage().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                | Type                                                                                                                                                     | Required                                                                                                                                                 | Description                                                                                                                                              |
| -------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                                | [ListRegistrationsRegistrationsGetRequest](../../models/operations/ListRegistrationsRegistrationsGetRequest.md)                                          | :heavy_check_mark:                                                                                                                                       | The request object to use for the request.                                                                                                               |
| `security`                                                                                                                                               | [com.kintsugi.taxplatform.models.tenanted.ListRegistrationsRegistrationsGetSecurity](../../models/tenanted/ListRegistrationsRegistrationsGetSecurity.md) | :heavy_check_mark:                                                                                                                                       | The security requirements to use for the request.                                                                                                        |

### Response

**[ListRegistrationsRegistrationsGetResponse](../../models/operations/ListRegistrationsRegistrationsGetResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## createRegistrationRegistrationsPost

Register in one jurisdiction or record a registration you already hold. Send an `Organization-Id`, `Connection-Id` or `Entity-Id` header to say which organization it belongs to

`registrationImportType` chooses the kind of registration. REGULAR is the default and is a direct registration identified by `countryCode` and `stateCode`. OSS is an EU One Stop Shop scheme, identified by its member state instead. SST is the single Streamlined Sales Tax registration an organization may hold, covering the member states at once

DIRECT_REQUEST asks Kintsugi to obtain a registration you do not yet hold, rather than recording one you already have. Kintsugi resolves the jurisdiction from `countryCode`, `stateCode`, `taxType` and `locality`, opens the registration in PROCESSING for its team to complete, and requires a paid plan that includes managed registrations. A free plan is refused with 403 PLAN_UPGRADE_REQUIRED. A paid plan that does not include managed registrations is refused with 403 FORBIDDEN. A direct request for a use tax jurisdiction by an organization without Use Tax is refused with 403 PLAN_UPGRADE_REQUIRED

Use `POST /registration-preflights` first to see whether an existing registration would cover it

A REGULAR or OSS create can carry the portal sign-in you already hold: `username`, `password`, `securityQuestions`, and on REGULAR a `pin`. A REGULAR create can also carry `accessCode`, `signOnId`, `thirdPartyPassword` or `cdtfaThirdPartyAccessSecurityCode` inside `jurisdictionSpecificFields`, kept only by jurisdictions that ask for them. They are write-only. Sending a value in any of these, or in `thirdPartyPassphrase`, needs the access that `PATCH /registrations/{registrationId}/credentials` needs, else 403 FORBIDDEN, even where the value is not kept. Alabama and Kansas require some of these in `jurisdictionSpecificFields`, so sending that object for either always needs this access. A `null`, or an empty `securityQuestions` list, stores nothing and needs no extra access

An SST registration is write-only on this surface. It records the organization's Streamlined Sales Tax enrollment and sign-in, and unlike a REGULAR or OSS registration it is not returned by `GET /registrations/{registrationId}` or the list

### Example Usage

<!-- UsageSnippet language="java" operationID="create_registration_registrations_post" method="post" path="/registrations" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.*;
import com.kintsugi.taxplatform.models.tenanted.*;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        CreateRegistrationRegistrationsPostRequest req = CreateRegistrationRegistrationsPostRequest.builder()
                .requestBody(Body.of(SstRegistrationCreate.builder()
                    .username("Lloyd.Oberbrunner")
                    .password("oh7Iz3pasYnmlYe")
                    .build()))
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        CreateRegistrationRegistrationsPostResponse res = sdk.tenanted().registrations().createRegistrationRegistrationsPost()
                .request(req)
                .security(CreateRegistrationRegistrationsPostSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.registrationCreateResult().isPresent()) {
            System.out.println(res.registrationCreateResult().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                    | Type                                                                                                                                                         | Required                                                                                                                                                     | Description                                                                                                                                                  |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `request`                                                                                                                                                    | [CreateRegistrationRegistrationsPostRequest](../../models/operations/CreateRegistrationRegistrationsPostRequest.md)                                          | :heavy_check_mark:                                                                                                                                           | The request object to use for the request.                                                                                                                   |
| `security`                                                                                                                                                   | [com.kintsugi.taxplatform.models.tenanted.CreateRegistrationRegistrationsPostSecurity](../../models/tenanted/CreateRegistrationRegistrationsPostSecurity.md) | :heavy_check_mark:                                                                                                                                           | The security requirements to use for the request.                                                                                                            |

### Response

**[CreateRegistrationRegistrationsPostResponse](../../models/operations/CreateRegistrationRegistrationsPostResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/ErrorEnvelope  | 503                          | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## getRegistrationRegistrationsRegistrationIdGet

Fetch a single tax registration by id. Searched across every organization your credential owns, so no selector is needed for a known id. Returns 404 if the registration does not exist or belongs to an organization your credential cannot access, so the API never confirms an id exists.

### Example Usage

<!-- UsageSnippet language="java" operationID="get_registration_registrations__registration_id__get" method="get" path="/registrations/{registration_id}" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.GetRegistrationRegistrationsRegistrationIdGetRequest;
import com.kintsugi.taxplatform.models.operations.GetRegistrationRegistrationsRegistrationIdGetResponse;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import com.kintsugi.taxplatform.models.tenanted.GetRegistrationRegistrationsRegistrationIdGetSecurity;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        GetRegistrationRegistrationsRegistrationIdGetRequest req = GetRegistrationRegistrationsRegistrationIdGetRequest.builder()
                .registrationId("<id>")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        GetRegistrationRegistrationsRegistrationIdGetResponse res = sdk.tenanted().registrations().getRegistrationRegistrationsRegistrationIdGet()
                .request(req)
                .security(GetRegistrationRegistrationsRegistrationIdGetSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.registration().isPresent()) {
            System.out.println(res.registration().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                                        | Type                                                                                                                                                                             | Required                                                                                                                                                                         | Description                                                                                                                                                                      |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                                                        | [GetRegistrationRegistrationsRegistrationIdGetRequest](../../models/operations/GetRegistrationRegistrationsRegistrationIdGetRequest.md)                                          | :heavy_check_mark:                                                                                                                                                               | The request object to use for the request.                                                                                                                                       |
| `security`                                                                                                                                                                       | [com.kintsugi.taxplatform.models.tenanted.GetRegistrationRegistrationsRegistrationIdGetSecurity](../../models/tenanted/GetRegistrationRegistrationsRegistrationIdGetSecurity.md) | :heavy_check_mark:                                                                                                                                                               | The security requirements to use for the request.                                                                                                                                |

### Response

**[GetRegistrationRegistrationsRegistrationIdGetResponse](../../models/operations/GetRegistrationRegistrationsRegistrationIdGetResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## updateRegistrationRegistrationsRegistrationIdPatch

Update a registration. This is a partial update: a property you leave out is unchanged, and a date, timestamp or free-text property you send as `null` is cleared. `null` on `filingFrequency`, a boolean or another enum returns 422.

Where Kintsugi derives the first filing period, `createFilingsFrom` is recalculated when `filingFrequency` or `registrationDate` changes. Sending `createFilingsFrom` without changing either returns 400. Changing `registrationDate` to a date after the registration's saved deregistration closure date also returns 400.

Returns 404 if the registration does not exist or belongs to an organization your credential cannot access, so the API never confirms an id exists. The jurisdiction, the lifecycle status and the sign-in credentials are not editable here: a registration cannot be moved to another jurisdiction, and the other two are separate operations.

### Example Usage

<!-- UsageSnippet language="java" operationID="update_registration_registrations__registration_id__patch" method="patch" path="/registrations/{registration_id}" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.UpdateRegistrationRegistrationsRegistrationIdPatchRequest;
import com.kintsugi.taxplatform.models.operations.UpdateRegistrationRegistrationsRegistrationIdPatchResponse;
import com.kintsugi.taxplatform.models.tenanted.*;
import java.lang.Exception;
import java.time.LocalDate;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        UpdateRegistrationRegistrationsRegistrationIdPatchRequest req = UpdateRegistrationRegistrationsRegistrationIdPatchRequest.builder()
                .registrationId("<id>")
                .registrationUpdate(RegistrationUpdate.builder()
                    .registrationDate(LocalDate.parse("2026-01-01"))
                    .registrationEmail("tax@example.com")
                    .createFilingsFrom(LocalDate.parse("2026-01-01"))
                    .build())
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        UpdateRegistrationRegistrationsRegistrationIdPatchResponse res = sdk.tenanted().registrations().updateRegistrationRegistrationsRegistrationIdPatch()
                .request(req)
                .security(UpdateRegistrationRegistrationsRegistrationIdPatchSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.registration().isPresent()) {
            System.out.println(res.registration().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                                                  | Type                                                                                                                                                                                       | Required                                                                                                                                                                                   | Description                                                                                                                                                                                |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `request`                                                                                                                                                                                  | [UpdateRegistrationRegistrationsRegistrationIdPatchRequest](../../models/operations/UpdateRegistrationRegistrationsRegistrationIdPatchRequest.md)                                          | :heavy_check_mark:                                                                                                                                                                         | The request object to use for the request.                                                                                                                                                 |
| `security`                                                                                                                                                                                 | [com.kintsugi.taxplatform.models.tenanted.UpdateRegistrationRegistrationsRegistrationIdPatchSecurity](../../models/tenanted/UpdateRegistrationRegistrationsRegistrationIdPatchSecurity.md) | :heavy_check_mark:                                                                                                                                                                         | The security requirements to use for the request.                                                                                                                                          |

### Response

**[UpdateRegistrationRegistrationsRegistrationIdPatchResponse](../../models/operations/UpdateRegistrationRegistrationsRegistrationIdPatchResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## uploadRegistrationAttachmentRegistrationsRegistrationIdAttachmentsPost

Attach a file to a registration in the resolved organization, as `multipart/form-data` with the file in the `file` part. Any file type is accepted, up to 10 MB. Returns the stored attachment's metadata. Returns 404 if the registration does not exist or belongs to an organization your credential cannot access, and 413 if the file exceeds the size limit.

### Example Usage

<!-- UsageSnippet language="java" operationID="upload_registration_attachment_registrations__registration_id__attachments_post" method="post" path="/registrations/{registration_id}/attachments" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.UploadRegistrationAttachmentRegistrationsRegistrationIdAttachmentsPostRequest;
import com.kintsugi.taxplatform.models.operations.UploadRegistrationAttachmentRegistrationsRegistrationIdAttachmentsPostResponse;
import com.kintsugi.taxplatform.models.tenanted.*;
import com.kintsugi.taxplatform.utils.Utils;
import java.io.FileInputStream;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        UploadRegistrationAttachmentRegistrationsRegistrationIdAttachmentsPostRequest req = UploadRegistrationAttachmentRegistrationsRegistrationIdAttachmentsPostRequest.builder()
                .registrationId("<id>")
                .bodyUploadRegistrationAttachmentRegistrationsRegistrationIdAttachmentsPost(BodyUploadRegistrationAttachmentRegistrationsRegistrationIdAttachmentsPost.builder()
                    .file(BodyUploadRegistrationAttachmentRegistrationsRegistrationIdAttachmentsPostFile.builder()
                        .fileName("example.file")
                        .content(Utils.readBytesAndClose(new FileInputStream("example.file")))
                        .build())
                    .build())
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        UploadRegistrationAttachmentRegistrationsRegistrationIdAttachmentsPostResponse res = sdk.tenanted().registrations().uploadRegistrationAttachmentRegistrationsRegistrationIdAttachmentsPost()
                .request(req)
                .security(UploadRegistrationAttachmentRegistrationsRegistrationIdAttachmentsPostSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

    }
}
```

### Parameters

| Parameter                                                                                                                                                                                                                          | Type                                                                                                                                                                                                                               | Required                                                                                                                                                                                                                           | Description                                                                                                                                                                                                                        |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                                                                                                          | [UploadRegistrationAttachmentRegistrationsRegistrationIdAttachmentsPostRequest](../../models/operations/UploadRegistrationAttachmentRegistrationsRegistrationIdAttachmentsPostRequest.md)                                          | :heavy_check_mark:                                                                                                                                                                                                                 | The request object to use for the request.                                                                                                                                                                                         |
| `security`                                                                                                                                                                                                                         | [com.kintsugi.taxplatform.models.tenanted.UploadRegistrationAttachmentRegistrationsRegistrationIdAttachmentsPostSecurity](../../models/tenanted/UploadRegistrationAttachmentRegistrationsRegistrationIdAttachmentsPostSecurity.md) | :heavy_check_mark:                                                                                                                                                                                                                 | The security requirements to use for the request.                                                                                                                                                                                  |

### Response

**[UploadRegistrationAttachmentRegistrationsRegistrationIdAttachmentsPostResponse](../../models/operations/UploadRegistrationAttachmentRegistrationsRegistrationIdAttachmentsPostResponse.md)**

### Errors

| Error Type                        | Status Code                       | Content Type                      |
| --------------------------------- | --------------------------------- | --------------------------------- |
| models/errors/ErrorEnvelope       | 400, 401, 403, 404, 409, 413, 422 | application/json                  |
| models/errors/APIException        | 4XX, 5XX                          | \*/\*                             |

## deregisterRegistrationRegistrationsRegistrationIdDeregisterPost

Begin deregistering a registration, moving it into the DEREGISTERING lifecycle status. Send an `Organization-Id`, `Connection-Id` or `Entity-Id` selector to say which organization it belongs to. The body must include `closureDate`, `reason`, and `finalReturnAcknowledged`. It may also include `requestId`, a client-minted id for this confirm attempt stored on the audit row.

Returns 404 if the registration does not exist or belongs to an organization your credential cannot access, so the API never confirms an id exists. Returns 403 with code `partner_billing_setup_required` when a live partner-billed client still needs portfolio billing setup. Returns 409 if the registration is in a lifecycle status it cannot be deregistered from. Returns 400 if `closureDate` is before the registration date.

### Example Usage

<!-- UsageSnippet language="java" operationID="deregister_registration_registrations__registration_id__deregister_post" method="post" path="/registrations/{registration_id}/deregister" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.DeregisterRegistrationRegistrationsRegistrationIdDeregisterPostRequest;
import com.kintsugi.taxplatform.models.operations.DeregisterRegistrationRegistrationsRegistrationIdDeregisterPostResponse;
import com.kintsugi.taxplatform.models.tenanted.*;
import java.lang.Exception;
import java.time.LocalDate;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        DeregisterRegistrationRegistrationsRegistrationIdDeregisterPostRequest req = DeregisterRegistrationRegistrationsRegistrationIdDeregisterPostRequest.builder()
                .registrationId("<id>")
                .deregisterRegistrationRequest(DeregisterRegistrationRequest.builder()
                    .closureDate(LocalDate.parse("2026-02-15"))
                    .publicDeregistrationReasonEnum(PublicDeregistrationReasonEnum.CLOSING_NEXUS_IN_STATE)
                    .build())
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        DeregisterRegistrationRegistrationsRegistrationIdDeregisterPostResponse res = sdk.tenanted().registrations().deregisterRegistrationRegistrationsRegistrationIdDeregisterPost()
                .request(req)
                .security(DeregisterRegistrationRegistrationsRegistrationIdDeregisterPostSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.registration().isPresent()) {
            System.out.println(res.registration().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                                                                            | Type                                                                                                                                                                                                                 | Required                                                                                                                                                                                                             | Description                                                                                                                                                                                                          |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                                                                                            | [DeregisterRegistrationRegistrationsRegistrationIdDeregisterPostRequest](../../models/operations/DeregisterRegistrationRegistrationsRegistrationIdDeregisterPostRequest.md)                                          | :heavy_check_mark:                                                                                                                                                                                                   | The request object to use for the request.                                                                                                                                                                           |
| `security`                                                                                                                                                                                                           | [com.kintsugi.taxplatform.models.tenanted.DeregisterRegistrationRegistrationsRegistrationIdDeregisterPostSecurity](../../models/tenanted/DeregisterRegistrationRegistrationsRegistrationIdDeregisterPostSecurity.md) | :heavy_check_mark:                                                                                                                                                                                                   | The security requirements to use for the request.                                                                                                                                                                    |

### Response

**[DeregisterRegistrationRegistrationsRegistrationIdDeregisterPostResponse](../../models/operations/DeregisterRegistrationRegistrationsRegistrationIdDeregisterPostResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## listRegistrationOssCountriesRegistrationsRegistrationIdOssCountriesGet

List the EU member states an EU One Stop Shop registration covers. Searched across every organization your credential owns, so no selector is needed for a known id. Returns 404 if the registration does not exist or belongs to an organization your credential cannot access, so the API never confirms an id exists. A registration that is not an EU OSS scheme returns an empty list.

### Example Usage

<!-- UsageSnippet language="java" operationID="list_registration_oss_countries_registrations__registration_id__oss_countries_get" method="get" path="/registrations/{registration_id}/oss-countries" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.ListRegistrationOssCountriesRegistrationsRegistrationIdOssCountriesGetRequest;
import com.kintsugi.taxplatform.models.operations.ListRegistrationOssCountriesRegistrationsRegistrationIdOssCountriesGetResponse;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import com.kintsugi.taxplatform.models.tenanted.ListRegistrationOssCountriesRegistrationsRegistrationIdOssCountriesGetSecurity;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        ListRegistrationOssCountriesRegistrationsRegistrationIdOssCountriesGetRequest req = ListRegistrationOssCountriesRegistrationsRegistrationIdOssCountriesGetRequest.builder()
                .registrationId("<id>")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        ListRegistrationOssCountriesRegistrationsRegistrationIdOssCountriesGetResponse res = sdk.tenanted().registrations().listRegistrationOssCountriesRegistrationsRegistrationIdOssCountriesGet()
                .request(req)
                .security(ListRegistrationOssCountriesRegistrationsRegistrationIdOssCountriesGetSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.registrationOssCountryList().isPresent()) {
            System.out.println(res.registrationOssCountryList().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                                                                                          | Type                                                                                                                                                                                                                               | Required                                                                                                                                                                                                                           | Description                                                                                                                                                                                                                        |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                                                                                                          | [ListRegistrationOssCountriesRegistrationsRegistrationIdOssCountriesGetRequest](../../models/operations/ListRegistrationOssCountriesRegistrationsRegistrationIdOssCountriesGetRequest.md)                                          | :heavy_check_mark:                                                                                                                                                                                                                 | The request object to use for the request.                                                                                                                                                                                         |
| `security`                                                                                                                                                                                                                         | [com.kintsugi.taxplatform.models.tenanted.ListRegistrationOssCountriesRegistrationsRegistrationIdOssCountriesGetSecurity](../../models/tenanted/ListRegistrationOssCountriesRegistrationsRegistrationIdOssCountriesGetSecurity.md) | :heavy_check_mark:                                                                                                                                                                                                                 | The security requirements to use for the request.                                                                                                                                                                                  |

### Response

**[ListRegistrationOssCountriesRegistrationsRegistrationIdOssCountriesGetResponse](../../models/operations/ListRegistrationOssCountriesRegistrationsRegistrationIdOssCountriesGetResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |
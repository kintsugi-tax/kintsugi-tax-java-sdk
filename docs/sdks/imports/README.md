# Tenanted.Imports

## Overview

### Available Operations

* [getImportTemplateImportsTemplateGet](#getimporttemplateimportstemplateget) - Download a CSV import template
* [validateImportImportsValidatePost](#validateimportimportsvalidatepost) - Validate a CSV file
* [getImportImportsImportIdGet](#getimportimportsimportidget) - Get an import by id
* [getImportErrorFileImportsImportIdErrorFileGet](#getimporterrorfileimportsimportiderrorfileget) - Get a download link for an import's error artifact
* [ingestImportImportsImportIdIngestPost](#ingestimportimportsimportidingestpost) - Import the validated rows

## getImportTemplateImportsTemplateGet

Download the standard import template with the source column pre-filled.

### Example Usage

<!-- UsageSnippet language="java" operationID="get_import_template_imports_template_get" method="get" path="/imports/template" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.GetImportTemplateImportsTemplateGetRequest;
import com.kintsugi.taxplatform.models.operations.GetImportTemplateImportsTemplateGetResponse;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import com.kintsugi.taxplatform.models.tenanted.GetImportTemplateImportsTemplateGetSecurity;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        GetImportTemplateImportsTemplateGetRequest req = GetImportTemplateImportsTemplateGetRequest.builder()
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        GetImportTemplateImportsTemplateGetResponse res = sdk.tenanted().imports().getImportTemplateImportsTemplateGet()
                .request(req)
                .security(GetImportTemplateImportsTemplateGetSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        // handle response
    }
}
```

### Parameters

| Parameter                                                                                                                                                    | Type                                                                                                                                                         | Required                                                                                                                                                     | Description                                                                                                                                                  |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `request`                                                                                                                                                    | [GetImportTemplateImportsTemplateGetRequest](../../models/operations/GetImportTemplateImportsTemplateGetRequest.md)                                          | :heavy_check_mark:                                                                                                                                           | The request object to use for the request.                                                                                                                   |
| `security`                                                                                                                                                   | [com.kintsugi.taxplatform.models.tenanted.GetImportTemplateImportsTemplateGetSecurity](../../models/tenanted/GetImportTemplateImportsTemplateGetSecurity.md) | :heavy_check_mark:                                                                                                                                           | The security requirements to use for the request.                                                                                                            |

### Response

**[GetImportTemplateImportsTemplateGetResponse](../../models/operations/GetImportTemplateImportsTemplateGetResponse.md)**

### Errors

| Error Type                  | Status Code                 | Content Type                |
| --------------------------- | --------------------------- | --------------------------- |
| models/errors/ErrorEnvelope | 400, 401, 403, 404, 422     | application/json            |
| models/errors/APIException  | 4XX, 5XX                    | \*/\*                       |

## validateImportImportsValidatePost

Check a CSV file's contents before uploading it. Always answers 200; check `isValid` and `errors` to see whether the file passed.

### Example Usage

<!-- UsageSnippet language="java" operationID="validate_import_imports_validate_post" method="post" path="/imports/validate" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.ValidateImportImportsValidatePostRequest;
import com.kintsugi.taxplatform.models.operations.ValidateImportImportsValidatePostResponse;
import com.kintsugi.taxplatform.models.tenanted.*;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        ValidateImportImportsValidatePostRequest req = ValidateImportImportsValidatePostRequest.builder()
                .importValidateRequest(ImportValidateRequest.builder()
                    .fileName("example.file")
                    .data("<value>")
                    .source("<value>")
                    .build())
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        ValidateImportImportsValidatePostResponse res = sdk.tenanted().imports().validateImportImportsValidatePost()
                .request(req)
                .security(ValidateImportImportsValidatePostSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.importValidationResult().isPresent()) {
            System.out.println(res.importValidationResult().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                | Type                                                                                                                                                     | Required                                                                                                                                                 | Description                                                                                                                                              |
| -------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                                | [ValidateImportImportsValidatePostRequest](../../models/operations/ValidateImportImportsValidatePostRequest.md)                                          | :heavy_check_mark:                                                                                                                                       | The request object to use for the request.                                                                                                               |
| `security`                                                                                                                                               | [com.kintsugi.taxplatform.models.tenanted.ValidateImportImportsValidatePostSecurity](../../models/tenanted/ValidateImportImportsValidatePostSecurity.md) | :heavy_check_mark:                                                                                                                                       | The security requirements to use for the request.                                                                                                        |

### Response

**[ValidateImportImportsValidatePostResponse](../../models/operations/ValidateImportImportsValidatePostResponse.md)**

### Errors

| Error Type                  | Status Code                 | Content Type                |
| --------------------------- | --------------------------- | --------------------------- |
| models/errors/ErrorEnvelope | 400, 401, 403, 404, 422     | application/json            |
| models/errors/APIException  | 4XX, 5XX                    | \*/\*                       |

## getImportImportsImportIdGet

Fetch a single import by id. Returns 404 if it does not exist or belongs to an organization your credential cannot access.

### Example Usage

<!-- UsageSnippet language="java" operationID="get_import_imports__import_id__get" method="get" path="/imports/{import_id}" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.GetImportImportsImportIdGetRequest;
import com.kintsugi.taxplatform.models.operations.GetImportImportsImportIdGetResponse;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import com.kintsugi.taxplatform.models.tenanted.GetImportImportsImportIdGetSecurity;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        GetImportImportsImportIdGetRequest req = GetImportImportsImportIdGetRequest.builder()
                .importId("<id>")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        GetImportImportsImportIdGetResponse res = sdk.tenanted().imports().getImportImportsImportIdGet()
                .request(req)
                .security(GetImportImportsImportIdGetSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.import_().isPresent()) {
            System.out.println(res.import_().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                    | Type                                                                                                                                         | Required                                                                                                                                     | Description                                                                                                                                  |
| -------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                    | [GetImportImportsImportIdGetRequest](../../models/operations/GetImportImportsImportIdGetRequest.md)                                          | :heavy_check_mark:                                                                                                                           | The request object to use for the request.                                                                                                   |
| `security`                                                                                                                                   | [com.kintsugi.taxplatform.models.tenanted.GetImportImportsImportIdGetSecurity](../../models/tenanted/GetImportImportsImportIdGetSecurity.md) | :heavy_check_mark:                                                                                                                           | The security requirements to use for the request.                                                                                            |

### Response

**[GetImportImportsImportIdGetResponse](../../models/operations/GetImportImportsImportIdGetResponse.md)**

### Errors

| Error Type                  | Status Code                 | Content Type                |
| --------------------------- | --------------------------- | --------------------------- |
| models/errors/ErrorEnvelope | 400, 401, 403, 404, 422     | application/json            |
| models/errors/APIException  | 4XX, 5XX                    | \*/\*                       |

## getImportErrorFileImportsImportIdErrorFileGet

Return download instructions for the validation or import error artifact. Pass `phase=import` for row-processing errors; validation errors are the default.

### Example Usage

<!-- UsageSnippet language="java" operationID="get_import_error_file_imports__import_id__error_file_get" method="get" path="/imports/{import_id}/error-file" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.GetImportErrorFileImportsImportIdErrorFileGetRequest;
import com.kintsugi.taxplatform.models.operations.GetImportErrorFileImportsImportIdErrorFileGetResponse;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import com.kintsugi.taxplatform.models.tenanted.GetImportErrorFileImportsImportIdErrorFileGetSecurity;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        GetImportErrorFileImportsImportIdErrorFileGetRequest req = GetImportErrorFileImportsImportIdErrorFileGetRequest.builder()
                .importId("<id>")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        GetImportErrorFileImportsImportIdErrorFileGetResponse res = sdk.tenanted().imports().getImportErrorFileImportsImportIdErrorFileGet()
                .request(req)
                .security(GetImportErrorFileImportsImportIdErrorFileGetSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.importErrorFileDownload().isPresent()) {
            System.out.println(res.importErrorFileDownload().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                                        | Type                                                                                                                                                                             | Required                                                                                                                                                                         | Description                                                                                                                                                                      |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                                                        | [GetImportErrorFileImportsImportIdErrorFileGetRequest](../../models/operations/GetImportErrorFileImportsImportIdErrorFileGetRequest.md)                                          | :heavy_check_mark:                                                                                                                                                               | The request object to use for the request.                                                                                                                                       |
| `security`                                                                                                                                                                       | [com.kintsugi.taxplatform.models.tenanted.GetImportErrorFileImportsImportIdErrorFileGetSecurity](../../models/tenanted/GetImportErrorFileImportsImportIdErrorFileGetSecurity.md) | :heavy_check_mark:                                                                                                                                                               | The security requirements to use for the request.                                                                                                                                |

### Response

**[GetImportErrorFileImportsImportIdErrorFileGetResponse](../../models/operations/GetImportErrorFileImportsImportIdErrorFileGetResponse.md)**

### Errors

| Error Type                  | Status Code                 | Content Type                |
| --------------------------- | --------------------------- | --------------------------- |
| models/errors/ErrorEnvelope | 400, 401, 403, 404, 422     | application/json            |
| models/errors/APIException  | 4XX, 5XX                    | \*/\*                       |

## ingestImportImportsImportIdIngestPost

Import the rows that passed validation. `submitMode` `ALL` requires every row to have passed validation; `VALID_ONLY` imports the rows that passed and skips the rest.

### Example Usage

<!-- UsageSnippet language="java" operationID="ingest_import_imports__import_id__ingest_post" method="post" path="/imports/{import_id}/ingest" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.IngestImportImportsImportIdIngestPostRequest;
import com.kintsugi.taxplatform.models.operations.IngestImportImportsImportIdIngestPostResponse;
import com.kintsugi.taxplatform.models.tenanted.*;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        IngestImportImportsImportIdIngestPostRequest req = IngestImportImportsImportIdIngestPostRequest.builder()
                .importId("<id>")
                .importIngestRequest(ImportIngestRequest.builder()
                    .submitMode(Submitmode.VALID_ONLY)
                    .idempotencyKey("<value>")
                    .build())
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        IngestImportImportsImportIdIngestPostResponse res = sdk.tenanted().imports().ingestImportImportsImportIdIngestPost()
                .request(req)
                .security(IngestImportImportsImportIdIngestPostSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.importIngestResult().isPresent()) {
            System.out.println(res.importIngestResult().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                        | Type                                                                                                                                                             | Required                                                                                                                                                         | Description                                                                                                                                                      |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                                        | [IngestImportImportsImportIdIngestPostRequest](../../models/operations/IngestImportImportsImportIdIngestPostRequest.md)                                          | :heavy_check_mark:                                                                                                                                               | The request object to use for the request.                                                                                                                       |
| `security`                                                                                                                                                       | [com.kintsugi.taxplatform.models.tenanted.IngestImportImportsImportIdIngestPostSecurity](../../models/tenanted/IngestImportImportsImportIdIngestPostSecurity.md) | :heavy_check_mark:                                                                                                                                               | The security requirements to use for the request.                                                                                                                |

### Response

**[IngestImportImportsImportIdIngestPostResponse](../../models/operations/IngestImportImportsImportIdIngestPostResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/ErrorEnvelope  | 503                          | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |
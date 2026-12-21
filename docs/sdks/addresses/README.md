# Tenanted.Addresses

## Overview

### Available Operations

* [suggestAddressesAddressesSuggestionsPost](#suggestaddressesaddressessuggestionspost) - Suggest addresses for a partial input
* [validateAddressAddressesValidatePost](#validateaddressaddressesvalidatepost) - Validate and enrich an address

## suggestAddressesAddressesSuggestionsPost

Return a list of suggested addresses that match a partial or ambiguous input, to power address autocomplete. The list is empty when there are no matches. Returns 400 if the country is not supported, and 503 if the address validation service is temporarily unavailable.

### Example Usage

<!-- UsageSnippet language="java" operationID="suggest_addresses_addresses_suggestions_post" method="post" path="/addresses/suggestions" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.SuggestAddressesAddressesSuggestionsPostRequest;
import com.kintsugi.taxplatform.models.operations.SuggestAddressesAddressesSuggestionsPostResponse;
import com.kintsugi.taxplatform.models.tenanted.*;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        SuggestAddressesAddressesSuggestionsPostRequest req = SuggestAddressesAddressesSuggestionsPostRequest.builder()
                .addressSuggestionsRequest(AddressSuggestionsRequest.builder()
                    .countryCode("US")
                    .build())
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        SuggestAddressesAddressesSuggestionsPostResponse res = sdk.tenanted().addresses().suggestAddressesAddressesSuggestionsPost()
                .request(req)
                .security(SuggestAddressesAddressesSuggestionsPostSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.responseSuggestAddressesAddressesSuggestionsPost().isPresent()) {
            System.out.println(res.responseSuggestAddressesAddressesSuggestionsPost().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                              | Type                                                                                                                                                                   | Required                                                                                                                                                               | Description                                                                                                                                                            |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                                              | [SuggestAddressesAddressesSuggestionsPostRequest](../../models/operations/SuggestAddressesAddressesSuggestionsPostRequest.md)                                          | :heavy_check_mark:                                                                                                                                                     | The request object to use for the request.                                                                                                                             |
| `security`                                                                                                                                                             | [com.kintsugi.taxplatform.models.tenanted.SuggestAddressesAddressesSuggestionsPostSecurity](../../models/tenanted/SuggestAddressesAddressesSuggestionsPostSecurity.md) | :heavy_check_mark:                                                                                                                                                     | The security requirements to use for the request.                                                                                                                      |

### Response

**[SuggestAddressesAddressesSuggestionsPostResponse](../../models/operations/SuggestAddressesAddressesSuggestionsPostResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/ErrorEnvelope  | 503                          | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## validateAddressAddressesValidatePost

Validate an address and return the standardized, enriched version of it along with whether it verified and which fields were added or corrected. The address is validated against postal reference data; components such as `county` are filled in when they can be. Returns 400 if the country is not supported, and 503 if the address validation service is temporarily unavailable.

### Example Usage

<!-- UsageSnippet language="java" operationID="validate_address_addresses_validate_post" method="post" path="/addresses/validate" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.ValidateAddressAddressesValidatePostRequest;
import com.kintsugi.taxplatform.models.operations.ValidateAddressAddressesValidatePostResponse;
import com.kintsugi.taxplatform.models.tenanted.*;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        ValidateAddressAddressesValidatePostRequest req = ValidateAddressAddressesValidatePostRequest.builder()
                .addressValidationRequest(AddressValidationRequest.builder()
                    .countryCode("US")
                    .build())
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        ValidateAddressAddressesValidatePostResponse res = sdk.tenanted().addresses().validateAddressAddressesValidatePost()
                .request(req)
                .security(ValidateAddressAddressesValidatePostSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.addressValidationResult().isPresent()) {
            System.out.println(res.addressValidationResult().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                      | Type                                                                                                                                                           | Required                                                                                                                                                       | Description                                                                                                                                                    |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                                      | [ValidateAddressAddressesValidatePostRequest](../../models/operations/ValidateAddressAddressesValidatePostRequest.md)                                          | :heavy_check_mark:                                                                                                                                             | The request object to use for the request.                                                                                                                     |
| `security`                                                                                                                                                     | [com.kintsugi.taxplatform.models.tenanted.ValidateAddressAddressesValidatePostSecurity](../../models/tenanted/ValidateAddressAddressesValidatePostSecurity.md) | :heavy_check_mark:                                                                                                                                             | The security requirements to use for the request.                                                                                                              |

### Response

**[ValidateAddressAddressesValidatePostResponse](../../models/operations/ValidateAddressAddressesValidatePostResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/ErrorEnvelope  | 503                          | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |
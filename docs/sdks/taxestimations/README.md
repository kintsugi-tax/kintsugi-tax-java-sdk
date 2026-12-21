# Tenanted.TaxEstimations

## Overview

### Available Operations

* [createTaxEstimateTaxEstimationsPost](#createtaxestimatetaxestimationspost) - Estimate tax on a transaction

## createTaxEstimateTaxEstimationsPost

Estimate the tax due on a transaction without recording it. Nothing is stored and the estimate is not retrievable afterwards, so send the same request again to price it again.

The estimate is computed for exactly one organization: send an `Organization-Id`, `Connection-Id` or `Entity-Id` selector, which a credential owning more than one organization must do.

Each line names either an `externalProductId` you have already created or a `productCategory` and `productSubcategory` pair, which is priced without creating a product. An `externalProductId` is unique only within a connection, so when the same id exists in more than one of your connections, send a `Connection-Id` to price against that connection's product; without one an ambiguous id returns 400. Addresses are validated as part of the estimate: an address that cannot be validated returns 400, one in a country Kintsugi does not cover returns 422, and an address-validation outage returns 503.

Tax is only due where an active registration covers the destination, so `hasActiveRegistration` false comes back with every amount at zero. Set `simulateActiveRegistration` to see what the transaction would be taxed at if you were registered there.

### Example Usage: categoryPair

<!-- UsageSnippet language="java" operationID="create_tax_estimate_tax_estimations_post" method="post" path="/tax-estimations" example="categoryPair" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.CreateTaxEstimateTaxEstimationsPostRequest;
import com.kintsugi.taxplatform.models.operations.CreateTaxEstimateTaxEstimationsPostResponse;
import com.kintsugi.taxplatform.models.tenanted.*;
import java.lang.Exception;
import java.time.OffsetDateTime;
import java.util.List;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        CreateTaxEstimateTaxEstimationsPostRequest req = CreateTaxEstimateTaxEstimationsPostRequest.builder()
                .taxEstimateCreate(TaxEstimateCreate.builder()
                    .externalId("txn-1001")
                    .date(OffsetDateTime.parse("2026-07-28T12:00:00Z"))
                    .currency("USD")
                    .addresses(List.of(
                        TaxEstimateAddressCreate.builder()
                            .publicEstimateAddressTypeEnum(PublicEstimateAddressTypeEnum.SHIP_TO)
                            .city("Austin")
                            .state("TX")
                            .postalCode("78701")
                            .countryCode("US")
                            .build()))
                    .transactionItems(List.of(
                        TaxEstimateItemCreate.builder()
                            .externalId("item-1")
                            .amount("100.00")
                            .productCategory("Physical")
                            .productSubcategory("General Clothing")
                            .quantity("2")
                            .build()))
                    .build())
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        CreateTaxEstimateTaxEstimationsPostResponse res = sdk.tenanted().taxEstimations().createTaxEstimateTaxEstimationsPost()
                .request(req)
                .security(CreateTaxEstimateTaxEstimationsPostSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.taxEstimate().isPresent()) {
            System.out.println(res.taxEstimate().get());
        }
    }
}
```
### Example Usage: default

<!-- UsageSnippet language="java" operationID="create_tax_estimate_tax_estimations_post" method="post" path="/tax-estimations" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.CreateTaxEstimateTaxEstimationsPostRequest;
import com.kintsugi.taxplatform.models.operations.CreateTaxEstimateTaxEstimationsPostResponse;
import com.kintsugi.taxplatform.models.tenanted.*;
import java.lang.Exception;
import java.time.OffsetDateTime;
import java.util.List;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        CreateTaxEstimateTaxEstimationsPostRequest req = CreateTaxEstimateTaxEstimationsPostRequest.builder()
                .taxEstimateCreate(TaxEstimateCreate.builder()
                    .externalId("txn-1001")
                    .date(OffsetDateTime.parse("2026-07-28T12:00:00Z"))
                    .currency("USD")
                    .addresses(List.of(
                        TaxEstimateAddressCreate.builder()
                            .publicEstimateAddressTypeEnum(PublicEstimateAddressTypeEnum.SHIP_FROM)
                            .city("Austin")
                            .state("TX")
                            .postalCode("78701")
                            .countryCode("US")
                            .build()))
                    .transactionItems(List.of())
                    .customer(TaxEstimateCustomer.builder()
                        .externalId("cust-1001")
                        .countryCode("US")
                        .build())
                    .build())
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        CreateTaxEstimateTaxEstimationsPostResponse res = sdk.tenanted().taxEstimations().createTaxEstimateTaxEstimationsPost()
                .request(req)
                .security(CreateTaxEstimateTaxEstimationsPostSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.taxEstimate().isPresent()) {
            System.out.println(res.taxEstimate().get());
        }
    }
}
```
### Example Usage: existingProduct

<!-- UsageSnippet language="java" operationID="create_tax_estimate_tax_estimations_post" method="post" path="/tax-estimations" example="existingProduct" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.CreateTaxEstimateTaxEstimationsPostRequest;
import com.kintsugi.taxplatform.models.operations.CreateTaxEstimateTaxEstimationsPostResponse;
import com.kintsugi.taxplatform.models.tenanted.*;
import java.lang.Exception;
import java.time.OffsetDateTime;
import java.util.List;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        CreateTaxEstimateTaxEstimationsPostRequest req = CreateTaxEstimateTaxEstimationsPostRequest.builder()
                .taxEstimateCreate(TaxEstimateCreate.builder()
                    .externalId("txn-1001")
                    .date(OffsetDateTime.parse("2026-07-28T12:00:00Z"))
                    .currency("USD")
                    .addresses(List.of(
                        TaxEstimateAddressCreate.builder()
                            .publicEstimateAddressTypeEnum(PublicEstimateAddressTypeEnum.SHIP_TO)
                            .city("Austin")
                            .state("TX")
                            .postalCode("78701")
                            .countryCode("US")
                            .build()))
                    .transactionItems(List.of(
                        TaxEstimateItemCreate.builder()
                            .externalId("item-1")
                            .amount("100.00")
                            .externalProductId("sku-1001")
                            .quantity("2")
                            .build()))
                    .build())
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        CreateTaxEstimateTaxEstimationsPostResponse res = sdk.tenanted().taxEstimations().createTaxEstimateTaxEstimationsPost()
                .request(req)
                .security(CreateTaxEstimateTaxEstimationsPostSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.taxEstimate().isPresent()) {
            System.out.println(res.taxEstimate().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                    | Type                                                                                                                                                         | Required                                                                                                                                                     | Description                                                                                                                                                  |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `request`                                                                                                                                                    | [CreateTaxEstimateTaxEstimationsPostRequest](../../models/operations/CreateTaxEstimateTaxEstimationsPostRequest.md)                                          | :heavy_check_mark:                                                                                                                                           | The request object to use for the request.                                                                                                                   |
| `security`                                                                                                                                                   | [com.kintsugi.taxplatform.models.tenanted.CreateTaxEstimateTaxEstimationsPostSecurity](../../models/tenanted/CreateTaxEstimateTaxEstimationsPostSecurity.md) | :heavy_check_mark:                                                                                                                                           | The security requirements to use for the request.                                                                                                            |

### Response

**[CreateTaxEstimateTaxEstimationsPostResponse](../../models/operations/CreateTaxEstimateTaxEstimationsPostResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/ErrorEnvelope  | 503                          | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |
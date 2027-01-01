# Tenanted.Transactions

## Overview

### Available Operations

* [createTransactionTransactionsPost](#createtransactiontransactionspost) - Create a transaction
* [listTransactionsTransactionsGet](#listtransactionstransactionsget) - List transactions
* [archiveTransactionTransactionsArchivePost](#archivetransactiontransactionsarchivepost) - Archive a transaction
* [listTransactionsByFilingTransactionsFilingsFilingIdGet](#listtransactionsbyfilingtransactionsfilingsfilingidget) - List a filing's transactions
* [getTransactionTransactionsTransactionIdGet](#gettransactiontransactionstransactionidget) - Get a transaction by id
* [updateTransactionTransactionsTransactionIdPut](#updatetransactiontransactionstransactionidput) - Update a transaction
* [updateCreditNoteTransactionsTransactionIdPatch](#updatecreditnotetransactionstransactionidpatch) - Update a credit note
* [getRelatedTransactionsTransactionsTransactionIdRelatedGet](#getrelatedtransactionstransactionstransactionidrelatedget) - List related transactions
* [setTransactionTaxOnlyTransactionsTransactionIdTaxOnlyPatch](#settransactiontaxonlytransactionstransactionidtaxonlypatch) - Mark or unmark a transaction as tax-only

## createTransactionTransactionsPost

Create a transaction for the resolved organization. Accepted rather than created: tax is calculated asynchronously, so `totalTaxAmountCalculated` and the per-line `taxItems` populate shortly after this returns. `GET /transactions/{id}` can answer `404` for a short time after this returns. Once the transaction can be read, tax may still be calculating (`processingStatus` `QUEUED`); poll for the amounts rather than treating that first `404` as failure.

Set `type` to `FULL_CREDIT_NOTE` or `PARTIAL_CREDIT_NOTE` and send `originalTransactionId` to reverse a pending, committed, or partially refunded sale. The credit note inherits the original transaction's customer, addresses and source; send the line items to credit in `items`, each carrying the `externalId` of the original line. Reversing a transaction you do not own answers `404`, identical to a transaction that does not exist. Re-POSTing the same credit-note external id against the same parent returns the stored credit note (same as a successful create) rather than a conflict. The same external id against a different parent still conflicts. A credit note whose parent sale is locked by another request answers `503` with `Retry-After`; retry rather than treating it as a permanent failure.

### Example Usage

<!-- UsageSnippet language="java" operationID="create_transaction_transactions_post" method="post" path="/transactions" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.CreateTransactionTransactionsPostRequest;
import com.kintsugi.taxplatform.models.operations.CreateTransactionTransactionsPostResponse;
import com.kintsugi.taxplatform.models.tenanted.*;
import java.lang.Exception;
import java.time.OffsetDateTime;
import java.util.List;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        CreateTransactionTransactionsPostRequest req = CreateTransactionTransactionsPostRequest.builder()
                .transactionCreate(TransactionCreate.builder()
                    .externalId("order-1001")
                    .date(OffsetDateTime.parse("2024-12-22T11:21:40.154Z"))
                    .publicCurrencyEnum(PublicCurrencyEnum.USD)
                    .originalTransactionId("tran_12345")
                    .totalAmount("10.00")
                    .addresses(List.of(
                        TransactionAddressWrite.builder()
                            .publicAddressTypeEnum(PublicAddressTypeEnum.BILL_TO)
                            .countryCode("US")
                            .build()))
                    .items(List.of(
                        TransactionItemWrite.builder()
                            .externalProductId("SKU-ABC")
                            .date(OffsetDateTime.parse("2026-03-12T16:10:04.531Z"))
                            .quantity("3")
                            .amount("10.00")
                            .taxAmountImported("10.00")
                            .taxableAmount("10.00")
                            .build()))
                    .source(TransactionCreateSource.API)
                    .build())
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        CreateTransactionTransactionsPostResponse res = sdk.tenanted().transactions().createTransactionTransactionsPost()
                .request(req)
                .security(CreateTransactionTransactionsPostSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.transaction().isPresent()) {
            System.out.println(res.transaction().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                | Type                                                                                                                                                     | Required                                                                                                                                                 | Description                                                                                                                                              |
| -------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                                | [CreateTransactionTransactionsPostRequest](../../models/operations/CreateTransactionTransactionsPostRequest.md)                                          | :heavy_check_mark:                                                                                                                                       | The request object to use for the request.                                                                                                               |
| `security`                                                                                                                                               | [com.kintsugi.taxplatform.models.tenanted.CreateTransactionTransactionsPostSecurity](../../models/tenanted/CreateTransactionTransactionsPostSecurity.md) | :heavy_check_mark:                                                                                                                                       | The security requirements to use for the request.                                                                                                        |

### Response

**[CreateTransactionTransactionsPostResponse](../../models/operations/CreateTransactionTransactionsPostResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/ErrorEnvelope  | 503                          | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## listTransactionsTransactionsGet

List transactions, keyset-paginated. Covers every organization your credential owns; send an `Organization-Id`, `Connection-Id` or `Entity-Id` selector to narrow to one. Archived and duplicate transactions are never returned. Filter with the query params (`countryCode`, `stateCode`, `dateFrom`, `collectedTax`, `includeRefunds`, `customerId`, and the existing list filters) and sort with `sort` / `order` (default `date` descending, so newest first). A cursor is only valid for the sort, the filters AND the organization scope it was issued under, including any selector header: change any of them and start again from the first page.

### Example Usage

<!-- UsageSnippet language="java" operationID="list_transactions_transactions_get" method="get" path="/transactions" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.ListTransactionsTransactionsGetRequest;
import com.kintsugi.taxplatform.models.operations.ListTransactionsTransactionsGetResponse;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import com.kintsugi.taxplatform.models.tenanted.ListTransactionsTransactionsGetSecurity;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        ListTransactionsTransactionsGetRequest req = ListTransactionsTransactionsGetRequest.builder()
                .status("COMMITTED,PENDING")
                .refundStatus("FULLY_REFUNDED,PARTIALLY_REFUNDED")
                .source("SHOPIFY,API")
                .type("SALE,CREDIT_NOTE")
                .addressStatus("VERIFIED,UNVERIFIED")
                .country("US,CA")
                .state("CA,NY")
                .customerId("cust_2mNpQr7Ls8f3k")
                .exempt("FULLY_EXEMPT,PARTIALLY_EXEMPT")
                .processingStatus("PROCESSED,QUEUED")
                .countryCode("US")
                .stateCode("CA")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        ListTransactionsTransactionsGetResponse res = sdk.tenanted().transactions().listTransactionsTransactionsGet()
                .request(req)
                .security(ListTransactionsTransactionsGetSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.transactionPage().isPresent()) {
            System.out.println(res.transactionPage().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                            | Type                                                                                                                                                 | Required                                                                                                                                             | Description                                                                                                                                          |
| ---------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                            | [ListTransactionsTransactionsGetRequest](../../models/operations/ListTransactionsTransactionsGetRequest.md)                                          | :heavy_check_mark:                                                                                                                                   | The request object to use for the request.                                                                                                           |
| `security`                                                                                                                                           | [com.kintsugi.taxplatform.models.tenanted.ListTransactionsTransactionsGetSecurity](../../models/tenanted/ListTransactionsTransactionsGetSecurity.md) | :heavy_check_mark:                                                                                                                                   | The security requirements to use for the request.                                                                                                    |

### Response

**[ListTransactionsTransactionsGetResponse](../../models/operations/ListTransactionsTransactionsGetResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## archiveTransactionTransactionsArchivePost

Archive a transaction for the resolved organization. One-way: an archived transaction is excluded from every read on this API and cannot be restored, and its sales stop counting toward nexus. Archiving a transaction you do not own answers `404`, identical to one that does not exist; a locked or already-filed transaction answers `409`.

### Example Usage

<!-- UsageSnippet language="java" operationID="archive_transaction_transactions_archive_post" method="post" path="/transactions/archive" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.ArchiveTransactionTransactionsArchivePostRequest;
import com.kintsugi.taxplatform.models.operations.ArchiveTransactionTransactionsArchivePostResponse;
import com.kintsugi.taxplatform.models.tenanted.*;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        ArchiveTransactionTransactionsArchivePostRequest req = ArchiveTransactionTransactionsArchivePostRequest.builder()
                .transactionArchiveRequest(TransactionArchiveRequest.builder()
                    .transactionId("tran_12345")
                    .build())
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        ArchiveTransactionTransactionsArchivePostResponse res = sdk.tenanted().transactions().archiveTransactionTransactionsArchivePost()
                .request(req)
                .security(ArchiveTransactionTransactionsArchivePostSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.transactionArchiveResult().isPresent()) {
            System.out.println(res.transactionArchiveResult().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                                | Type                                                                                                                                                                     | Required                                                                                                                                                                 | Description                                                                                                                                                              |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `request`                                                                                                                                                                | [ArchiveTransactionTransactionsArchivePostRequest](../../models/operations/ArchiveTransactionTransactionsArchivePostRequest.md)                                          | :heavy_check_mark:                                                                                                                                                       | The request object to use for the request.                                                                                                                               |
| `security`                                                                                                                                                               | [com.kintsugi.taxplatform.models.tenanted.ArchiveTransactionTransactionsArchivePostSecurity](../../models/tenanted/ArchiveTransactionTransactionsArchivePostSecurity.md) | :heavy_check_mark:                                                                                                                                                       | The security requirements to use for the request.                                                                                                                        |

### Response

**[ArchiveTransactionTransactionsArchivePostResponse](../../models/operations/ArchiveTransactionTransactionsArchivePostResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## listTransactionsByFilingTransactionsFilingsFilingIdGet

List the transactions assigned to a filing, keyset-paginated the same way as `GET /transactions`. Covers every organization your credential owns. A filing id you do not own, or that does not exist, reads as an empty page rather than `404`, matching an owned filing with no transactions.

### Example Usage

<!-- UsageSnippet language="java" operationID="list_transactions_by_filing_transactions_filings__filing_id__get" method="get" path="/transactions/filings/{filing_id}" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.ListTransactionsByFilingTransactionsFilingsFilingIdGetRequest;
import com.kintsugi.taxplatform.models.operations.ListTransactionsByFilingTransactionsFilingsFilingIdGetResponse;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import com.kintsugi.taxplatform.models.tenanted.ListTransactionsByFilingTransactionsFilingsFilingIdGetSecurity;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        ListTransactionsByFilingTransactionsFilingsFilingIdGetRequest req = ListTransactionsByFilingTransactionsFilingsFilingIdGetRequest.builder()
                .filingId("<id>")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        ListTransactionsByFilingTransactionsFilingsFilingIdGetResponse res = sdk.tenanted().transactions().listTransactionsByFilingTransactionsFilingsFilingIdGet()
                .request(req)
                .security(ListTransactionsByFilingTransactionsFilingsFilingIdGetSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.transactionPage().isPresent()) {
            System.out.println(res.transactionPage().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                                                          | Type                                                                                                                                                                                               | Required                                                                                                                                                                                           | Description                                                                                                                                                                                        |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                                                                          | [ListTransactionsByFilingTransactionsFilingsFilingIdGetRequest](../../models/operations/ListTransactionsByFilingTransactionsFilingsFilingIdGetRequest.md)                                          | :heavy_check_mark:                                                                                                                                                                                 | The request object to use for the request.                                                                                                                                                         |
| `security`                                                                                                                                                                                         | [com.kintsugi.taxplatform.models.tenanted.ListTransactionsByFilingTransactionsFilingsFilingIdGetSecurity](../../models/tenanted/ListTransactionsByFilingTransactionsFilingsFilingIdGetSecurity.md) | :heavy_check_mark:                                                                                                                                                                                 | The security requirements to use for the request.                                                                                                                                                  |

### Response

**[ListTransactionsByFilingTransactionsFilingsFilingIdGetResponse](../../models/operations/ListTransactionsByFilingTransactionsFilingsFilingIdGetResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## getTransactionTransactionsTransactionIdGet

Fetch a single transaction by id. Searched across every organization your credential owns, so no selector is needed for a known id.

### Example Usage

<!-- UsageSnippet language="java" operationID="get_transaction_transactions__transaction_id__get" method="get" path="/transactions/{transaction_id}" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.GetTransactionTransactionsTransactionIdGetRequest;
import com.kintsugi.taxplatform.models.operations.GetTransactionTransactionsTransactionIdGetResponse;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import com.kintsugi.taxplatform.models.tenanted.GetTransactionTransactionsTransactionIdGetSecurity;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        GetTransactionTransactionsTransactionIdGetRequest req = GetTransactionTransactionsTransactionIdGetRequest.builder()
                .transactionId("<id>")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        GetTransactionTransactionsTransactionIdGetResponse res = sdk.tenanted().transactions().getTransactionTransactionsTransactionIdGet()
                .request(req)
                .security(GetTransactionTransactionsTransactionIdGetSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.transaction().isPresent()) {
            System.out.println(res.transaction().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                                  | Type                                                                                                                                                                       | Required                                                                                                                                                                   | Description                                                                                                                                                                |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                                                  | [GetTransactionTransactionsTransactionIdGetRequest](../../models/operations/GetTransactionTransactionsTransactionIdGetRequest.md)                                          | :heavy_check_mark:                                                                                                                                                         | The request object to use for the request.                                                                                                                                 |
| `security`                                                                                                                                                                 | [com.kintsugi.taxplatform.models.tenanted.GetTransactionTransactionsTransactionIdGetSecurity](../../models/tenanted/GetTransactionTransactionsTransactionIdGetSecurity.md) | :heavy_check_mark:                                                                                                                                                         | The security requirements to use for the request.                                                                                                                          |

### Response

**[GetTransactionTransactionsTransactionIdGetResponse](../../models/operations/GetTransactionTransactionsTransactionIdGetResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## updateTransactionTransactionsTransactionIdPut

Replace a transaction's fields. The scalar fields (`date`, `totalAmount`, `description`, `currency`, `source`, `marketplace`) and the customer are overwritten with what you send. Line items are replaced: an item is matched to a stored one by `externalId`, a new `externalId` is added, and a stored line whose `externalId` you do not send is removed. Addresses are replaced per `type`: send a `SHIP_TO` to replace the ship-to, a `BILL_TO` to replace the bill-to; a type you omit is left as it was. The transaction's `type` is preserved and cannot be changed here.

Tax is recalculated asynchronously, so `totalTaxAmountCalculated` and the per-line `taxItems` repopulate shortly after this returns.

Updating a transaction you do not own answers `404`, identical to one that does not exist. A locked or already-filed transaction answers `409`.

### Example Usage

<!-- UsageSnippet language="java" operationID="update_transaction_transactions__transaction_id__put" method="put" path="/transactions/{transaction_id}" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.UpdateTransactionTransactionsTransactionIdPutRequest;
import com.kintsugi.taxplatform.models.operations.UpdateTransactionTransactionsTransactionIdPutResponse;
import com.kintsugi.taxplatform.models.tenanted.*;
import java.lang.Exception;
import java.time.LocalDate;
import java.time.OffsetDateTime;
import java.util.List;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        UpdateTransactionTransactionsTransactionIdPutRequest req = UpdateTransactionTransactionsTransactionIdPutRequest.builder()
                .transactionId("<id>")
                .transactionUpdate(TransactionUpdate.builder()
                    .externalId("order-1001")
                    .date(OffsetDateTime.parse("2026-08-15T14:42:56.895Z"))
                    .publicCurrencyEnum(PublicCurrencyEnum.USD)
                    .totalAmount("10.00")
                    .addresses(List.of(
                        TransactionAddressWrite.builder()
                            .publicAddressTypeEnum(PublicAddressTypeEnum.BILL_FROM)
                            .countryCode("US")
                            .build()))
                    .items(List.of(
                        TransactionItemWrite.builder()
                            .externalProductId("SKU-ABC")
                            .date(OffsetDateTime.parse("2024-08-17T22:51:53.949Z"))
                            .quantity("3")
                            .amount("10.00")
                            .taxAmountImported("10.00")
                            .taxableAmount("10.00")
                            .build()))
                    .source(TransactionUpdateSource.API)
                    .requiresExemption(ExemptionSpec.builder()
                        .publicExemptionTypeEnum(PublicExemptionTypeEnum.REVERSE_CHARGE)
                        .startDate(LocalDate.parse("2026-01-01"))
                        .jurisdictionUsePercent("25.00")
                        .endDate(LocalDate.parse("2026-12-31"))
                        .countryCode("US")
                        .jurisdiction("CA")
                        .fein("12-3456789")
                        .salesTaxId("ST-98765")
                        .build())
                    .build())
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        UpdateTransactionTransactionsTransactionIdPutResponse res = sdk.tenanted().transactions().updateTransactionTransactionsTransactionIdPut()
                .request(req)
                .security(UpdateTransactionTransactionsTransactionIdPutSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.transaction().isPresent()) {
            System.out.println(res.transaction().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                                        | Type                                                                                                                                                                             | Required                                                                                                                                                                         | Description                                                                                                                                                                      |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                                                        | [UpdateTransactionTransactionsTransactionIdPutRequest](../../models/operations/UpdateTransactionTransactionsTransactionIdPutRequest.md)                                          | :heavy_check_mark:                                                                                                                                                               | The request object to use for the request.                                                                                                                                       |
| `security`                                                                                                                                                                       | [com.kintsugi.taxplatform.models.tenanted.UpdateTransactionTransactionsTransactionIdPutSecurity](../../models/tenanted/UpdateTransactionTransactionsTransactionIdPutSecurity.md) | :heavy_check_mark:                                                                                                                                                               | The security requirements to use for the request.                                                                                                                                |

### Response

**[UpdateTransactionTransactionsTransactionIdPutResponse](../../models/operations/UpdateTransactionTransactionsTransactionIdPutResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## updateCreditNoteTransactionsTransactionIdPatch

Update an existing credit note (a transaction whose `type` is `FULL_CREDIT_NOTE` or `PARTIAL_CREDIT_NOTE`). A true partial update: every field (`externalId`, `date`, `totalAmount`, `currency`, `description`, `marketplace`, `status` and `items`) is optional, and one you omit keeps the credit note's current stored value rather than being reset to a default. `null` is not accepted on any field and answers `422`. A sent `items` list replaces every stored line: a stored line you leave out is removed, and a line you send is written as sent. An empty `items` list answers `400`; a credit note needs at least one line. Send `status` as `CANCELLED` to reverse the credit note without deleting it; omitted, it stays whatever it already is (it does NOT default to `COMMITTED`). Calling this on a transaction that is not a credit note answers `400`; on one already `CANCELLED` also answers `400`. A locked or already-filed credit note answers `409`. Updating a credit note you do not own answers `404`, identical to one that does not exist. A parent sale locked by another request answers `503` with `Retry-After`. `PUT /transactions/{transactionId}` amends an ordinary transaction; it does not accept a credit note.

### Example Usage

<!-- UsageSnippet language="java" operationID="update_credit_note_transactions__transaction_id__patch" method="patch" path="/transactions/{transaction_id}" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.UpdateCreditNoteTransactionsTransactionIdPatchRequest;
import com.kintsugi.taxplatform.models.operations.UpdateCreditNoteTransactionsTransactionIdPatchResponse;
import com.kintsugi.taxplatform.models.tenanted.*;
import java.lang.Exception;
import java.time.OffsetDateTime;
import java.util.List;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        UpdateCreditNoteTransactionsTransactionIdPatchRequest req = UpdateCreditNoteTransactionsTransactionIdPatchRequest.builder()
                .transactionId("<id>")
                .transactionCreditNoteUpdate(TransactionCreditNoteUpdate.builder()
                    .externalId("cn-1")
                    .publicCurrencyEnum(PublicCurrencyEnum.USD)
                    .totalAmount("10.00")
                    .items(List.of(
                        TransactionItemWrite.builder()
                            .externalProductId("SKU-ABC")
                            .date(OffsetDateTime.parse("2026-11-26T08:13:27.588Z"))
                            .quantity("3")
                            .amount("10.00")
                            .taxAmountImported("10.00")
                            .taxableAmount("10.00")
                            .build()))
                    .build())
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        UpdateCreditNoteTransactionsTransactionIdPatchResponse res = sdk.tenanted().transactions().updateCreditNoteTransactionsTransactionIdPatch()
                .request(req)
                .security(UpdateCreditNoteTransactionsTransactionIdPatchSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.transaction().isPresent()) {
            System.out.println(res.transaction().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                                          | Type                                                                                                                                                                               | Required                                                                                                                                                                           | Description                                                                                                                                                                        |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                                                          | [UpdateCreditNoteTransactionsTransactionIdPatchRequest](../../models/operations/UpdateCreditNoteTransactionsTransactionIdPatchRequest.md)                                          | :heavy_check_mark:                                                                                                                                                                 | The request object to use for the request.                                                                                                                                         |
| `security`                                                                                                                                                                         | [com.kintsugi.taxplatform.models.tenanted.UpdateCreditNoteTransactionsTransactionIdPatchSecurity](../../models/tenanted/UpdateCreditNoteTransactionsTransactionIdPatchSecurity.md) | :heavy_check_mark:                                                                                                                                                                 | The security requirements to use for the request.                                                                                                                                  |

### Response

**[UpdateCreditNoteTransactionsTransactionIdPatchResponse](../../models/operations/UpdateCreditNoteTransactionsTransactionIdPatchResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/ErrorEnvelope  | 503                          | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## getRelatedTransactionsTransactionsTransactionIdRelatedGet

List the transactions related to one: the credit notes that reverse a sale, or the original sale a credit note reverses. Searched across every organization your credential owns, so no selector is needed for a known id. A transaction you do not own answers `404`, identical to one that does not exist.

### Example Usage

<!-- UsageSnippet language="java" operationID="get_related_transactions_transactions__transaction_id__related_get" method="get" path="/transactions/{transaction_id}/related" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.GetRelatedTransactionsTransactionsTransactionIdRelatedGetRequest;
import com.kintsugi.taxplatform.models.operations.GetRelatedTransactionsTransactionsTransactionIdRelatedGetResponse;
import com.kintsugi.taxplatform.models.tenanted.ErrorEnvelope;
import com.kintsugi.taxplatform.models.tenanted.GetRelatedTransactionsTransactionsTransactionIdRelatedGetSecurity;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        GetRelatedTransactionsTransactionsTransactionIdRelatedGetRequest req = GetRelatedTransactionsTransactionsTransactionIdRelatedGetRequest.builder()
                .transactionId("<id>")
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        GetRelatedTransactionsTransactionsTransactionIdRelatedGetResponse res = sdk.tenanted().transactions().getRelatedTransactionsTransactionsTransactionIdRelatedGet()
                .request(req)
                .security(GetRelatedTransactionsTransactionsTransactionIdRelatedGetSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.relatedTransactions().isPresent()) {
            System.out.println(res.relatedTransactions().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                                                                | Type                                                                                                                                                                                                     | Required                                                                                                                                                                                                 | Description                                                                                                                                                                                              |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                                                                                | [GetRelatedTransactionsTransactionsTransactionIdRelatedGetRequest](../../models/operations/GetRelatedTransactionsTransactionsTransactionIdRelatedGetRequest.md)                                          | :heavy_check_mark:                                                                                                                                                                                       | The request object to use for the request.                                                                                                                                                               |
| `security`                                                                                                                                                                                               | [com.kintsugi.taxplatform.models.tenanted.GetRelatedTransactionsTransactionsTransactionIdRelatedGetSecurity](../../models/tenanted/GetRelatedTransactionsTransactionsTransactionIdRelatedGetSecurity.md) | :heavy_check_mark:                                                                                                                                                                                       | The security requirements to use for the request.                                                                                                                                                        |

### Response

**[GetRelatedTransactionsTransactionsTransactionIdRelatedGetResponse](../../models/operations/GetRelatedTransactionsTransactionsTransactionIdRelatedGetResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |

## setTransactionTaxOnlyTransactionsTransactionIdTaxOnlyPatch

Reclassify a transaction as tax-only, or restore it. Set `taxOnly` to `true` to mark it: a `SALE` becomes `TAX_COLLECTION` and a credit note becomes `TAX_REFUND`. Set it to `false` to unmark: a `TAX_COLLECTION` restores to `SALE`, and a `TAX_REFUND` re-derives `FULL_CREDIT_NOTE` or `PARTIAL_CREDIT_NOTE` from the amounts. Only `type` changes; every amount is preserved. Marking a type that is already tax-only, or unmarking one that is not, is a no-op that returns the transaction unchanged. A type this cannot apply to, or a locked or already-filed transaction, answers `409`. Updating a transaction you do not own answers `404`, identical to one that does not exist.

### Example Usage

<!-- UsageSnippet language="java" operationID="set_transaction_tax_only_transactions__transaction_id__tax_only_patch" method="patch" path="/transactions/{transaction_id}/tax-only" example="default" -->
```java
package hello.world;

import com.kintsugi.taxplatform.SDK;
import com.kintsugi.taxplatform.models.operations.SetTransactionTaxOnlyTransactionsTransactionIdTaxOnlyPatchRequest;
import com.kintsugi.taxplatform.models.operations.SetTransactionTaxOnlyTransactionsTransactionIdTaxOnlyPatchResponse;
import com.kintsugi.taxplatform.models.tenanted.*;
import java.lang.Exception;

public class Application {

    public static void main(String[] args) throws ErrorEnvelope, Exception {

        SDK sdk = SDK.builder()
            .build();

        SetTransactionTaxOnlyTransactionsTransactionIdTaxOnlyPatchRequest req = SetTransactionTaxOnlyTransactionsTransactionIdTaxOnlyPatchRequest.builder()
                .transactionId("<id>")
                .transactionTaxOnlyUpdate(TransactionTaxOnlyUpdate.builder()
                    .taxOnly(true)
                    .build())
                .organizationId("orgn_12345")
                .connectionId("conn_12345")
                .entityId("realm_12345")
                .entitySource("QUICKBOOKS")
                .build();

        SetTransactionTaxOnlyTransactionsTransactionIdTaxOnlyPatchResponse res = sdk.tenanted().transactions().setTransactionTaxOnlyTransactionsTransactionIdTaxOnlyPatch()
                .request(req)
                .security(SetTransactionTaxOnlyTransactionsTransactionIdTaxOnlyPatchSecurity.builder()
                    .tenantedAPIKeyHeader(System.getenv().getOrDefault("TENANTED_API_KEY_HEADER", ""))
                    .build())
                .call();

        if (res.transaction().isPresent()) {
            System.out.println(res.transaction().get());
        }
    }
}
```

### Parameters

| Parameter                                                                                                                                                                                                  | Type                                                                                                                                                                                                       | Required                                                                                                                                                                                                   | Description                                                                                                                                                                                                |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                                                                                  | [SetTransactionTaxOnlyTransactionsTransactionIdTaxOnlyPatchRequest](../../models/operations/SetTransactionTaxOnlyTransactionsTransactionIdTaxOnlyPatchRequest.md)                                          | :heavy_check_mark:                                                                                                                                                                                         | The request object to use for the request.                                                                                                                                                                 |
| `security`                                                                                                                                                                                                 | [com.kintsugi.taxplatform.models.tenanted.SetTransactionTaxOnlyTransactionsTransactionIdTaxOnlyPatchSecurity](../../models/tenanted/SetTransactionTaxOnlyTransactionsTransactionIdTaxOnlyPatchSecurity.md) | :heavy_check_mark:                                                                                                                                                                                         | The security requirements to use for the request.                                                                                                                                                          |

### Response

**[SetTransactionTaxOnlyTransactionsTransactionIdTaxOnlyPatchResponse](../../models/operations/SetTransactionTaxOnlyTransactionsTransactionIdTaxOnlyPatchResponse.md)**

### Errors

| Error Type                   | Status Code                  | Content Type                 |
| ---------------------------- | ---------------------------- | ---------------------------- |
| models/errors/ErrorEnvelope  | 400, 401, 403, 404, 409, 422 | application/json             |
| models/errors/APIException   | 4XX, 5XX                     | \*/\*                        |
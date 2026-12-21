# ErrorCode

Machine-readable ``code`` returned in every error response.

## Example Usage

```java
import com.kintsugi.taxplatform.models.tenanted.ErrorCode;

ErrorCode value = ErrorCode.INVALID_REQUEST;
```


## Values

| Name                                   | Value                                  |
| -------------------------------------- | -------------------------------------- |
| `INVALID_REQUEST`                      | invalid_request                        |
| `INVALID_API_VERSION`                  | invalid_api_version                    |
| `UNSUPPORTED_API_VERSION`              | unsupported_api_version                |
| `UNAUTHORIZED`                         | unauthorized                           |
| `FORBIDDEN`                            | forbidden                              |
| `PLAN_UPGRADE_REQUIRED`                | plan_upgrade_required                  |
| `PARTNER_BILLING_SETUP_REQUIRED`       | partner_billing_setup_required         |
| `NOT_FOUND`                            | not_found                              |
| `METHOD_NOT_ALLOWED`                   | method_not_allowed                     |
| `CONFLICT`                             | conflict                               |
| `RECALCULATION_IN_PROGRESS`            | recalculation_in_progress              |
| `ALREADY_CONNECTED`                    | already_connected                      |
| `CONNECTION_HAS_FILED_HISTORY`         | connection_has_filed_history           |
| `GONE`                                 | gone                                   |
| `PAYLOAD_TOO_LARGE`                    | payload_too_large                      |
| `RATE_LIMITED`                         | rate_limited                           |
| `SERVICE_UNAVAILABLE`                  | service_unavailable                    |
| `ERROR`                                | error                                  |
| `MISSING_TARGET_SELECTOR`              | missing_target_selector                |
| `CONFLICTING_TARGET_SELECTORS`         | conflicting_target_selectors           |
| `MISSING_PORTFOLIO_SELECTOR`           | missing_portfolio_selector             |
| `STALE_CURSOR`                         | stale_cursor                           |
| `UNSUPPORTED_JURISDICTION`             | unsupported_jurisdiction               |
| `STRIPE_REUSABLE_CONNECTION_NOT_FOUND` | stripe_reusable_connection_not_found   |
| `ENTITY_RESOLUTION_AMBIGUOUS`          | entity_resolution_ambiguous            |
| `MULTIPLE_PORTFOLIO_MEMBERSHIPS`       | multiple_portfolio_memberships         |
| `MULTIPLE_ORGANIZATION_MEMBERSHIPS`    | multiple_organization_memberships      |
| `MULTIPLE_CREDENTIALS`                 | multiple_credentials                   |
| `TEST_PARTNER_INACTIVE`                | TEST_PARTNER_INACTIVE                  |
| `WHITE_LABEL_HOST_MISMATCH`            | white_label_host_mismatch              |
| `WHITE_LABEL_HOST_NOT_FOUND`           | white_label_host_not_found             |
| `BANK_MANDATE_REQUIRED`                | bank_mandate_required                  |
| `BANK_MANDATE_COPY_MISMATCH`           | bank_mandate_copy_mismatch             |
| `BANK_MANDATE_NOT_REQUIRED`            | bank_mandate_not_required              |
| `BANK_MANDATE_SIGN_IN_REQUIRED`        | bank_mandate_sign_in_required          |
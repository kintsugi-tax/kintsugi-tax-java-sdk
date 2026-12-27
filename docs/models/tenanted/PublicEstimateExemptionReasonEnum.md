# PublicEstimateExemptionReasonEnum

Why a line's tax was removed or reduced.

Most reasons mean the line was exempt. ``PARTIAL_CERTIFICATE`` means the line
stayed taxable at a rate reduced by the customer's partial-exemption certificate.

## Example Usage

```java
import com.kintsugi.taxplatform.models.tenanted.PublicEstimateExemptionReasonEnum;

PublicEstimateExemptionReasonEnum value = PublicEstimateExemptionReasonEnum.PRODUCT;
```


## Values

| Name                             | Value                            |
| -------------------------------- | -------------------------------- |
| `PRODUCT`                        | PRODUCT                          |
| `TRANSACTION`                    | TRANSACTION                      |
| `CUSTOMER`                       | CUSTOMER                         |
| `WHOLESALE`                      | WHOLESALE                        |
| `PARTIAL_CERTIFICATE`            | PARTIAL_CERTIFICATE              |
| `MPU_REGULAR_LONG_TERM_PURCHASE` | MPU_REGULAR_LONG_TERM_PURCHASE   |
| `MPU_REGULAR_ONE_TIME_PURCHASE`  | MPU_REGULAR_ONE_TIME_PURCHASE    |
| `MPU_BLANKET`                    | MPU_BLANKET                      |
| `REGION`                         | REGION                           |
| `REVERSE_CHARGE`                 | REVERSE_CHARGE                   |
| `ZERO_RATE_TAX`                  | ZERO_RATE_TAX                    |
| `HIGH_VALUE_PHYSICAL_GOODS`      | HIGH_VALUE_PHYSICAL_GOODS        |
| `EXPORT`                         | EXPORT                           |
| `ZERO_VALUE_ITEM`                | ZERO_VALUE_ITEM                  |
| `NO_RULE_FOUND`                  | NO_RULE_FOUND                    |
| `IMPORTED`                       | IMPORTED                         |
| `ZERO_RATE_NOT_EXEMPT`           | ZERO_RATE_NOT_EXEMPT             |
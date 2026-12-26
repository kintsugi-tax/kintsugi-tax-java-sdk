# TaxExemptionEnum

This enum is used to determine if a transaction is exempt from tax.

## Example Usage

```java
import com.kintsugi.taxplatform.models.v1.TaxExemptionEnum;

TaxExemptionEnum value = TaxExemptionEnum.PRODUCT;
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
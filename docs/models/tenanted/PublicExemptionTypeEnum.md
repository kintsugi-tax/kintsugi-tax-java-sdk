# PublicExemptionTypeEnum

Scope of the exemption certificate.

``CUSTOMER`` and ``WHOLESALE`` exempt by buyer. ``TRANSACTION`` exempts one
sale. ``REVERSE_CHARGE`` shifts liability to the buyer. ``PARTIAL`` reduces
tax from a named form. California MPU types are Regular or Blanket.

## Example Usage

```java
import com.kintsugi.taxplatform.models.tenanted.PublicExemptionTypeEnum;

PublicExemptionTypeEnum value = PublicExemptionTypeEnum.CUSTOMER;
```


## Values

| Name                             | Value                            |
| -------------------------------- | -------------------------------- |
| `CUSTOMER`                       | customer                         |
| `WHOLESALE`                      | wholesale                        |
| `TRANSACTION`                    | transaction                      |
| `REVERSE_CHARGE`                 | reverse_charge                   |
| `PARTIAL`                        | partial                          |
| `MPU_REGULAR_LONG_TERM_PURCHASE` | mpu_regular_long_term_purchase   |
| `MPU_REGULAR_ONE_TIME_PURCHASE`  | mpu_regular_one_time_purchase    |
| `MPU_BLANKET`                    | mpu_blanket                      |
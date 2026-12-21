# PublicEstimateTaxOutcomeEnum

Outcome of the rule lookup behind a single tax amount.

## Example Usage

```java
import com.kintsugi.taxplatform.models.tenanted.PublicEstimateTaxOutcomeEnum;

PublicEstimateTaxOutcomeEnum value = PublicEstimateTaxOutcomeEnum.NO_RULE_FOUND;
```


## Values

| Name                              | Value                             |
| --------------------------------- | --------------------------------- |
| `NO_RULE_FOUND`                   | NO_RULE_FOUND                     |
| `RULE_FOUND_TAXABLE`              | RULE_FOUND_TAXABLE                |
| `RULE_FOUND_NOT_TAXABLE`          | RULE_FOUND_NOT_TAXABLE            |
| `RULE_FOUND_TAXABLE_ZERO_RATE`    | RULE_FOUND_TAXABLE_ZERO_RATE      |
| `PRODUCT_EXEMPT`                  | PRODUCT_EXEMPT                    |
| `FROM_IMPORT`                     | FROM_IMPORT                       |
| `RULE_EXCLUDED_IN_CALCULATION`    | RULE_EXCLUDED_IN_CALCULATION      |
| `REVERSE_CHARGE`                  | REVERSE_CHARGE                    |
| `RULE_FOUND_SUPPRESSED_BY_COUNTY` | RULE_FOUND_SUPPRESSED_BY_COUNTY   |
# PublicTransactionTypeEnum

Document shape of the transaction.

Credit-note and tax-refund types reverse or adjust prior sales; use this to
separate forward sales from reversals when aggregating revenue or tax.

## Example Usage

```java
import com.kintsugi.taxplatform.models.tenanted.PublicTransactionTypeEnum;

PublicTransactionTypeEnum value = PublicTransactionTypeEnum.SALE;
```


## Values

| Name                  | Value                 |
| --------------------- | --------------------- |
| `SALE`                | SALE                  |
| `FULL_CREDIT_NOTE`    | FULL_CREDIT_NOTE      |
| `PARTIAL_CREDIT_NOTE` | PARTIAL_CREDIT_NOTE   |
| `TAX_REFUND`          | TAX_REFUND            |
| `TAX_COLLECTION`      | TAX_COLLECTION        |
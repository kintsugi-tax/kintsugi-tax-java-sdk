# PublicFeeTypeEnum

Label for a filing's fees amount.

Null on the filing when the fee was recorded before the label existed.
Does not change the amount due.

## Example Usage

```java
import com.kintsugi.taxplatform.models.tenanted.PublicFeeTypeEnum;

PublicFeeTypeEnum value = PublicFeeTypeEnum.PENALTY;
```


## Values

| Name       | Value      |
| ---------- | ---------- |
| `PENALTY`  | PENALTY    |
| `INTEREST` | INTEREST   |
| `OTHER`    | OTHER      |
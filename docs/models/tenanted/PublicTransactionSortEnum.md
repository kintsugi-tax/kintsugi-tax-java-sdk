# PublicTransactionSortEnum

Sort keys for ``GET /transactions``. Defaults to ``date`` (newest first).

``totalAmount`` sorts numerically; ``status`` and ``country`` are categorical.

## Example Usage

```java
import com.kintsugi.taxplatform.models.tenanted.PublicTransactionSortEnum;

PublicTransactionSortEnum value = PublicTransactionSortEnum.DATE;
```


## Values

| Name           | Value          |
| -------------- | -------------- |
| `DATE`         | date           |
| `TOTAL_AMOUNT` | totalAmount    |
| `STATUS`       | status         |
| `COUNTRY`      | country        |
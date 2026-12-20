# PublicFilingSortEnum

Sort keys for ``GET /filings``.

A single primary sort key plus the ``id`` tiebreak (Decision 5). None of these is
index-backed, so a sorted variant sorts the whole matching set; the default (no
``sort``) is the id-ordered keyset walk.

## Example Usage

```java
import com.kintsugi.taxplatform.models.tenanted.PublicFilingSortEnum;

PublicFilingSortEnum value = PublicFilingSortEnum.STATUS;
```


## Values

| Name                  | Value                 |
| --------------------- | --------------------- |
| `STATUS`              | status                |
| `COUNTRY_CODE`        | countryCode           |
| `STATE_CODE`          | stateCode             |
| `START_DATE`          | startDate             |
| `END_DATE`            | endDate               |
| `DATE_FILED`          | dateFiled             |
| `AMOUNT`              | amount                |
| `TOTAL_TAX_LIABILITY` | totalTaxLiability     |
# PublicFilingStatusEnum

State of a return for one filing period.

``FILED`` is complete; ``FILING`` is in progress; ``SUBMITTED`` means the
return is with the tax authority and the payment is still due;
``PAUSED`` or ``ISSUE`` need action before the deadline; ``SKIPPED`` means
the period was intentionally not filed.

## Example Usage

```java
import com.kintsugi.taxplatform.models.tenanted.PublicFilingStatusEnum;

PublicFilingStatusEnum value = PublicFilingStatusEnum.UNFILED;
```


## Values

| Name        | Value       |
| ----------- | ----------- |
| `UNFILED`   | UNFILED     |
| `FILED`     | FILED       |
| `FILING`    | FILING      |
| `SUBMITTED` | SUBMITTED   |
| `PAUSED`    | PAUSED      |
| `SKIPPED`   | SKIPPED     |
| `CANCELLED` | CANCELLED   |
| `ISSUE`     | ISSUE       |
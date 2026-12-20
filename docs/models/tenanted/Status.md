# Status

Lifecycle state of the credit note. Send `CANCELLED` to reverse it without deleting it; amounts and lines are otherwise unaffected. Omit to keep the current status; it does NOT default to `COMMITTED`.

## Example Usage

```java
import com.kintsugi.taxplatform.models.tenanted.Status;

Status value = Status.PENDING;
```


## Values

| Name        | Value       |
| ----------- | ----------- |
| `PENDING`   | PENDING     |
| `COMMITTED` | COMMITTED   |
| `CANCELLED` | CANCELLED   |
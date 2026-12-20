# FieldErrorCode

Machine-readable ``code`` returned for a single invalid request field.

## Example Usage

```java
import com.kintsugi.taxplatform.models.tenanted.FieldErrorCode;

FieldErrorCode value = FieldErrorCode.MISSING;
```


## Values

| Name            | Value           |
| --------------- | --------------- |
| `MISSING`       | missing         |
| `INVALID_TYPE`  | invalid_type    |
| `INVALID_VALUE` | invalid_value   |
| `OUT_OF_RANGE`  | out_of_range    |
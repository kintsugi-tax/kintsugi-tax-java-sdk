# ImportFailureReasonEnum

Why an import failed, as published on the tenanted ``Import``.

There is no internal counterpart: the stored failure payload takes many
shapes, and ``domains.import_failure`` collapses them onto this vocabulary.
The values are the wire contract, so they never change once released.

## Example Usage

```java
import com.kintsugi.taxplatform.models.tenanted.ImportFailureReasonEnum;

ImportFailureReasonEnum value = ImportFailureReasonEnum.DUPLICATE_CONTENT;
```


## Values

| Name                    | Value                   |
| ----------------------- | ----------------------- |
| `DUPLICATE_CONTENT`     | duplicate_content       |
| `VIRUS_SCAN_FAILED`     | virus_scan_failed       |
| `UPLOAD_UNAVAILABLE`    | upload_unavailable      |
| `UPLOAD_SIZE_MISMATCH`  | upload_size_mismatch    |
| `UNSUPPORTED_FILE_TYPE` | unsupported_file_type   |
| `INVALID_WORKBOOK`      | invalid_workbook        |
| `VALIDATION_FAILED`     | validation_failed       |
| `IMPORT_FAILED`         | import_failed           |
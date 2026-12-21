# PublicImportStatusEnum

Frozen projection of the import lifecycle status.

Mirrors ``ImportStatusEnum`` except ``ARCHIVED``: an archived import is hidden
from every read on this surface (byte-identical 404), so the value can never
reach a response.

## Example Usage

```java
import com.kintsugi.taxplatform.models.tenanted.PublicImportStatusEnum;

PublicImportStatusEnum value = PublicImportStatusEnum.NEW;
```


## Values

| Name                 | Value                |
| -------------------- | -------------------- |
| `NEW`                | NEW                  |
| `SUBMITTED`          | SUBMITTED            |
| `VIRUS_SCAN_FAILED`  | VIRUS_SCAN_FAILED    |
| `VALIDATION_SUBMIT`  | VALIDATION_SUBMIT    |
| `VALIDATING`         | VALIDATING           |
| `VALIDATION_SUCCESS` | VALIDATION_SUCCESS   |
| `VALIDATION_FAILURE` | VALIDATION_FAILURE   |
| `IMPORT_STARTED`     | IMPORT_STARTED       |
| `IMPORTING`          | IMPORTING            |
| `FAILURE`            | FAILURE              |
| `SUCCESS`            | SUCCESS              |
| `CANCELLED`          | CANCELLED            |
| `CONFIRM_PENDING`    | CONFIRM_PENDING      |
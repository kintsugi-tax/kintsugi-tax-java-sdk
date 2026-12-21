# PublicConnectionSortEnum

Sort keys for ``GET /connections``. Omitted, the list is unsorted (id order).

## Example Usage

```java
import com.kintsugi.taxplatform.models.tenanted.PublicConnectionSortEnum;

PublicConnectionSortEnum value = PublicConnectionSortEnum.CREATED_AT;
```


## Values

| Name             | Value            |
| ---------------- | ---------------- |
| `CREATED_AT`     | createdAt        |
| `UPDATED_AT`     | updatedAt        |
| `LAST_SYNCED`    | lastSynced       |
| `STORE_NAME`     | storeName        |
| `STATUS`         | status           |
| `SOURCE`         | source           |
| `RECORDS_SYNCED` | recordsSynced    |
# PublicConnectionStatusEnum

Whether an integration connection is syncing.

``CONNECTION_ERROR`` means the last sync failed and imported data may be
stale; reconnect or fix credentials before trusting it.

## Example Usage

```java
import com.kintsugi.taxplatform.models.tenanted.PublicConnectionStatusEnum;

PublicConnectionStatusEnum value = PublicConnectionStatusEnum.ACTIVE;
```


## Values

| Name               | Value              |
| ------------------ | ------------------ |
| `ACTIVE`           | ACTIVE             |
| `INACTIVE`         | INACTIVE           |
| `CONNECTION_ERROR` | CONNECTION_ERROR   |
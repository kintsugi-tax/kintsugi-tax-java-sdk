# Processingstatus

How far the transaction has progressed through processing (address resolution, exemption, nexus, tax calculation). `PROCESSED` means tax calculation has completed.

## Example Usage

```java
import com.kintsugi.taxplatform.models.tenanted.Processingstatus;

Processingstatus value = Processingstatus.ADDRESS_DONE;
```


## Values

| Name                      | Value                     |
| ------------------------- | ------------------------- |
| `ADDRESS_DONE`            | ADDRESS_DONE              |
| `DEFERRED_FROM_FILING`    | DEFERRED_FROM_FILING      |
| `EXCLUDED_IN_CALCULATION` | EXCLUDED_IN_CALCULATION   |
| `EXEMPT_DONE`             | EXEMPT_DONE               |
| `NEEDS_REFETCH`           | NEEDS_REFETCH             |
| `NEXUS_DONE`              | NEXUS_DONE                |
| `PROCESSED`               | PROCESSED                 |
| `QUEUED`                  | QUEUED                    |
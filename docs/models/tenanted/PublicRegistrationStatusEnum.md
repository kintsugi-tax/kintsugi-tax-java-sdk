# PublicRegistrationStatusEnum

Where a jurisdiction registration stands in onboarding and filing.

``REGISTERED`` means returns can be filed. ``PROCESSING`` / ``VALIDATING``
mean setup is still in progress. ``SELF_MANAGED`` means the org files
outside Kintsugi.

## Example Usage

```java
import com.kintsugi.taxplatform.models.tenanted.PublicRegistrationStatusEnum;

PublicRegistrationStatusEnum value = PublicRegistrationStatusEnum.REGISTERED;
```


## Values

| Name                     | Value                    |
| ------------------------ | ------------------------ |
| `REGISTERED`             | REGISTERED               |
| `PROCESSING`             | PROCESSING               |
| `UNREGISTERED`           | UNREGISTERED             |
| `DEREGISTERING`          | DEREGISTERING            |
| `DEREGISTERED`           | DEREGISTERED             |
| `CANCELLED`              | CANCELLED                |
| `VALIDATING`             | VALIDATING               |
| `AWAITING_CLARIFICATION` | AWAITING_CLARIFICATION   |
| `SELF_MANAGED`           | SELF_MANAGED             |
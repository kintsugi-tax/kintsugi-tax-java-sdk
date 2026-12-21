# ExemptionExpand

Relations you can embed on an exemption read via the `expand` param.

Declared as the param's type so accepted values are published in OpenAPI and an
unknown value is a 422, like the `sort` / `order` enum params on this surface.

## Example Usage

```java
import com.kintsugi.taxplatform.models.tenanted.ExemptionExpand;

ExemptionExpand value = ExemptionExpand.CUSTOMER;
```


## Values

| Name       | Value      |
| ---------- | ---------- |
| `CUSTOMER` | customer   |
# PublicAddressTypeEnum

Which party or location each address on the transaction represents.

Tax jurisdiction usually follows ``SHIP_TO`` (or ``BILL_TO`` when there is
no ship-to). Include ``SHIP_FROM`` / ``BILL_FROM`` for origin-based rules
such as exports and reverse charge.

## Example Usage

```java
import com.kintsugi.taxplatform.models.tenanted.PublicAddressTypeEnum;

PublicAddressTypeEnum value = PublicAddressTypeEnum.BILL_TO;
```


## Values

| Name        | Value       |
| ----------- | ----------- |
| `BILL_TO`   | BILL_TO     |
| `SHIP_TO`   | SHIP_TO     |
| `SHIP_FROM` | SHIP_FROM   |
| `BILL_FROM` | BILL_FROM   |
# PublicCertificateReviewStatusEnum

Review status of a certificate uploaded against an exemption request.

## Example Usage

```java
import com.kintsugi.taxplatform.models.tenanted.PublicCertificateReviewStatusEnum;

PublicCertificateReviewStatusEnum value = PublicCertificateReviewStatusEnum.QUEUED;
```


## Values

| Name               | Value              |
| ------------------ | ------------------ |
| `QUEUED`           | QUEUED             |
| `PROCESSING`       | PROCESSING         |
| `UNSUPPORTED`      | UNSUPPORTED        |
| `SUGGESTED_REJECT` | SUGGESTED_REJECT   |
| `DUPLICATE`        | DUPLICATE          |
| `NEEDS_REVIEW`     | NEEDS_REVIEW       |
| `READY_TO_APPROVE` | READY_TO_APPROVE   |
| `APPROVED`         | APPROVED           |
| `REJECTED`         | REJECTED           |
# ExemptionCertificate

A certificate document attached to an exemption.


## Fields

| Field                                                      | Type                                                       | Required                                                   | Description                                                | Example                                                    |
| ---------------------------------------------------------- | ---------------------------------------------------------- | ---------------------------------------------------------- | ---------------------------------------------------------- | ---------------------------------------------------------- |
| `id`                                                       | *String*                                                   | :heavy_check_mark:                                         | Kintsugi's unique identifier for the certificate document. |                                                            |
| `fileName`                                                 | *String*                                                   | :heavy_check_mark:                                         | Name the file was uploaded under.                          | resale-certificate.pdf                                     |
| `mimeType`                                                 | *String*                                                   | :heavy_check_mark:                                         | Media type of the file.                                    | application/pdf                                            |
| `fileSizeBytes`                                            | *long*                                                     | :heavy_check_mark:                                         | Size of the file in bytes.                                 | 20481                                                      |
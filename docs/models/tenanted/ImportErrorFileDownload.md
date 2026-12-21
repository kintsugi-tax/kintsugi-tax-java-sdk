# ImportErrorFileDownload

Download instructions for an import's validation or row-processing error artifact.


## Fields

| Field                                                                                           | Type                                                                                            | Required                                                                                        | Description                                                                                     |
| ----------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| `downloadUrl`                                                                                   | *String*                                                                                        | :heavy_check_mark:                                                                              | Presigned URL to download the error artifact. Empty when the bytes are returned inline instead. |
| `expiresInSeconds`                                                                              | *long*                                                                                          | :heavy_check_mark:                                                                              | How long downloadUrl stays valid, in seconds. 0 when downloadUrl is empty.                      |
| `inlineContentBase64`                                                                           | *JsonNullable\<String>*                                                                         | :heavy_minus_sign:                                                                              | Base64-encoded error artifact bytes, present only when downloadUrl is empty.                    |
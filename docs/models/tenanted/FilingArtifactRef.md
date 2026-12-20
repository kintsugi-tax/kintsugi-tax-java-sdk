# FilingArtifactRef

One filing artifact: the attachment holding a filed return or payment document.


## Fields

| Field                                                                                                      | Type                                                                                                       | Required                                                                                                   | Description                                                                                                |
| ---------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| `id`                                                                                                       | *String*                                                                                                   | :heavy_check_mark:                                                                                         | Attachment id of the artifact. Download it through the attachments API (`GET /attachments/{id}/download`). |
| `fileName`                                                                                                 | *String*                                                                                                   | :heavy_check_mark:                                                                                         | Original file name of the artifact.                                                                        |
# BackFilingRequestResult

The filings created by a back-filing request (unapproved BACK_FILING rows).


## Fields

| Field                                                        | Type                                                         | Required                                                     | Description                                                  | Example                                                      |
| ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ |
| `created`                                                    | List\<[Filing](../../models/components/Filing.md)>           | :heavy_check_mark:                                           | The BACK_FILING filings created by this request, unapproved. |                                                              |
| `totalCreated`                                               | *long*                                                       | :heavy_check_mark:                                           | How many filings were created.                               | 2                                                            |
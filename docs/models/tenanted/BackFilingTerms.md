# BackFilingTerms

Current back-filing terms shown before a BACK_FILING approval.


## Fields

| Field                                              | Type                                               | Required                                           | Description                                        |
| -------------------------------------------------- | -------------------------------------------------- | -------------------------------------------------- | -------------------------------------------------- |
| `id`                                               | *String*                                           | :heavy_check_mark:                                 | Identifier of the current terms version.           |
| `version`                                          | *long*                                             | :heavy_check_mark:                                 | Monotonic version number of the terms.             |
| `timeline`                                         | *String*                                           | :heavy_check_mark:                                 | Timeline copy shown to the customer.               |
| `penaltiesAndInterest`                             | *String*                                           | :heavy_check_mark:                                 | Penalties-and-interest copy shown to the customer. |
| `whatYouAreApproving`                              | *String*                                           | :heavy_check_mark:                                 | Summary of what approving the terms commits to.    |
| `fees`                                             | *String*                                           | :heavy_check_mark:                                 | Fees copy shown to the customer.                   |
| `helpArticleUrl`                                   | *JsonNullable\<String>*                            | :heavy_minus_sign:                                 | Link to the help article, if any.                  |
| `helpArticleLabel`                                 | *String*                                           | :heavy_check_mark:                                 | Label for the help-article link.                   |
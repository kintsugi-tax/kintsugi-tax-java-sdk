# BackFilingRequestCreate

Body for requesting back-filings across one or more registrations.


## Fields

| Field                                                                                                      | Type                                                                                                       | Required                                                                                                   | Description                                                                                                |
| ---------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| `requests`                                                                                                 | List\<[BackFilingRequestRegistrationInput](../../models/components/BackFilingRequestRegistrationInput.md)> | :heavy_check_mark:                                                                                         | The registrations and periods to request back-filings for.                                                 |
| `notes`                                                                                                    | *JsonNullable\<String>*                                                                                    | :heavy_minus_sign:                                                                                         | Optional note recorded on each created filing.                                                             |
# BackFilingRequestRegistrationInput

A registration and the periods to back-file under it.


## Fields

| Field                                                                                          | Type                                                                                           | Required                                                                                       | Description                                                                                    |
| ---------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- |
| `registrationId`                                                                               | *String*                                                                                       | :heavy_check_mark:                                                                             | The registration to back-file under.                                                           |
| `periods`                                                                                      | List\<[BackFilingRequestPeriodInput](../../models/components/BackFilingRequestPeriodInput.md)> | :heavy_check_mark:                                                                             | The periods to back-file, each within the eligible options.                                    |
# BackFilingRequestPeriod

One eligible back-filing period for a registration.


## Fields

| Field                                                                           | Type                                                                            | Required                                                                        | Description                                                                     |
| ------------------------------------------------------------------------------- | ------------------------------------------------------------------------------- | ------------------------------------------------------------------------------- | ------------------------------------------------------------------------------- |
| `startDate`                                                                     | [LocalDate](https://docs.oracle.com/javase/8/docs/api/java/time/LocalDate.html) | :heavy_check_mark:                                                              | First day of the period, as YYYY-MM-DD.                                         |
| `endDate`                                                                       | [LocalDate](https://docs.oracle.com/javase/8/docs/api/java/time/LocalDate.html) | :heavy_check_mark:                                                              | Last day of the period, as YYYY-MM-DD.                                          |
| `label`                                                                         | *String*                                                                        | :heavy_check_mark:                                                              | Human-readable period label.                                                    |
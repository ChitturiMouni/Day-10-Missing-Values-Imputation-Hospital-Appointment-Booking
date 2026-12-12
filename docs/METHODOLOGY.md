# Methodology

## 1. Inspect dirty data
Count missing cells by column and compute missing percentages. Review whether missingness is random, systematic, or caused by workflow events before selecting an imputation method.

## 2. Standard deviation
For numeric fields, report sample and population standard deviation. Standard deviation measures dispersion around the mean; it does not identify or repair missing values. The report uses observed numeric values and excludes nulls.

## 3. Forward fill
`ffill` carries the most recent non-missing value down to later rows. It is suitable only when row order has a meaningful temporal or grouped sequence. Initial missing values remain missing.

## 4. Backward fill
`bfill` uses the next observed value to fill earlier gaps. It can introduce future information into historical records, so avoid it in predictive model training or real-time workflows unless that information would genuinely have been available.

## 5. Two-direction fill
`ffill_bfill` runs forward fill and then backward fill. This can fill leading and trailing gaps when a valid value exists somewhere in the series. Entirely missing columns/groups remain missing.

## 6. Grouping and ordering
Sort by a reliable timestamp before time-based filling. Use `group_by` for independent sequences, such as doctor or department. Validate that the grouping reflects the process being modeled.

## 7. Validation
Compare `missing_before` and `missing_after`. Investigate remaining gaps rather than automatically forcing every field to be complete. Keep IDs and outcome fields excluded unless a documented rule explicitly permits otherwise.

-- One-off fix for intake records completed before the net-weight fix.
-- net_weight is generated as gross_weight - tare_weight, but tare_weight was
-- never saved, so net_weight was always NULL. This fills gross/tare from the
-- two weighings for every completed record that is still missing tare.
-- Safe to run more than once.
UPDATE intake
SET gross_weight = ROUND(GREATEST(fine_bran_given, second_weight)),
    tare_weight  = ROUND(LEAST(fine_bran_given, second_weight))
WHERE second_weight > 0
  AND tare_weight IS NULL;

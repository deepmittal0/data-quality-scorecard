-- Prioritize validation rules by affected row count.
SELECT rule,COUNT(DISTINCT source_row) AS affected_rows
FROM observations
GROUP BY rule
ORDER BY affected_rows DESC,rule;

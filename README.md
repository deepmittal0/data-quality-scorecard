# Data Quality Scorecard & Validation Framework

A compact rule-based quality checker for missing values, duplicate rows, outliers, and malformed email values.

## Run
```bash
python -m pip install -r requirements.txt
python src/validate.py
```
Outputs a row-level issue log and a quality scorecard. Example data is synthetic.

## Worked example

Prioritize validation rules by affected row count. Run the example from the repository root using Python 3. It uses the standard library and opens an in-memory database.

```sh
python example/run.py
```

### Expected output

```text
rule | affected_rows
EMAIL_FORMAT | 2
NOT_NULL | 1
```

Change the synthetic observations in [fixture.sql](example/fixture.sql), then rerun to see how the result changes. The calculation and ordering are in [report.sql](example/report.sql).

[Watch the illustrated example (MP4)](example/walkthrough.mp4)

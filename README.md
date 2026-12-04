# Data Quality Scorecard & Validation Framework

![Which rule caught the most rows? Count distinct affected rows for each rule, then rank the rules by impact. rule: EMAIL_FORMAT   ·   affected rows: 2](assets/project-illustration.jpg)

A compact rule-based quality checker for missing values, duplicate rows, outliers, and malformed email values.

## Run
```bash
python -m pip install -r requirements.txt
python src/validate.py
```
Outputs a row-level issue log and a quality scorecard. Example data is synthetic.

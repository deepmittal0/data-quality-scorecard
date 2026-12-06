# Data Quality Scorecard & Validation Framework

![Project illustration](assets/project-illustration.jpg)

A rule-based Python data-quality checker that identifies missing values, duplicate rows, outliers and malformed emails in synthetic datasets.

## Problem
Errors in incoming datasets can propagate into analytics, reconciliations and operational reports. A scorecard helps identify where remediation should begin.

## Solution

```mermaid
flowchart LR
 A[Input dataset] --> B[Validation rules]
 B --> C[Row-level issues]
 B --> D[Quality scorecard]
 C --> E[Review and remediation]
 D --> E
```

## Quick start
```bash
python -m pip install -r requirements.txt
python src/validate.py
```

## Outputs
A row-level issue log and a data-quality scorecard.

## Design decisions
Keep rule-level findings available rather than relying on a single aggregate score. A flagged outlier is a candidate for review, not necessarily a mistake.

## Limitations and next steps
Synthetic data only. Rule thresholds should be reviewed for each dataset. Configurable YAML rules, additional test coverage, and automated explanations are future enhancements.

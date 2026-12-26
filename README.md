# Data Cleaning Pipeline Demo
This repository contains a reusable Python data cleaning script. It transforms messy raw data into standardized, analysis-ready dataset.

## What problems exist in raw dirty data
Raw datasets usually contain multiple quality issues:
1. Missing values: empty cells, placeholder text (`null`, `unknown`, `N/A`)
2. Wrong data types: numbers stored as text, invalid date formats
3. Inconsistent text: extra spaces, mixed uppercase/lowercase, irregular strings
4. Duplicate records
5. Extreme outliers that distort analysis results

## Modifications applied to raw data (Compared with dirty raw data)
| Cleaning Step | Action | Benefit for your business |
| :--- | :--- | :--- |
| Missing value handling | Remove rows with excessive missing fields; fill remaining missing numeric values with median, text fields with "Unknown" | Avoid biased analysis caused by empty data |
| Data type correction | Convert text numbers to numeric type; parse strings into standard datetime | Ensure calculations and time-series analysis work correctly |
| Text standardization | Trim spaces, unify letter case, format names/emails/cities | Guarantee consistent filtering and grouping |
| Duplicate removal | Delete repeated records | Prevent double counting in reports and dashboards |
| Outlier capping | Limit extreme values via IQR method instead of deleting rows | Keep data volume stable while eliminating distortion from abnormal values |

## How to use this script
1. Install dependencies

```bash
pip install -r requirements.txt
```

2. Put your raw CSV file, rename it as `raw_data.csv`
3. Modify configuration parameters at the top of `data_cleaning_v1.py` according to your dataset columns
4. Run the script
```bash
python data_cleaning_v1.py
```

5. Get cleaned output file: `cleaned_data.csv`

## Customization Guide
All adjustable parameters are placed at the top of `data_cleaning.py`:
- `RAW_FILE_PATH`: path of your input file
- `OUTPUT_FILE_PATH`: path of cleaned output file
- `NUMERIC_COLUMNS`: list of numeric columns in your data
- `TEXT_COLUMNS`: list of text columns to standardize
- `DATE_COLUMNS`: list of date columns
- `MISSING_ROW_DROP_THRESHOLD`: threshold to drop incomplete rows

You can easily adjust these parameters without rewriting core logic.

# SDG 4 Education Data Processing Case Study

## Overview

This project demonstrates a reproducible Python-based workflow for processing, validating, cleaning and reporting on multi-country education indicator submissions.

The case study uses synthetic education data to simulate common challenges encountered when consolidating country-level submissions, including inconsistent data structures, missing values, invalid labels, duplicate records and indicator calculation discrepancies.

**Important:** All datasets, validation rules and indicator calculation examples in this project are synthetic and illustrative. They do not represent official UNESCO Institute for Statistics (UIS) data, methodologies or validation rules.

## Objectives

The project demonstrates how to:

- Generate synthetic country-level education data submissions.
- Ingest and standardise files with different structures.
- Apply data validation and quality checks.
- Clean and standardise incoming data while documenting unresolved issues.
- Recalculate and assess indicator values.
- Consolidate country-level processing results.
- Generate country review reports and summary visualisations.
- Develop reusable reporting functions and unit tests.

## Project Workflow

The workflow is organised into six Jupyter notebooks:

| Notebook | Description |
|---|---|
| `01_sample_data_generation` | Generate synthetic country submissions |
| `02_data_ingestion` | Ingest and standardise different file structures |
| `03_data_validation` | Identify missing, invalid and inconsistent data |
| `04_data_cleaning` | Standardise values and document unresolved issues |
| `05_indicator_processing` | Recalculate and assess indicator values |
| `06_consolidation_and_reporting` | Consolidate results and generate reports |

An additional reporting notebook demonstrates the use of reusable functions from `src/reporting.py`.

## Data Processing and Quality Assurance

The workflow includes checks for:

- Missing and duplicate records.
- Invalid country codes and inconsistent country labels.
- Unexpected gender categories.
- Invalid reporting years.
- Invalid indicator codes.
- Inconsistent age-group labels.
- Missing or invalid numerators and denominators.
- Indicator values outside illustrative permitted ranges.
- Differences between submitted and recalculated indicator values.

Cleaning actions and unresolved issues are recorded to support transparency and traceability.

## Indicator Processing

The illustrative indicator calculation uses:

`(numerator / denominator) * 100`

Processing outcomes are classified as:

- **Pass:** Submitted and recalculated values agree within the illustrative tolerance.
- **Flag for review:** Submitted and recalculated values differ.
- **Unable to calculate or compare:** Required input values are missing or invalid.

This example is intended to demonstrate processing logic, not to prescribe an official SDG 4 indicator methodology.

## Reporting and Outputs

The project produces:

- Consolidated and cleaned datasets.
- Indicator processing results.
- Data cleaning and unresolved issue logs.
- Country-level validation summaries.
- Country-level indicator summaries.
- Consolidated country review reports.
- Excel reporting workbooks.
- Visualisations of country processing status and pass rates.

## Project Structure

```text
sdg4-education-data-processing/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── 01_sample_data_generation.ipynb
│   ├── 02_data_ingestion.ipynb
│   ├── 03_data_validation.ipynb
│   ├── 04_data_cleaning.ipynb
│   ├── 05_indicator_processing.ipynb
│   ├── 06_consolidation_and_reporting.ipynb
│   └── 06_consolidation_and_reporting_with_functions.ipynb
│
├── outputs/
│   └── reports/
│
├── src/
│   └── reporting.py
│
├── tests/
│   └── test_reporting.py
│
├── requirements.txt
└── README.md
```

## Technologies

- Python
- pandas
- NumPy
- Jupyter Notebook
- Matplotlib
- openpyxl
- pytest

## Running the Project

Clone the repository:

```bash
git clone https://github.com/mcclelling/sdg4-education-data-processing.git
cd sdg4-education-data-processing
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the notebooks sequentially, starting with `01_sample_data_generation.ipynb`.

Run the unit tests:

```bash
python -m pytest -v
```

## Testing

The reporting module includes unit tests covering country-level report reconciliation, indicator summaries, consolidated reporting and automated recommendations.

## Scope and Limitations

This is a portfolio case study developed to demonstrate practical data processing, quality assurance, automation and reporting capabilities.

The synthetic data and illustrative business rules should not be interpreted as official UIS specifications or SDG 4 indicator calculation guidance.
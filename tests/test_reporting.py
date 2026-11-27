import pandas as pd

from src.reporting import (
    reconcile_country_report,
    create_country_indicator_summary,
    create_consolidated_country_report,
    generate_country_recommendations
)

def test_reconcile_country_report():

    data = pd.DataFrame({
        "source_country": ["GHA", "KEN"],
        "Pass": [8, 9],
        "Flag for review": [1, 1],
        "Unable to calculate or compare": [1, 0],
        "total_records": [10, 10]
    })

    result = reconcile_country_report(data)

    assert result["reconciliation_check"].all()
    assert result["status_total"].tolist() == [10, 10]

from src.reporting import create_country_indicator_summary


def test_create_country_indicator_summary():

    data = pd.DataFrame({
        "source_country": ["GHA", "GHA", "KEN", "KEN"],
        "indicator_code": ["ENROLMENT_RATE"] * 4,
        "calculation_status": [
            "Pass",
            "Flag for review",
            "Pass",
            "Flag for review"
        ],
        "record_count": [8, 2, 9, 1]
    })

    result = create_country_indicator_summary(data)
    # print(result.to_string(index=False))

    gha = result[result["source_country"] == "GHA"].iloc[0]
    ken = result[result["source_country"] == "KEN"].iloc[0]

    assert gha["total_records"] == 10
    assert gha["pass_percentage"] == 80.0

    assert ken["total_records"] == 10
    assert ken["pass_percentage"] == 90.0


def test_create_consolidated_country_report():

    country_indicator_summary = pd.DataFrame({
        "source_country": ["GHA", "KEN"],
        "Pass": [8, 9],
        "Flag for review": [2, 1],
        "Unable to calculate or compare": [0, 0],
        "total_records": [10, 10],
        "pass_percentage": [80.0, 90.0]
    })

    country_validation = pd.DataFrame({
        "source_country": ["GHA", "KEN"],
        "invalid_country_codes": [0, 1],
        "invalid_years": [0, 0]
    })

    result = create_consolidated_country_report(
        country_indicator_summary,
        country_validation
    )

    assert len(result) == 2
    assert "invalid_country_codes" in result.columns

    gha = result[result["source_country"] == "GHA"].iloc[0]
    ken = result[result["source_country"] == "KEN"].iloc[0]

    assert gha["pass_percentage"] == 80.0
    assert ken["pass_percentage"] == 90.0
    assert gha["invalid_country_codes"] == 0
    assert ken["invalid_country_codes"] == 1

def test_generate_country_recommendations():

    row = pd.Series({
        "Flag for review": 2,
        "Unable to calculate or compare": 1,
        "invalid_country_codes": 1,
        "Unexpected_gender": 0,
        "invalid_years": 0,
        "invalid_indicators": 0,
        "invalid_age_groups": 0,
        "indicator_out_of_range": 0
    })

    result = generate_country_recommendations(row)

    assert len(result) == 3

    assert (
        "Review indicator values that do not match recalculated results."
        in result
    )

    assert (
        "Check missing or invalid numerator and denominator values."
        in result
    )

    assert (
        "Confirm country codes against the expected country reference."
        in result
    )

def test_generate_country_recommendations_no_issues():

    row = pd.Series({
        "Flag for review": 0,
        "Unable to calculate or compare": 0,
        "invalid_country_codes": 0,
        "Unexpected_gender": 0,
        "invalid_years": 0,
        "invalid_indicators": 0,
        "invalid_age_groups": 0,
        "indicator_out_of_range": 0
    })

    result = generate_country_recommendations(row)

    assert result == ["No outstanding issues identified."]
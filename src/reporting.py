def generate_country_recommendations(row):

    recommendations = []

    if row["Flag for review"] > 0:
        recommendations.append(
            "Review indicator values that do not match recalculated results."
        )

    if row["Unable to calculate or compare"] > 0:
        recommendations.append(
            "Check missing or invalid numerator and denominator values."
        )

    if row["invalid_country_codes"] > 0:
        recommendations.append(
            "Confirm country codes against the expected country reference."
        )

    if row["Unexpected_gender"] > 0:
        recommendations.append(
            "Standardise gender labels using the agreed categories."
        )

    if row["invalid_years"] > 0:
        recommendations.append(
            "Review reported years against the accepted reporting period."
        )

    if row["invalid_indicators"] > 0:
        recommendations.append(
            "Confirm indicator codes against the indicator reference list."
        )

    if row["invalid_age_groups"] > 0:
        recommendations.append(
            "Confirm age-group definitions and resolve invalid age ranges."
        )

    if row["indicator_out_of_range"] > 0:
        recommendations.append(
            "Review indicator values outside the permitted range."
        )

    if not recommendations:
        recommendations.append("No outstanding issues identified.")

    return recommendations

def create_country_indicator_summary(df):

    summary = (
        df.pivot_table(
            index="source_country",
            columns="calculation_status",
            values="record_count",
            aggfunc="sum",
            fill_value=0
        )
        .reset_index()
    )

    status_columns = [
        "Pass",
        "Flag for review",
        "Unable to calculate or compare"
    ]

    for status in status_columns:
        if status not in summary.columns:
            summary[status] = 0

    summary["total_records"] = summary[status_columns].sum(axis=1)

    summary["pass_percentage"] = (
        summary["Pass"] / summary["total_records"] * 100
    )

    return summary

import pandas as pd
def create_consolidated_country_report(
    country_indicator_summary,
    country_validation
):

    consolidated_report = pd.merge(
        country_indicator_summary,
        country_validation,
        on="source_country",
        how="left"
    )

    return consolidated_report

def reconcile_country_report(df):

    df = df.copy()

    df["status_total"] = (
        df["Pass"]
        + df["Flag for review"]
        + df["Unable to calculate or compare"]
    )

    df["reconciliation_check"] = (
        df["status_total"] == df["total_records"]
    )

    return df
"""
Clinic No-Show Reporter
A beginner-friendly Python script using only the Python standard library.
"""

import csv
import json
import os
from collections import defaultdict
from datetime import datetime


def get_age_group(age_value):
    """Return a simple patient age group."""
    try:
        age = int(age_value)
    except (TypeError, ValueError):
        return "Unknown"

    if age < 0:
        return "Unknown"
    elif age <= 17:
        return "Children/Teens"
    elif age <= 39:
        return "Young Adults"
    elif age <= 59:
        return "Adults"
    else:
        return "Seniors"


def get_weekday(date_value):
    """Convert AppointmentDay into a weekday name."""
    try:
        appointment_date = datetime.fromisoformat(
            date_value.replace("Z", "+00:00")
        )
        return appointment_date.strftime("%A")
    except (TypeError, ValueError):
        return "Unknown"


def update_stats(stats, group_name, is_no_show):
    """Update appointment counts for one reporting group."""
    stats[group_name]["appointments"] += 1
    if is_no_show:
        stats[group_name]["no_shows"] += 1


def calculate_rate(no_shows, appointments):
    """Calculate no-show percentage safely."""
    if appointments == 0:
        return 0.0
    return round((no_shows / appointments) * 100, 2)


def create_report(input_file, output_folder="."):
    """Read the appointment CSV and create CSV and JSON reports."""
    clinic_stats = defaultdict(lambda: {"appointments": 0, "no_shows": 0})
    weekday_stats = defaultdict(lambda: {"appointments": 0, "no_shows": 0})
    patient_group_stats = defaultdict(lambda: {"appointments": 0, "no_shows": 0})

    total_appointments = 0
    total_no_shows = 0

    with open(input_file, mode="r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        required_columns = {"No-show", "Neighbourhood", "AppointmentDay", "Age"}
        missing_columns = required_columns - set(reader.fieldnames or [])
        if missing_columns:
            raise ValueError(
                "The input file is missing required columns: "
                + ", ".join(sorted(missing_columns))
            )

        for row in reader:
            total_appointments += 1
            is_no_show = row["No-show"].strip().lower() == "yes"

            if is_no_show:
                total_no_shows += 1

            clinic = row["Neighbourhood"].strip() or "Unknown"
            weekday = get_weekday(row["AppointmentDay"])
            patient_group = get_age_group(row["Age"])

            update_stats(clinic_stats, clinic, is_no_show)
            update_stats(weekday_stats, weekday, is_no_show)
            update_stats(patient_group_stats, patient_group, is_no_show)

    report_rows = []

    def add_group_rows(category, grouped_stats):
        for group_name in sorted(grouped_stats):
            appointments = grouped_stats[group_name]["appointments"]
            no_shows = grouped_stats[group_name]["no_shows"]
            report_rows.append({
                "category": category,
                "group": group_name,
                "appointments": appointments,
                "no_shows": no_shows,
                "attended": appointments - no_shows,
                "no_show_rate_pct": calculate_rate(no_shows, appointments)
            })

    add_group_rows("Clinic (Neighbourhood)", clinic_stats)
    add_group_rows("Weekday", weekday_stats)
    add_group_rows("Patient Age Group", patient_group_stats)

    overall_summary = {
        "total_appointments": total_appointments,
        "total_no_shows": total_no_shows,
        "total_attended": total_appointments - total_no_shows,
        "overall_no_show_rate_pct": calculate_rate(
            total_no_shows, total_appointments
        )
    }

    os.makedirs(output_folder, exist_ok=True)
    csv_path = os.path.join(output_folder, "summary.csv")
    json_path = os.path.join(output_folder, "summary.json")

    fieldnames = [
        "category", "group", "appointments", "no_shows",
        "attended", "no_show_rate_pct"
    ]

    with open(csv_path, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(report_rows)

    json_report = {
        "overall_summary": overall_summary,
        "breakdown": report_rows
    }

    with open(json_path, mode="w", encoding="utf-8") as file:
        json.dump(json_report, file, indent=4)

    print("Report created successfully.")
    print("Overall summary:")
    for key, value in overall_summary.items():
        print(f"{key}: {value}")
    print(f"\nSaved: {csv_path}")
    print(f"Saved: {json_path}")


if __name__ == "__main__":
    import os

    input_path = input("Enter the path to the original appointment CSV file: ").strip()
    create_report(input_path)


# Clinic No-Show Reporter

## Project Overview

A simple Python tool that reads medical appointment data and calculates no-show statistics by clinic, weekday, and patient group.

## Dataset

[Kaggle Medical Appointment No-Shows](https://www.kaggle.com/datasets/joniarroba/noshowappointments)

The project uses the original CSV dataset: `KaggleV2-May-2016.csv`.

## Important Assumption

The dataset does not contain a separate clinic identifier or clinic name. Therefore, the **Neighbourhood** column is used as a substitute for clinic throughout this project.

## Statistics Generated

- Total appointments, attended appointments, and no-shows.
- No-show rate by neighbourhood (treated as clinic).
- No-show rate by weekday.
- No-show rate by patient age group.

### Patient Age Groups

- Children/Teens: 0–17
- Young Adults: 18–39
- Adults: 40–59
- Seniors: 60+
- Unknown: Invalid or negative age.

## No-Show Rate

`No-show Rate (%) = (No-shows / Total Appointments) × 100`

## Technologies

- Python 3
- csv
- json
- collections
- datetime
- os

Only Python's built-in modules are used. No external libraries are required.

## How to Run

1. Place `clinic_no_show_reporter.py` and `KaggleV2-May-2016.csv` in the same folder.
2. Open the project folder in VS Code.
3. Run:

   `python clinic_no_show_reporter.py`

4. The reports will be generated automatically.

## Output Files

- `summary.csv` – Grouped appointment statistics and no-show rates.
- `summary.json` – Overall summary and grouped statistics.

## Note

The cleaned dataset and EDA are maintained separately. This project performs its reporting directly on the original dataset.

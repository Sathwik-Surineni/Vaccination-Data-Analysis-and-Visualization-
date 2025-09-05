import pandas as pd

# Load datasets (read_excel for .xlsx files)
coverage = pd.read_excel("data/coverage-data.xlsx")
incidence = pd.read_excel("data/incidence-rate-data.xlsx")
cases = pd.read_excel("data/reported-cases-data.xlsx")
intro = pd.read_excel("data/vaccine-introduction-data.xlsx")
schedule = pd.read_excel("data/vaccine-schedule-data.xlsx")

# Handle missing values
coverage.fillna(0, inplace=True)
incidence.fillna(0, inplace=True)
cases.fillna(0, inplace=True)

# Normalize column names
coverage.columns = coverage.columns.str.lower().str.replace(" ", "_")
incidence.columns = incidence.columns.str.lower().str.replace(" ", "_")

# Make sure 'cleaned' folder exists
import os  # noqa: E402
os.makedirs("cleaned", exist_ok=True)

# Save cleaned data to CSV (for easier loading into SQL later)
coverage.to_csv("cleaned/coverage_cleaned.csv", index=False)
incidence.to_csv("cleaned/incidence_cleaned.csv", index=False)
cases.to_csv("cleaned/cases_cleaned.csv", index=False)
intro.to_csv("cleaned/intro_cleaned.csv", index=False)
schedule.to_csv("cleaned/schedule_cleaned.csv", index=False)

print("✅ Data cleaned and saved to 'cleaned/' folder.")

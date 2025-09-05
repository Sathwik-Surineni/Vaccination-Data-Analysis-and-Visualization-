import pandas as pd
from sqlalchemy import create_engine, text
import os
from urllib.parse import quote_plus

# ---------- CONFIGURE YOUR DB CREDENTIALS ----------
DB_USER = "root"         # or the user you created
DB_PASS = quote_plus("Vinnu@143")   # Encode special characters like @
DB_HOST = "localhost"
DB_PORT = 3306
DB_NAME = "vaccination_db"

# Folder containing your cleaned CSV files
CLEANED_DIR = "CLEANED_DIR"   # matches your folder name in VS Code
# ---------------------------------------------------

def read_csv_file(filename):
    """Helper to safely load CSVs"""
    path = os.path.join(CLEANED_DIR, filename)
    if not os.path.exists(path):
        raise FileNotFoundError(f"{path} not found. Make sure the file is inside {CLEANED_DIR}/")
    return pd.read_csv(path)

# Load cleaned datasets
coverage = read_csv_file("coverage_cleaned.csv")
incidence = read_csv_file("incidence_cleaned.csv")
cases = read_csv_file("cases_cleaned.csv")
intro = read_csv_file("intro_cleaned.csv")
schedule = read_csv_file("schedule_cleaned.csv")

# 🚨 FIX: rename reserved keyword column
if "group" in coverage.columns:
    coverage = coverage.rename(columns={"group": "group_name"})

# Connect to MySQL
print("🔗 Connecting to MySQL...")
engine = create_engine(f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}")

# Disable foreign key checks temporarily (to avoid load errors)
with engine.begin() as conn:
    conn.execute(text("SET FOREIGN_KEY_CHECKS=0;"))

# Upload data into SQL tables safely
print("⬆️ Uploading coverage data...")
coverage.to_sql("coverage", engine, if_exists="replace", index=False, chunksize=100)


print("⬆️ Uploading incidence data...")
incidence.to_sql("incidence", engine, if_exists="replace", index=False, chunksize=100)

print("⬆️ Uploading reported cases...")
cases.to_sql("reported_cases", engine, if_exists="replace", index=False, chunksize=100)

print("⬆️ Uploading vaccine introduction...")
intro.to_sql("vaccine_introduction", engine, if_exists="replace", index=False, chunksize=100)

print("⬆️ Uploading vaccine schedule...")
schedule.to_sql("vaccine_schedule", engine, if_exists="replace", index=False, chunksize=100)

# Re-enable foreign key checks
with engine.begin() as conn:
    conn.execute(text("SET FOREIGN_KEY_CHECKS=1;"))

print("✅ All cleaned CSVs successfully loaded into MySQL!")

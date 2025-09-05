import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
import plotly.express as px
from urllib.parse import quote_plus

# ---------- DB CONFIG ----------
DB_USER = "root"
DB_PASS = quote_plus("Vinnu@143")   # encode @
DB_HOST = "localhost"
DB_PORT = 3306
DB_NAME = "vaccination_db"
# -------------------------------

# Connect to MySQL
engine = create_engine(f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}")

# Streamlit settings
st.set_page_config(page_title="Global Vaccination Dashboard", layout="wide")
st.title("🌍 Global Vaccination Data Analysis & Visualization")

st.sidebar.header("🔎 Filters")

# Sidebar: Country selection
countries = pd.read_sql("SELECT DISTINCT name FROM coverage ORDER BY name", engine)
selected_country = st.sidebar.selectbox("Select a Country", countries["name"].tolist())

# Sidebar: Year filter
years = pd.read_sql("SELECT DISTINCT year FROM coverage ORDER BY year", engine)
selected_year = st.sidebar.selectbox("Select a Year", years["year"].tolist())

# ----------------------------------------------------
# 1. Vaccination Coverage
# ----------------------------------------------------
st.header(f"📊 Vaccination Coverage Trends in {selected_country}")

coverage_df = pd.read_sql(f"""
    SELECT * FROM coverage 
    WHERE name='{selected_country}'
    ORDER BY year
""", engine)

if not coverage_df.empty:
    fig = px.line(
        coverage_df, x="year", y="coverage", color="antigen",
        markers=True,
        title=f"Coverage Over Time in {selected_country}"
    )
    st.plotly_chart(fig, use_container_width=True)
else:
    st.warning("No coverage data available.")

# ----------------------------------------------------
# 2. Disease Incidence
# ----------------------------------------------------
st.header(f"🦠 Disease Incidence in {selected_country}")

incidence_df = pd.read_sql(f"""
    SELECT * FROM incidence
    WHERE name='{selected_country}'
    ORDER BY year
""", engine)

if not incidence_df.empty:
    fig = px.bar(
        incidence_df, x="year", y="incidence_rate", color="disease",
        barmode="group",
        title=f"Disease Incidence Rate in {selected_country}"
    )
    st.plotly_chart(fig, use_container_width=True)
else:
    st.warning("No incidence data available.")

# ----------------------------------------------------
# 3. Reported Cases
# ----------------------------------------------------
st.header(f"📉 Reported Cases in {selected_country}")

cases_df = pd.read_sql(f"""
    SELECT * FROM reported_cases
    WHERE name='{selected_country}'
    ORDER BY year
""", engine)

if not cases_df.empty:
    fig = px.area(
        cases_df, x="year", y="cases", color="disease",
        title=f"Reported Cases of Diseases in {selected_country}"
    )
    st.plotly_chart(fig, use_container_width=True)
else:
    st.warning("No reported cases data available.")

# ----------------------------------------------------
# 4. Vaccine Introduction Timeline
# ----------------------------------------------------
st.header(f"💉 Vaccine Introduction in {selected_country}")

intro_df = pd.read_sql(f"""
    SELECT * FROM vaccine_introduction
    WHERE name='{selected_country}'
    ORDER BY year
""", engine)

if not intro_df.empty:
    fig = px.scatter(
        intro_df, x="year", y="antigen", color="intro_status",
        size_max=15,
        title=f"Vaccine Introduction Timeline in {selected_country}"
    )
    st.plotly_chart(fig, use_container_width=True)
else:
    st.warning("No vaccine introduction data available.")

# ----------------------------------------------------
# 5. Vaccine Schedule
# ----------------------------------------------------
st.header(f"📅 Vaccine Schedule in {selected_country}")

schedule_df = pd.read_sql(f"""
    SELECT * FROM vaccine_schedule
    WHERE name='{selected_country}'
""", engine)

if not schedule_df.empty:
    st.dataframe(schedule_df[["schedule", "antigen"]])
else:
    st.warning("No vaccine schedule data available.")

# ----------------------------------------------------
# 6. Global Comparison (Extra Professional Touch)
# ----------------------------------------------------
st.header("🌐 Global Comparison")

global_coverage = pd.read_sql("""
    SELECT year, antigen, AVG(coverage) as avg_coverage
    FROM coverage
    GROUP BY year, antigen
    ORDER BY year
""", engine)

if not global_coverage.empty:
    fig = px.line(
        global_coverage, x="year", y="avg_coverage", color="antigen",
        markers=True,
        title="Global Average Vaccination Coverage"
    )
    st.plotly_chart(fig, use_container_width=True)

st.success("✅ Dashboard loaded successfully!")

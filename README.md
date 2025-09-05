#  Vaccination Data Analysis and Visualization

##  Overview
This project explores **global vaccination data** to analyze coverage rates, disease incidence, and the impact of vaccine introduction programs.  
It combines **Python (data cleaning), MySQL (database management), and Power BI (interactive dashboard)** to deliver data-driven insights for public health decision-making.

---

##  Objectives
- Clean and preprocess vaccination datasets for consistency and reliability.
- Store data in a **normalized SQL database** with relationships between tables.
- Build **Power BI dashboards** to visualize:
  - Vaccination coverage across countries & regions.
  - Incidence rates of diseases over time.
  - Correlation between vaccine introduction and disease reduction.
- Provide **business use cases** and actionable insights for health organizations.

---

##  Tech Stack
- **Python** → Data cleaning, preprocessing (Pandas, NumPy).
- **MySQL** → Structured relational database for vaccination data.
- **Power BI** → Dashboards, slicers, KPIs, and geographical insights.
- **GitHub** → Version control & project hosting.

---

##  Dashboard Highlights
The Power BI dashboard includes:
- **KPI Cards** → Average Coverage %, Average Incidence Rate, Total Cases.
- **Geographical Heatmap** → Vaccination coverage by country/region.
- **Line Charts** → Coverage by Antigen & Incidence Rate by Disease across years.
- **Donut Chart** → Distribution of cases by disease.
- **Table View** → Country-wise vaccine coverage with target population and doses.
- **Interactive Filters (Slicers)** → Year, WHO Region, Antigen.

---

##  Business Use Cases
- **Public Health Strategy** → Identify regions with low coverage for targeted campaigns.
- **Disease Prevention** → Detect high incidence despite vaccination → evaluate vaccine efficacy.
- **Resource Allocation** → Plan distribution of vaccines to underserved areas.
- **Policy Support** → Data-driven recommendations for booster doses and new vaccine rollouts.

---

##  Project Structure
```
Vaccination-Project/
│
├── scripts/ # Python scripts for cleaning and loading data
│ ├── data_cleaning.py
│ └── load_to_mysql.py
│
├── cleaned_data/ # Output datasets after cleaning
│ ├── coverage_cleaned.csv
│ ├── incidence_cleaned.csv
│ └── ...
│
├── sql/ # SQL schema and queries
│ └── schema.sql
│
├── dashboard/ # Power BI dashboard
│ ├── Vaccination_Dashboard.pbix
│ └── Vaccination_Dashboard.pdf
│
├── report/ # Documentation
│ ├── Vaccination_Report.docx
│ └── Vaccination_Report.pdf
│
├── evidence/ # Proof screenshots (Python, SQL, Power BI)
│
└── README.md # Project documentation (this file)
```

---

##  How to Run
1. **Data Cleaning (Python)**  
   - Run `data_cleaning.py` → generates cleaned CSVs in `cleaned_data/`.

2. **Database Setup (MySQL)**  
   - Execute `schema.sql` in MySQL Workbench.  
   - Run `load_to_mysql.py` to insert cleaned data into `vaccination_db`.

3. **Visualization (Power BI)**  
   - Open `Vaccination_Dashboard.pbix`.  
   - Connect to MySQL database (`vaccination_db`).  
   - Explore dashboards with filters for Year, Region, and Antigen.

---
## google drive link 
- to access the project folder and understand better 
here's my drive link of the project folder :
https://drive.google.com/drive/folders/1a6i5_Dy8SbeR5hLjskcgTh-Duy5KI9Wg?usp=sharing

##  Sample Insights
- Regions with **low vaccination coverage** often show **higher incidence rates**, e.g., measles in parts of Africa.  
- **Vaccine introduction** generally leads to significant **declines in disease cases** within 2–4 years.  
- Coverage for **BCG** is almost universal, but **Hepatitis B** shows major disparities between regions.  
- High **target population vs. doses gap** highlights under-resourced areas needing urgent attention.

---

##  Deliverables
-  Python scripts for data cleaning & database loading.  
-  SQL schema for structured storage.  
-  Power BI dashboard (`.pbix` + PDF export).  
-  Documentation (Word + PDF).  
-  Evidence screenshots.  

---

##  Author
**SATHWIK SURINENI**


**Sathwik-Surineni(GITHUB PROFILE)**


---

⭐ If you found this project useful, don’t forget to **star the repo**!


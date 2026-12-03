
# 🚗 Germany Automotive Market Analytics

### Used Vehicle Market Analysis | Germany | 2011–2021

## 📌 Project Overview

This project analyses the German used-car market using data engineering, data cleaning, SQL analytics, and interactive visualisation.

The objective is to transform raw automotive data into a structured dataset, identify market trends, and build an interactive dashboard to explore vehicle listings, prices, manufacturers, fuel types, mileage, and transmission types.

## 🎯 Project Objectives

- Import and process raw automotive market data.
- Clean and transform vehicle records using Python and Snowpark.
- Store raw and cleaned datasets in Snowflake.
- Perform analytical queries using SQL.
- Identify trends in vehicle prices, manufacturers, fuel types, and mileage.
- Develop an interactive dashboard using Streamlit.

## 📊 Dataset Overview

| Metric | Value |
|---|---:|
| Market | Germany |
| Period | 2011–2021 |
| Raw records | 46,405 |
| Cleaned records | 44,265 |

The dataset includes vehicle information such as:
- Manufacturer and model
- Fuel type
- Transmission
- Mileage
- Price
- Manufacturing year
- Horsepower

  
## Data Source

**Dataset:** Germany Cars Dataset

**Creator:** Ander (Kaggle)

**Source:** Kaggle – Germany Cars Dataset

**Dataset URL:** https://www.kaggle.com/datasets/ander289386/cars-germany

**Original data source:** AutoScout24

The dataset contains information about new and used cars listed in the German automotive market. It includes vehicle attributes such as manufacturer, model, mileage, fuel type, transmission, price, horsepower and year.

The dataset was downloaded from Kaggle in CSV format and uploaded into Snowflake for structured ingestion, cleaning and analysis.

**Data processing:**
- Raw records loaded into `RAW_CARS`: 46,405
- Processed records stored in `CLEANED_CARS`: 44,265


## ⚙️ Project Workflow

1. **Data Ingestion:** Load raw automotive data into Snowflake.
2. **Data Cleaning:** Use Python and Snowpark to process and clean the dataset.
3. **Data Storage:** Store raw and cleaned records in Snowflake tables.
4. **SQL Analysis:** Perform queries to identify automotive market trends.
5. **Dashboard Development:** Build an interactive Streamlit dashboard connected to Snowflake.

## 🗄️ Snowflake Database Structure

Database: `AUTOMOTIVE_DB`

Schema: `CAR_ANALYTICS`

Tables:
- `RAW_CARS` – Original imported vehicle records.
- `CLEANED_CARS` – Processed vehicle records.

## 📈 SQL Analysis

The project includes analysis of:

- Vehicle listings by manufacturer.
- Average, minimum, and maximum vehicle prices.
- Manual versus automatic transmission distribution.
- Fuel type distribution and percentages.
- Vehicle listings by manufacturing year.
- Mileage categories and average prices.
- Price categories and vehicle distribution.

## 📊 Interactive Dashboard

The Streamlit dashboard provides an overview of the German used-car market.

### Dashboard Features

- Total vehicle listings.
- Average vehicle price.
- Average mileage.
- Average horsepower.
- Manufacturer analysis.
- Price distribution.
- Interactive manufacturer filters.
- Fuel type filters.
- Transmission filters.
- Vehicle data explorer.

## 🛠️ Technologies Used

- Python
- SQL
- Snowflake
- Snowpark
- Streamlit
- Pandas
- Jupyter Notebook
- GitHub

## 📁 Repository Structure

```text
germany-automotive-market-analytic/
│
├── AUTOMOTIVE_ANALYSIS.sql
├── AUTOMOTIVE_DATA_CLEANING.ipynb
├── streamlit_app.py
└── README.md
```
## Project Screenshots

The screenshots folder contains the ZIP archive with screenshots of the completed Snowflake Streamlit dashboard.

These screenshots demonstrate:
- Dashboard overview and key performance indicators
- Manufacturer analysis
- Fuel type and transmission analysis
- Vehicle price distribution

## Project Workflow

1. Downloaded the German used-car dataset from Kaggle.
2. Loaded the raw dataset into Snowflake.
3. Cleaned and processed the data using Snowpark Python.
4. Stored the cleaned data in the CLEANED_CARS table.
5. Performed analytical queries using SQL.
6. Explored the cleaned dataset using a Snowflake notebook.
7. Developed an interactive dashboard using Streamlit in Snowflake.


## 💡 Key Learning Outcomes

- Working with large datasets.
- Data cleaning and transformation.
- SQL-based analytical reporting.
- Snowflake database management.
- Python and Snowpark integration.
- Interactive dashboard development.
- End-to-end data analytics workflow.

## 👨‍💻 Author

**Jeswin Mathew Jerin**

Master's Student in Business Analytics & Data Science

GitHub: https://github.com/jeswinjerin14

---

*An end-to-end automotive market analytics project using Snowflake, Python, SQL, and Streamlit.*

# Global Weather Analytics — ETL Pipeline with Snowflake

An end-to-end ETL pipeline that extracts global weather data from Snowflake Marketplace, transforms it using Python, loads it into Snowflake via internal staging, and visualizes it through an interactive Streamlit dashboard.

## Architecture
Snowflake Marketplace → Python (Extract) → Pandas (Transform) → Snowflake Internal Stage → COPY INTO → Streamlit Dashboard

## Features
- Extracts weather metrics and station data from Snowflake Marketplace (90,000+ stations)
- Transforms data: pivots variables into columns, joins datasets, handles nulls
- Loads 40,000+ records using Snowflake internal stages and COPY INTO for efficient bulk loading
- Fully automated pipeline with logging and error handling
- Interactive Streamlit dashboard with country filters, temperature trend charts, and geographic visualization

## Tech Stack
Python, Snowflake, Pandas, Streamlit, Plotly

## Project Structure


weather-etl-snowflake-pipeline/
├── extract.py          # Extracts data from Snowflake Marketplace
├── transform.py        # Transforms and cleans the data
├── load.py              # Loads data into Snowflake via stage + COPY INTO
├── etl_pipeline.py     # Orchestrates the full ETL pipeline with logging
├── app.py                # Streamlit dashboard
├── requirements.txt
└── .env.example


## How to Run
1. Clone this repo
2. Install dependencies: `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and add your Snowflake credentials
4. Run the pipeline: `python etl_pipeline.py`
5. Launch dashboard: `streamlit run app.py`



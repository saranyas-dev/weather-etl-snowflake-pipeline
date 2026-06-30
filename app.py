import streamlit as st
import pandas as pd
import snowflake.connector
from dotenv import load_dotenv
import os
import plotly.express as px

load_dotenv()

st.set_page_config(page_title="Global Weather Analytics", layout="wide")

def get_connection():
    return snowflake.connector.connect(
        user=os.getenv("SF_USER"),
        password=os.getenv("SF_PASSWORD"),
        account=os.getenv("SF_ACCOUNT"),
        warehouse=os.getenv("SF_WAREHOUSE"),
        database="WEATHER_ANALYTICS",
        schema="PROCESSED"
    )

@st.cache_data(ttl=600)
def load_data():
    conn = get_connection()
    query = "SELECT * FROM WEATHER_SUMMARY"
    cursor = conn.cursor()
    cursor.execute(query)
    df = cursor.fetch_pandas_all()
    conn.close()
    return df

st.title("🌍 Global Weather Analytics Dashboard")
st.markdown("ETL Pipeline: Snowflake Marketplace → Python → Snowflake → Streamlit")

df = load_data()

# Sidebar filters
st.sidebar.header("Filters")
countries = sorted(df["COUNTRY"].dropna().unique())
selected_country = st.sidebar.selectbox("Select Country", ["All"] + list(countries))

if selected_country != "All":
    filtered_df = df[df["COUNTRY"] == selected_country]
else:
    filtered_df = df

# Key Metrics
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Stations", filtered_df["STATION_ID"].nunique())
col2.metric("Avg Max Temp (°C)", round(filtered_df["MAX_TEMPERATURE"].mean(), 1))
col3.metric("Avg Min Temp (°C)", round(filtered_df["MIN_TEMPERATURE"].mean(), 1))
col4.metric("Total Records", len(filtered_df))

st.divider()

# Chart 1: Temperature trend over time
st.subheader("Temperature Trend Over Time")
temp_trend = filtered_df.groupby("RECORD_DATE")[["MAX_TEMPERATURE", "MIN_TEMPERATURE"]].mean().reset_index()
fig1 = px.line(temp_trend, x="RECORD_DATE", y=["MAX_TEMPERATURE", "MIN_TEMPERATURE"], 
               labels={"value": "Temperature (°C)", "RECORD_DATE": "Date"})
st.plotly_chart(fig1, use_container_width=True)

# Chart 2: Top countries by station count
st.subheader("Top 10 Countries by Weather Station Count")
country_counts = df.groupby("COUNTRY")["STATION_ID"].nunique().sort_values(ascending=False).head(10).reset_index()
fig2 = px.bar(country_counts, x="COUNTRY", y="STATION_ID", labels={"STATION_ID": "Number of Stations"})
st.plotly_chart(fig2, use_container_width=True)

# Chart 3: Map of stations
st.subheader("Weather Station Locations")
map_df = filtered_df[["LATITUDE", "LONGITUDE", "STATION_NAME"]].dropna().drop_duplicates()
st.map(map_df.rename(columns={"LATITUDE": "lat", "LONGITUDE": "lon"}))

# Raw data table
with st.expander("View Raw Data"):
    st.dataframe(filtered_df.head(100))
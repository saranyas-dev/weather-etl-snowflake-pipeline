import snowflake.connector
import pandas as pd
from dotenv import load_dotenv
import os

load_dotenv()

def get_connection():
    conn = snowflake.connector.connect(
        user=os.getenv("SF_USER"),
        password=os.getenv("SF_PASSWORD"),
        account=os.getenv("SF_ACCOUNT"),
        warehouse=os.getenv("SF_WAREHOUSE"),
        database="SNOWFLAKE_PUBLIC_DATA_FREE",
        schema="PUBLIC_DATA_FREE"
    )
    return conn

def extract_weather_data():
    conn = get_connection()
    query = """
        SELECT 
            NOAA_WEATHER_STATION_ID,
            VARIABLE,
            DATE,
            VALUE
        FROM NOAA_WEATHER_METRICS_TIMESERIES_PIT
        WHERE DATE >= '2023-01-01'
        AND VARIABLE IN ('maximum_temperature', 'minimum_temperature', 'precipitation', 'snowfall')
        LIMIT 50000
    """
    cursor = conn.cursor()
    cursor.execute(query)
    df = cursor.fetch_pandas_all()
    conn.close()
    return df

def extract_station_data():
    conn = get_connection()
    query = """
        SELECT 
            NOAA_WEATHER_STATION_ID,
            NOAA_WEATHER_STATION_NAME,
            COUNTRY_NAME,
            STATE_NAME,
            LATITUDE,
            LONGITUDE,
            ELEVATION
        FROM NOAA_WEATHER_STATION_INDEX
    """
    cursor = conn.cursor()
    cursor.execute(query)
    df = cursor.fetch_pandas_all()
    conn.close()
    return df

if __name__ == "__main__":
    print("Extracting weather metrics data...")
    weather_df = extract_weather_data()
    print(f"Weather records extracted: {len(weather_df)}")
    print(weather_df.head())

    print("\nExtracting station data...")
    station_df = extract_station_data()
    print(f"Station records extracted: {len(station_df)}")
    print(station_df.head())
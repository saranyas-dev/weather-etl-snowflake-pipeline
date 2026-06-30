import pandas as pd
from extract import extract_weather_data, extract_station_data

def transform_data():
    print("Extracting raw data...")
    weather_df = extract_weather_data()
    station_df = extract_station_data()

    print("Pivoting weather variables into columns...")
    # Pivot so each variable becomes its own column
    weather_pivot = weather_df.pivot_table(
        index=["NOAA_WEATHER_STATION_ID", "DATE"],
        columns="VARIABLE",
        values="VALUE",
        aggfunc="first"
    ).reset_index()

    # Rename columns for clarity
    weather_pivot.columns.name = None
    weather_pivot = weather_pivot.rename(columns={
        "maximum_temperature": "MAX_TEMPERATURE",
        "minimum_temperature": "MIN_TEMPERATURE",
        "precipitation": "PRECIPITATION",
        "snowfall": "SNOWFALL"
    })

    print("Joining with station data...")
    merged_df = pd.merge(
        weather_pivot,
        station_df,
        on="NOAA_WEATHER_STATION_ID",
        how="inner"
    )

    print("Cleaning data...")
    # Drop rows where station name is missing
    merged_df = merged_df.dropna(subset=["NOAA_WEATHER_STATION_NAME"])
    
    # Fill missing weather values with 0 (or you can choose NaN handling differently)
    for col in ["MAX_TEMPERATURE", "MIN_TEMPERATURE", "PRECIPITATION", "SNOWFALL"]:
        if col not in merged_df.columns:
            merged_df[col] = None

    # Rename columns to match our Snowflake target table
    final_df = merged_df.rename(columns={
        "NOAA_WEATHER_STATION_ID": "STATION_ID",
        "NOAA_WEATHER_STATION_NAME": "STATION_NAME",
        "COUNTRY_NAME": "COUNTRY",
        "STATE_NAME": "STATE",
        "DATE": "RECORD_DATE"
    })

    # Select only the columns we need (matching our Snowflake table)
    final_df = final_df[[
        "STATION_ID", "STATION_NAME", "COUNTRY", "STATE",
        "LATITUDE", "LONGITUDE", "ELEVATION", "RECORD_DATE",
        "MAX_TEMPERATURE", "MIN_TEMPERATURE", "PRECIPITATION", "SNOWFALL"
    ]]

    print(f"Final transformed records: {len(final_df)}")
    return final_df

if __name__ == "__main__":
    df = transform_data()
    print(df.head(10))
    print("\nColumn info:")
    print(df.info())
    
    # Save to CSV for inspection
    df.to_csv("transformed_weather_data.csv", index=False)
    print("\nSaved to transformed_weather_data.csv")
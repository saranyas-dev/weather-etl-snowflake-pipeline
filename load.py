import snowflake.connector
from dotenv import load_dotenv
import os
import pandas as pd

load_dotenv()

def get_target_connection():
    conn = snowflake.connector.connect(
        user=os.getenv("SF_USER"),
        password=os.getenv("SF_PASSWORD"),
        account=os.getenv("SF_ACCOUNT"),
        warehouse=os.getenv("SF_WAREHOUSE"),
        database="WEATHER_ANALYTICS",
        schema="PROCESSED"
    )
    return conn

def load_data_to_snowflake(csv_file="transformed_weather_data.csv"):
    conn = get_target_connection()
    cursor = conn.cursor()

    print("Creating internal stage...")
    cursor.execute("CREATE STAGE IF NOT EXISTS weather_stage")

    print("Uploading CSV to stage...")
    # PUT command uploads local file to Snowflake stage
    put_command = f"PUT file://{os.path.abspath(csv_file)} @weather_stage OVERWRITE = TRUE"
    cursor.execute(put_command)
    print("File uploaded to stage successfully.")

    print("Loading data from stage into table using COPY INTO...")
    copy_command = """
        COPY INTO WEATHER_SUMMARY (
            STATION_ID, STATION_NAME, COUNTRY, STATE,
            LATITUDE, LONGITUDE, ELEVATION, RECORD_DATE,
            MAX_TEMPERATURE, MIN_TEMPERATURE, PRECIPITATION, SNOWFALL
        )
        FROM @weather_stage/transformed_weather_data.csv
        FILE_FORMAT = (TYPE = CSV FIELD_OPTIONALLY_ENCLOSED_BY='"' SKIP_HEADER=1)
        ON_ERROR = 'CONTINUE'
    """
    cursor.execute(copy_command)
    result = cursor.fetchall()
    print("Load result:", result)

    cursor.close()
    conn.close()
    print("\nData loaded successfully into WEATHER_ANALYTICS.PROCESSED.WEATHER_SUMMARY")

if __name__ == "__main__":
    load_data_to_snowflake()
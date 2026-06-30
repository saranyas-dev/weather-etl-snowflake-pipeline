import logging
from datetime import datetime
from extract import extract_weather_data, extract_station_data
from transform import transform_data
from load import load_data_to_snowflake

# Setup logging
logging.basicConfig(
    filename='etl_pipeline.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def run_etl_pipeline():
    start_time = datetime.now()
    logging.info("ETL Pipeline started.")
    print(f"ETL Pipeline started at {start_time}")

    try:
        # Step 1: Transform (which internally extracts)
        print("\n[1/2] Extracting and transforming data...")
        logging.info("Starting extraction and transformation.")
        df = transform_data()
        df.to_csv("transformed_weather_data.csv", index=False)
        logging.info(f"Transformation complete. {len(df)} records processed.")
        print(f"Transformed {len(df)} records.")

        # Step 2: Load
        print("\n[2/2] Loading data into Snowflake...")
        logging.info("Starting load to Snowflake.")
        load_data_to_snowflake("transformed_weather_data.csv")
        logging.info("Load completed successfully.")

        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()
        logging.info(f"ETL Pipeline completed successfully in {duration} seconds.")
        print(f"\n✅ ETL Pipeline completed successfully in {duration:.2f} seconds.")

    except Exception as e:
        logging.error(f"ETL Pipeline failed: {str(e)}")
        print(f"\n❌ ETL Pipeline failed: {str(e)}")
        raise

if __name__ == "__main__":
    run_etl_pipeline()
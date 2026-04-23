import logging
from pathlib import Path
import os
from bronze.pincode_csv_data_extract import extract_data, extract_lat_long
from silver.weather_api_util import weather_api_call
from bronze.api_data_load import save_raw_weather
from tqdm import tqdm


ROOT_DIR = Path(__file__).resolve().parent.parent
LOG_DIR = ROOT_DIR.joinpath("logs")

LOG_DIR.mkdir(parents=True, exist_ok=True)
log_file = LOG_DIR.joinpath("weather_pipeline.log")

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    filename=log_file,
    filemode="a"
)
logger = logging.getLogger(__name__)

def run_pipeline(district_name: str = "bengaluru urban"):
    try:
        
        logger.info(f"Pipeline started for {district_name.title()}") # Title converts the Strings first letter to Capital Letter

        df = extract_data()

        cleaned_df = extract_lat_long(df)

        weather_data = weather_api_call(cleaned_df)

        save_raw_weather(weather_data)

        logger.info("Pipeline completed successfully")
    
    except Exception as e:
        logger.critical(f"Pipeline failed abruptly: {e}", exc_info=True)


if __name__ == "__main__":
    run_pipeline(district_name="bengaluru urban")
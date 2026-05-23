from src.utils.logger import setup_logging
from src.extract import fetch_data
from src.transform import transform_data_breweries
from src.load import load_to_db , get_engine
import logging

setup_logging()
logger = logging.getLogger(__name__)


def main():
    try:
        db_engine = get_engine()

        raw_data = fetch_data()
        
        for page_number, current_page in enumerate(raw_data, start=1):
            

            df = transform_data_breweries(current_page)
            if not df.empty:
                load_to_db(df,db_engine)
                logging.info("Done! Check your DB and Log files.")
            else:
                logging.warning("Transform stage resulted in an empty DataFrame.")
        else:
            logging.warning("No data fetched from the source (Raw data is empty).")
    except Exception as e:
        logging.error(f"ETL Pipeline failed during execution: {e}")
    

if __name__ == "__main__":
    main()

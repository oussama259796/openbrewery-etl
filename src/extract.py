import logging
import requests
import json

logger = logging.getLogger(__name__)

API_URL= "https://api.openbrewerydb.org/v1/breweries"

def fetch_data(per_page=50):
    all_breweries= []
    page=1
    try:
        logger.info("Starting breweries data extraction")

        while True:
            params = {
                "page":page,
                "per_page":per_page
            }
            response= requests.get(API_URL, params=params, timeout=10)
            response.raise_for_status()
            page_data=response.json()

            if not page_data:
                logger.info(f"No more data found. Stopping at page {page}")
                break
            all_breweries.extend(page_data)
            logger.info(f"Fetched page {page} with {len(page_data)} records")

            page+=1

        with open("breweries.json", "w", encoding="utf-8")as f:
            json.dump(all_breweries,
                      f,
                      indent=4,
                      ensure_ascii=False)
        logger.info(f"Extraction completed successfully: {len(all_breweries)} total records")
        return all_breweries
    except Exception as e:
        logger.exception(f"Error during extraction: {e}")
        raise    

if __name__ == "__main__":
    fetch_data()
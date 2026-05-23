import logging
import requests
import time
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from datetime import datetime, timezone


logger = logging.getLogger(__name__)

MAX_TIMEOUT_RETRIES = 3

def fetch_data(per_page=100, max_pages=None):

    API_URL= "https://api.openbrewerydb.org/v1/breweries"

    retry_strategy = Retry(
        total=5,
        backoff_factor=1,
        status_forcelist=[500, 502, 503, 504],
        allowed_methods=["GET"],
        respect_retry_after_header=True
    )
    adapter= HTTPAdapter(max_retries=retry_strategy)

    with requests.Session()as session:
        session.mount("https://", adapter)
        session.mount("http://", adapter)

        page=1
        timeout_retries = 0

        logger.info("Starting breweries data extraction")
        
        while True:
            if isinstance(max_pages, int)and page > max_pages:
                logger.info(f"No more data found. Stopping at page {page}")
                return
            
            params = {
                "page":page,
                "per_page":per_page
            }

            try:
                
                start_time = time.time()

                response= session.get(API_URL, params=params, timeout=(3, 10))
                duration = round(time.time() - start_time, 2)

                if response.status_code == 429:
                    wait = int(response.headers.get("Retry-After", 20))
                    logger.warning(f"Limit exceeded (429). Wait {wait} seconds")
                    time.sleep(wait)
                    continue

                response.raise_for_status()
                page_data=response.json()

                if not page_data:
                    logger.info(f"No more data found. Stopping at page {page}")
                    return
                
                timeout_retries = 0
                logger.info(f"Fetched page {page} with {len(page_data)} records | time: {duration}s")

                yield{
                    "page": page,
                    "fetched": datetime.now(timezone.utc).isoformat(),
                    "raw_count": len(page_data),
                    "data":page_data
                }

                page += 1
                time.sleep(1)

            except requests.Timeout as e:
                timeout_retries += 1
                if timeout_retries >= MAX_TIMEOUT_RETRIES:
                    logger.error(f"Timeout exceeded the maximum number of attempts on page {page}. Extraction stopped.")
                    return
                logger.warning(f"Timeout on page {page}. Attempt {timeout_retries}/{MAX_TIMEOUT_RETRIES}...")
                time.sleep(3)

            except requests.HTTPError as e:
                logger.error(f"HTTP categorical error on page {page}: {e}")
                raise

            except requests.RequestException as e:
                logger.error((f"Request error on page {page}: {e}"))
                raise

            except Exception as e:
                logger.error(f"Error during extraction: {e}")
                raise    

if __name__ == "__main__":
    fetch_data()
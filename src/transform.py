import pandas as pd
import logging
import json

logger = logging.getLogger(__name__)

def transform_data_breweries(page_data):
    all_data_breweries=[]
    try:
        if isinstance(page_data, str):
            data_json=json.loads(page_data)
        else:
            data_json = page_data
        
        if isinstance(data_json, list):
            breweries = data_json

        elif isinstance(data_json, dict):
            breweries = data_json.get("data", [])
        else:
            logger.error("Unsupported data type, unable to process")
            return pd.DataFrame()
        
        for brewery in breweries:
            if not isinstance(brewery, dict):
                continue
            list_address=[]
            for i in range(1,4):
                address=brewery.get(f"address_{i}")
                if address and address.strip():
                    list_address.append(address.strip()) 

            data_info = {
                "id":brewery.get('id'),
                "name": brewery.get("name"),
                "address":", ".join(list_address),
                "brewery_type": brewery.get("brewery_type"),
                "city": brewery.get("city"),
                "state_province": brewery.get("state_province"),
                "country": brewery.get("country")
            }
            all_data_breweries.append(data_info)
        logger.info(f"Transformed {len(all_data_breweries)} breweries successfully")
        df = pd.DataFrame(all_data_breweries)
        return df    
                
    except Exception as e:
        logger.exception(f"Processing failed : {e}")
        return pd.DataFrame()
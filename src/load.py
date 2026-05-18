import logging
from dotenv import load_dotenv
import os 
from sqlalchemy import create_engine, text
from io import StringIO
load_dotenv()

logger = logging.getLogger(__name__)

engine = create_engine(os.getenv("DATABASE_URL"))

def get_engine():
    try:
        with engine.connect():
            logger.info("تم الاتصال بـ PostgreSQL بنجاح")
        return engine
    except Exception as e:
        logger.error(f"فشل الاتصال: {e}")
        raise


def load_to_db(df, db_engine):
    try:
        with db_engine.connect()as coon:
            coon.execute(text("""
                CREATE TABLE IF NOT EXISTS breweries(
                        id VARCHAR (100) PRIMARY KEY,
                        name VARCHAR (100),
                        address VARCHAR(250),
                        brewery_type VARCHAR (100),
                        city VARCHAR(100),
                        state_province VARCHAR(100),
                        country VARCHAR(100)      
                    )
            """))
            coon.commit()
        logger.info("Table created successfully")

        buffer = StringIO()
        df.to_csv(buffer, index=False, header=False)

        buffer.seek(0)

        with db_engine.raw_connection()as coon:
            cur = coon.cursor()
            cur.copy_expert("COPY breweries FROM STDIN WITH CSV",buffer)
            coon.commit()
        logger.info(f"Data loading successful")
    except Exception as e:
        logger.exception(f"Download failed : {e}")
        raise
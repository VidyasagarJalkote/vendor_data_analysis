import pandas as pd
import os
from sqlalchemy import create_engine
import logging
import time

# Make sure logs folder exists
os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename='logs/ingestion_db.log',
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filemode="a"
)

engine = create_engine("sqlite:///inventory.db")

def ingest_db(df, table_name, engine):
    """This function will ingest the dataframe into database table"""
    conn = engine.raw_connection()
    try:
        df.to_sql(table_name, con=conn, if_exists='replace', index=False)
        conn.commit()
        logging.info(f"Successfully ingested {table_name}")
    except Exception as e:
        logging.error(f"Error ingesting {table_name}: {str(e)}")
        raise
    finally:
        conn.close()

def load_raw_data():
    """This function will load the CSVs as dataframe and ingest into db"""
    start = time.time()
    for file in os.listdir('data'):
        if file.endswith('.csv'):
            df = pd.read_csv('data/' + file)
            logging.info(f"Ingesting {file} into db...")
            ingest_db(df, file[:-4], engine)
    
    end = time.time()
    total_time = (end - start) / 60

    logging.info('-----------------Ingestion Complete--------------')
    logging.info(f'Total Time Taken: {total_time:.2f} minutes')

if __name__ == '__main__':
    load_raw_data()

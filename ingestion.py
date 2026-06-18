import pandas as pd
import os
from sqlalchemy import create_engine
import logging
import time

logging.basicConfig(
    filename="logs/ingestion_db.log",
    level=logging.DEBUG,
    format="%(asctime)s- %(levelname)s - %(message)s",
    filemode="a"
)
engine=create_engine('sqlite:///inventory.db')
def ingest_db(df,tab_name,engine):
    df.to_sql(tab_name,con=engine, if_exists='replace',index=False)

def load_raw_data():
 '''This function will load the csvs as data frame and ongest into db'''
 start=time.time()
 for file in os.listdir('data'):
    if '.csv' in file:
        df=pd.read_csv('data/'+file)
        logging.info(f'Ingesting {file} in db')
        ingest_db(df,file[:-4],engine)
 end=time.time()
 total=(end-start)/60  
      
 logging.info('Ingestion completed')
 logging.info('Total time taken: {total} minutes')    

if __name__=='__main__':
   load_raw_data()    
        
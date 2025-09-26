#Imports
from snowflake.sqlalchemy import URL
from sqlalchemy import create_engine, text
import pymysql
import pandas as pd
from datetime import date
from .getEnvironment import getMysqlEnv, getPostgresEnv

#Watermark/control table will be needed
def getPostgresqlWatermark():
    #Get environment variables
    P_DB_USER, P_DB_PASSWORD, P_DB_HOST, P_DB_PORT, P_DB_DATABASE, P_DB_SCHEMA, P_DB_TABLE, P_DB_VIEW = getPostgresEnv()
    #Get max date and calculate dates for next batch
    engine_postgresql = create_engine(f"postgresql+psycopg2://{P_DB_USER}:{P_DB_PASSWORD}@{P_DB_HOST }:{P_DB_PORT}/{P_DB_DATABASE}")

    with engine_postgresql.connect() as connection:
        #Get max date of data loaded so far - query max_date view
        query = text(f'select * from {P_DB_SCHEMA}.{P_DB_VIEW}')
        result = connection.execute(query)
        for row in result:
            max_date = row[0]
        if max_date is None:
            start_date = date(1995, 12, 1) #From dataset - month before minimum date to allow condition date > in sql query
        else:
            start_date = max_date

        stop_date = (start_date + pd.DateOffset(months=2)).date()  
        print(f'Period: {start_date} --> {stop_date}') 

    return (start_date, stop_date)

def extract_batch():
    start_date, stop_date = getPostgresqlWatermark()
    #Get environment variables
    M_DB_USER, M_DB_PASSWORD, M_DB_HOST, M_DB_PORT, M_DB_DATABASE, M_DB_TABLE = getMysqlEnv()
    #Query next batch from mysql using start and stop dates from watermark function
    engine_mysql = create_engine(f"mysql+pymysql://{M_DB_USER}:{M_DB_PASSWORD}@{M_DB_HOST}:{M_DB_PORT}/{M_DB_DATABASE}")

    query = f"select * from {M_DB_TABLE} where date > '{start_date}' and date <= '{stop_date}' order by date asc"

    with engine_mysql.connect() as connection:
        raw_data_2mon = pd.read_sql(sql=query, con=connection)
        print(f'Rows read: {raw_data_2mon.shape[0]}')
    
    return raw_data_2mon
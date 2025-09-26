#Imports
from snowflake.sqlalchemy import URL
from sqlalchemy import create_engine, text
import psycopg2
import pandas as pd
from datetime import date
from .getEnvironment import getMysqlEnv, getPostgresEnv

def load_to_postgresql(data: pd.DataFrame):
    #Get environment variables
    P_DB_USER, P_DB_PASSWORD, P_DB_HOST, P_DB_PORT, P_DB_DATABASE, P_DB_SCHEMA, P_DB_TABLE, P_DB_VIEW = getPostgresEnv()
    engine_postgresql = create_engine(f"postgresql+psycopg2://{P_DB_USER}:{P_DB_PASSWORD}@{P_DB_HOST }:{P_DB_PORT}/{P_DB_DATABASE}")

    #Load into PostgreSQL
    with engine_postgresql.connect() as connection:
        #Load data
        data.to_sql(name=P_DB_TABLE, con = connection, if_exists='append', index=False, schema=P_DB_SCHEMA)

    return print(f'Records loaded: {data.shape[0]}')
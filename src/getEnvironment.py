import os
from dotenv import load_dotenv

# Only for local development
load_dotenv()

def getPostgresEnv():
    #Get environment variables
    P_DB_USER = os.getenv("POSTGRESQL_DB_USER")
    P_DB_PASSWORD = os.getenv("POSTGRESQL_DB_PASSWORD")
    P_DB_HOST = os.getenv("POSTGRESQL_DB_HOST")
    P_DB_PORT = os.getenv("POSTGRESQL_DB_PORT")
    P_DB_DATABASE = os.getenv("POSTGRESQL_DB_DATABASE")
    P_DB_SCHEMA = os.getenv("POSTGRESQL_DB_SCHEMA")
    P_DB_TABLE = os.getenv("POSTGRESQL_DB_TABLE")
    P_DB_VIEW = os.getenv("POSTGRESQL_DB_MAX_DATE_VIEW")

    return (P_DB_USER, P_DB_PASSWORD, P_DB_HOST, P_DB_PORT, P_DB_DATABASE, P_DB_SCHEMA, P_DB_TABLE, P_DB_VIEW)

def getMysqlEnv():
    M_DB_USER = os.getenv("MYSQL_DB_USER")
    M_DB_PASSWORD = os.getenv("MYSQL_DB_PASSWORD")
    M_DB_HOST = os.getenv("MYSQL_DB_HOST")
    M_DB_PORT = os.getenv("MYSQL_DB_PORT")
    M_DB_DATABASE = os.getenv("MYSQL_DB_DATABASE")
    M_DB_TABLE = os.getenv("MYSQL_DB_TABLE")

    return (M_DB_USER, M_DB_PASSWORD, M_DB_HOST, M_DB_PORT, M_DB_DATABASE, M_DB_TABLE)
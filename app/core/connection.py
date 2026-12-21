import psycopg 
from app.core import config

def get_connection():
    connection = psycopg.connect(
        host=config.DB_HOST,
        port=config.DB_PORT,
        dbname=config.DB_NAME,
        user=config.DB__USER,
        password=config.DB_PASSWORD
    )

    return connection



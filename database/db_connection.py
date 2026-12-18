import pymysql
from config.config import DB_HOST, DB_PORT, DB_USER, DB_PASSWORD, DB_NAME
from utils.logger import logging

def get_connection():
    """
    Create and return a new MySQL connection.
    """
    try:
        connection = pymysql.connect(
            host=DB_HOST,
            port=DB_PORT,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME,
            cursorclass=pymysql.cursors.Cursor,
            autocommit=True
        )
        return connection

    except Exception as e:
        logging.error(f"Database connection failed: {str(e)}")
        raise

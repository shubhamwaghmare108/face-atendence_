import pymysql
from queue import Queue
from config.config import DB_CONFIG

POOL_SIZE = 5

class MySQLPool:

    def __init__(self):
        self.pool = Queue(maxsize=POOL_SIZE)
        for _ in range(POOL_SIZE):
            self.pool.put(self.create_connection())

    def create_connection(self):
        return pymysql.connect(
            host=DB_CONFIG["host"],
            user=DB_CONFIG["user"],
            password=DB_CONFIG["password"],
            database=DB_CONFIG["database"],
            port=DB_CONFIG["port"],
            autocommit=True
        )

    def get_connection(self):
        return self.pool.get()

    def return_connection(self, conn):
        self.pool.put(conn)

mysql_pool = MySQLPool()
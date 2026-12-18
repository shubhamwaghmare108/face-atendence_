import numpy as np
from db.connection import mysql_pool
from db.connection import mysql_pool


def create_employee(name, department):
    conn = mysql_pool.get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "INSERT INTO employees (name, department) VALUES (%s, %s)",
                (name, department)
            )
            employee_id = cursor.lastrowid
        return employee_id
    finally:
        mysql_pool.return_connection(conn)


def get_all_employees():
    conn = mysql_pool.get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT employee_id, name, department FROM employees")
            return cursor.fetchall()
    finally:
        mysql_pool.return_connection(conn)
def save_employee(name, department, embedding):
    conn = mysql_pool.get_connection()
    try:
        with conn.cursor() as cursor:
            blob = embedding.astype(np.float32).tobytes()
            cursor.execute(
                "INSERT INTO employees (name, department, embedding) VALUES (%s,%s,%s)",
                (name, department, blob)
            )
    finally:
        mysql_pool.return_connection(conn)


def load_embeddings():
    conn = mysql_pool.get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT employee_id, embedding FROM employees")
            rows = cursor.fetchall()

            data = []
            for emp_id, blob in rows:
                emb = np.frombuffer(blob, dtype=np.float32)
                data.append((emp_id, emb))
            return data
    finally:
        mysql_pool.return_connection(conn)
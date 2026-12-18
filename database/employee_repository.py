import numpy as np
from database.db_connection import get_connection
from utils.logger import logging

def get_all_employees():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT employee_id, name, embedding FROM employees")
    rows = cursor.fetchall()
    print(rows)
    employee_data = []
    embeddings = []

    for row in rows:
        print("Raw length:", len(row[2]))
        print("Raw preview:", row[2][:50])
        embedding = np.frombuffer(row[2], dtype=np.float32)

        employee_data.append({
        "employee_id": row[0],
        "name": row[1],
        "embedding": embedding
    })

        embeddings.append(embedding)

    cursor.close()
    conn.close()

    # Stack into matrix
    embeddings_matrix = np.vstack(embeddings) if embeddings else np.array([])

    return employee_data, embeddings_matrix

def add_employee(name, department, join_date,embedding):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO employees (name, department,join_date, embedding)
    VALUES (%s, %s, %s,%s)
    """

    cursor.execute(query, (name, department, join_date,embedding))

    cursor.close()
    conn.close()



def get_employee_by_id(employee_id):
    conn = get_connection()
    cursor = conn.cursor()

    query = "SELECT * FROM employees WHERE employee_id = %s"
    cursor.execute(query, (employee_id,))
    employee = cursor.fetchone()

    cursor.close()
    conn.close()

    return employee


from database.db_connection import get_connection
from datetime import datetime
from utils.logger import logging
from config.config import ATTENDANCE_COOLDOWN

def get_today_record(employee_id):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    SELECT id, check_in, check_out
    FROM attendance
    WHERE employee_id=%s AND DATE(check_in)=CURDATE()
    """

    cursor.execute(query, (employee_id,))
    result = cursor.fetchone()

    cursor.close()
    conn.close()

    return result


def insert_checkin(employee_id):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO attendance 
    (employee_id, attendance_date, check_in)
    VALUES (%s, CURDATE(), NOW())
    """

    cursor.execute(query, (employee_id,))

    cursor.close()
    conn.close()


def update_checkout(record_id):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    UPDATE attendance
    SET check_out = NOW()
    WHERE id = %s
    """

    cursor.execute(query, (record_id,))

    cursor.close()
    conn.close()

from db.connection import mysql_pool

def check_in(employee_id):
    conn = mysql_pool.get_connection()

    try:
        with conn.cursor() as cursor:

            # 1️⃣ Check today's record
            cursor.execute("""
                SELECT employee_id, check_in, check_out
                FROM attendance
                WHERE employee_id = %s
                AND attendance_date = CURDATE()
            """, (employee_id,))

            record = cursor.fetchone()

            if record is None:
                # 2️⃣ First scan → check_in
                cursor.execute("""
                    INSERT INTO attendance (employee_id, attendance_date, check_in)
                    VALUES (%s, CURDATE(), NOW())
                """, (employee_id,))
                message = "Check-in marked"
            else:
                message = "Already checked in today"

        conn.commit()

        return message

    finally:
        mysql_pool.return_connection(conn)

def check_out(employee_id):
    conn = mysql_pool.get_connection()

    try:
        with conn.cursor() as cursor:

            # 1️⃣ Check today's record
            cursor.execute("""
                SELECT employee_id, check_in, check_out
                FROM attendance
                WHERE employee_id = %s
                AND attendance_date = CURDATE()
            """, (employee_id,))

            record = cursor.fetchone()

            if record and record[1] and not record[2]:
                # 2️⃣ Check-out only if check-in exists and check-out is empty
                cursor.execute("""
                    UPDATE attendance
                    SET check_out = NOW()
                    WHERE employee_id = %s
                """, (record[0],))
                message = "Check-out marked"
            else:
                message = "Cannot check out without checking in first"

        conn.commit()

        return message

    finally:
        mysql_pool.return_connection(conn)
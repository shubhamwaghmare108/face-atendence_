from datetime import datetime
from database.attendance_repository import (
    get_today_record,
    insert_checkin,
    update_checkout
)
from database.employee_repository import get_employee_by_id
from services.email_service import send_attendance_email
from utils.logger import logging


# RAM cooldown tracker (optional for camera loop)
last_seen = {}
FRAME_COOLDOWN = 10  # seconds


def handle_attendance(employee_id, mode):
    """
    Handles Check-In and Check-Out logic.
    Sends email notification only when action is successful.
    """

    record = get_today_record(employee_id)

    # Get employee name for email
    employee = get_employee_by_id(employee_id)
    employee_name = employee[1] if employee else "Unknown"

    # ---------------- CHECK-IN ----------------
    if mode == "CHECKIN":
        if not record:
            insert_checkin(employee_id)
            
            # Send Email
            send_attendance_email(employee_name, "Check-In")
            logging.info(f"Email Send to Hr.")
            logging.info(f"{employee_name} checked in.")
            return "Check-In"

        return "Already Checked-In"

    # ---------------- CHECK-OUT ----------------
    if mode == "CHECKOUT":
        if record and record[2] is None:
            update_checkout(record[0])
            
            # Send Email
            send_attendance_email(employee_name, "Check-Out")
            logging.info(f"Email Send to Hr.")
            logging.info(f"{employee_name} checked out.")
            return "Check-Out"

        return "Already Checked-Out"

    return "Invalid Mode"

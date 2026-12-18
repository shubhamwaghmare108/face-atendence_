
from db.attendence_repository import mark_attendance

def process_attendance(employee_id):
    mark_attendance(employee_id)
from services.enroll_service import enroll_employee

if __name__ == "__main__":
    name = input("Enter Employee Name: ")
    department = input("Enter Department: ")
    join_date = input("Enter Joinning Date: ")

    enroll_employee(name, department,join_date)

from services.enroll_service import EnrollService

if __name__ == "__main__":
    name = input("Enter Name: ")
    dept = input("Enter Department: ")

    service = EnrollService()
    service.enroll(name, dept)
# services/enroll_service.py

import cv2
from core.detector import FaceDetector
from core.recognizer import Recognizer
from db.employee_repository import create_employee




class EnrollService:

    def __init__(self):
        self.detector = FaceDetector()
        self.recognizer = Recognizer()

    def enroll(self, name, department):

        # Step 1: Save employee and get name
        employee_id = create_employee(name, department)

        cap = cv2.VideoCapture(0)

        faces_data = []
        labels = []

        count = 0

        while count < 20:
            ret, frame = cap.read()
            if not ret:
                break

            faces, gray = self.detector.detect(frame)

            for (x, y, w, h) in faces:
                face = gray[y:y+h, x:x+w]
                face = cv2.resize(face, (200, 200))

                faces_data.append(face)
                labels.append(employee_id)
                count += 1

                cv2.rectangle(frame, (x,y),(x+w,y+h),(0,255,0),2)

            cv2.imshow("Enroll", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

        cap.release()
        cv2.destroyAllWindows()

        self.recognizer.train(faces_data, labels)

        print("Enrollment Completed Successfully")
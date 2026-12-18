import logging

import cv2
from config.config import *
from core.detector import FaceDetector
from core.recognizer import Recognizer
from db.attendence_repository import check_in, check_out


def main():
    option = input("Enter 1 to Mark Checkin or 2 to Mark Checkout: ")

    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)

    detector = FaceDetector()
    recognizer = Recognizer()

    frame_count = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame_count += 1
        if frame_count % FRAME_SKIP != 0:
            continue

        faces, gray = detector.detect(frame)

        if len(faces) == 0:
            cv2.imshow("Attendance System", frame)
            continue

        x, y, w, h = faces[0]  # Process only first face

        face = gray[y:y+h, x:x+w]
        face = cv2.resize(face, (200, 200))

        label, confidence = recognizer.predict(face)

        if confidence < 80:  # Confidence threshold

            name = recognizer.get_name(label)

            if option == "1":
                message = check_in(label)
            elif option == "2":
                message = check_out(label)
            else:
                logging.error("Invalid option selected")
                return

            logging.info(f"{message} for employee name: {name}")

            cv2.putText(frame, f"name: {name}",
                        (x, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.8, (0, 255, 0), 2)

            cv2.imshow("Attendance System", frame)
            cv2.waitKey(2000)  # Show result for 2 seconds

            cap.release()
            cv2.destroyAllWindows()
            return

        else:
            logging.warning("Face detected but not recognized")

        cv2.rectangle(frame, (x, y),
                      (x+w, y+h),
                      (0, 255, 0), 2)

        cv2.imshow("Attendance System", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()

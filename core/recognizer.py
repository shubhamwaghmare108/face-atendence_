# core/recognizer.py

import cv2
import os
import numpy as np
from db.connection import mysql_pool
MODEL_PATH = "models/lbph_model.xml"


class Recognizer:

    def __init__(self):
        self.model = cv2.face.LBPHFaceRecognizer_create()

        if os.path.exists(MODEL_PATH):
            self.model.read(MODEL_PATH)

    def train(self, faces, labels):
        self.model.train(faces, np.array(labels))
        os.makedirs("models", exist_ok=True)
        self.model.save(MODEL_PATH)

    def predict(self, face):
        label, confidence = self.model.predict(face)
        print(label,confidence)
        return label, confidence
    def get_name(self, label):
        conn = mysql_pool.get_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute("SELECT name FROM employees WHERE employee_id = %s", (label,))
                result = cursor.fetchone()
                return result[0] if result else "Unknown"
        finally:
            mysql_pool.return_connection(conn)
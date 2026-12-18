import cv2
from config import FRAME_WIDTH, FRAME_HEIGHT
from utils.logger import get_logger

logger = get_logger("CAMERA")


class Camera:

    def __init__(self, device_index=0):
        self.device_index = device_index
        self.cap = None
        self.frame_count = 0

    def start(self):
        logger.info("Starting camera...")
        self.cap = cv2.VideoCapture(self.device_index)

        if not self.cap.isOpened():
            logger.error("Camera failed to open.")
            raise RuntimeError("Unable to access camera.")

        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)

        logger.info("Camera started successfully.")

    def read(self):
        if self.cap is None:
            raise RuntimeError("Camera not initialized. Call start().")

        ret, frame = self.cap.read()
        if not ret:
            logger.warning("Failed to read frame from camera.")
            return None

        self.frame_count += 1
        return frame

    def release(self):
        if self.cap:
            self.cap.release()
            logger.info("Camera released.")

        cv2.destroyAllWindows()
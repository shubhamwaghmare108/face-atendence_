import cv2
from mtcnn import MTCNN
from utils.logger import logging
detector = MTCNN()

def detect_faces(frame, confidence_threshold=0.90):
    """
    Detect faces and return bounding boxes (x, y, w, h)
    """
    logging.info('Intered into detect_faces function.')
    
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    logging.info('frame converted to rbg.')

    results = detector.detect_faces(rgb_frame)
    logging.info('face detected.')

    faces = []
    height, width, _ = frame.shape

    for result in results:
        confidence = result['confidence']

        # Filter weak detections
        if confidence < confidence_threshold:
            continue

        x, y, w, h = result['box']

        # Fix negative values
        x = max(0, x)
        y = max(0, y)

        # Prevent overflow outside image
        w = min(w, width - x)
        h = min(h, height - y)

        faces.append((x, y, w, h))

    return faces

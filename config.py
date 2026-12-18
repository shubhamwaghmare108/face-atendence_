import os
from dotenv import load_dotenv

load_dotenv()

FRAME_WIDTH = 640
FRAME_HEIGHT = 480
FRAME_SKIP = 3
SIMILARITY_THRESHOLD = 0.65

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "user": os.getenv("DB_USER", "root"),
    "password": os.getenv("DB_PASSWORD", "password"),
    "database": os.getenv("DB_NAME", "attendance_db"),
    "port": int(os.getenv("DB_PORT", 3306))
}
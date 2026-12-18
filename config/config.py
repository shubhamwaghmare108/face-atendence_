import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# ==============================
# DATABASE CONFIGURATION
# ==============================
# os.getenv('variable_name','Default_value')
DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "user": os.getenv("DB_USER", "root"),
    "password": os.getenv("DB_PASSWORD", "password"),
    "database": os.getenv("DB_NAME", "attendance_db"),
    "port": int(os.getenv("DB_PORT", 3306))
}


# ==============================
# FACE RECOGNITION SETTINGS
# ==============================

# Cosine similarity threshold
SIMILARITY_THRESHOLD = float(os.getenv("SIMILARITY_THRESHOLD", 0.80))

# Cooldown time (seconds) to prevent repeated marking
ATTENDANCE_COOLDOWN = int(os.getenv("ATTENDANCE_COOLDOWN", 30))


# ==============================
# CAMERA SETTINGS
# ==============================

CAMERA_INDEX = int(os.getenv("CAMERA_INDEX", 1))
FRAME_WIDTH = int(os.getenv("FRAME_WIDTH", 640))
FRAME_HEIGHT = int(os.getenv("FRAME_HEIGHT", 480))
FRAME_SKIP = 10


# ==============================
# LOGGING
# ==============================

LOG_FILE = os.getenv("LOG_FILE", "logs/system.log")
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

"""Central configuration module for Food Calorie Prediction & Diet Recommendation."""

import os
from pathlib import Path

# Base Paths
SRC_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SRC_DIR.parent

DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_PATH = DATA_DIR / "raw" / "nutrition.csv"
DATASET_DIR = DATA_DIR / "dataset"
SAMPLES_DIR = DATA_DIR / "samples"

MODELS_DIR = PROJECT_ROOT / "models"
SAVED_MODELS_DIR = MODELS_DIR / "saved_models"
MODEL_PATH = SAVED_MODELS_DIR / "food_cnn_model.h5"
LABEL_ENCODER_PATH = SAVED_MODELS_DIR / "label_encoder.pkl"
MODEL_METADATA_PATH = MODELS_DIR / "model_metadata.json"

WEB_DIR = PROJECT_ROOT / "web"
TEMPLATES_DIR = WEB_DIR / "templates"
STATIC_DIR = WEB_DIR / "static"
UPLOAD_DIR = STATIC_DIR / "uploads"

# Image processing configuration
IMAGE_TARGET_SIZE = (64, 64)
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp", "bmp"}
MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16 MB max upload size

# Portion calibration constants (OpenCV contour thresholding)
CONTOUR_THRESHOLD = 128
SMALL_PORTION_MAX_AREA = 100000
MEDIUM_PORTION_MAX_AREA = 300000
BASE_AREA_SCALE = 300000.0

# Supported Food Classes
FOOD_CLASSES = [
    "bread",
    "deserts",
    "drinks",
    "egg",
    "fastfoods",
    "meat",
    "rawfood",
    "rice",
    "soups"
]

# Web Server Settings
SERVER_HOST = os.getenv("HOST", "0.0.0.0")
SERVER_PORT = int(os.getenv("PORT", 5000))
DEBUG = os.getenv("FLASK_DEBUG", "True").lower() in ("true", "1", "t")
SECRET_KEY = os.getenv("SECRET_KEY", "food-calorie-ai-secret-key-2026")

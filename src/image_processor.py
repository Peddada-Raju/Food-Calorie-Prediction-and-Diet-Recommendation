"""Image processing, validation, normalization, and OpenCV contour-based portion estimation."""

import os
import logging
from typing import Tuple, Union
import cv2
import numpy as np
from PIL import Image

from src.config import (
    IMAGE_TARGET_SIZE,
    CONTOUR_THRESHOLD,
    SMALL_PORTION_MAX_AREA,
    MEDIUM_PORTION_MAX_AREA,
    ALLOWED_EXTENSIONS
)

logger = logging.getLogger(__name__)


class FoodImageProcessor:
    """Handles image validation, CNN preprocessing, and portion size estimation."""

    @staticmethod
    def is_allowed_file(filename: str) -> bool:
        """Check if filename has a permitted image extension."""
        return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

    @staticmethod
    def preprocess_for_prediction(image_path: str, target_size: Tuple[int, int] = IMAGE_TARGET_SIZE) -> np.ndarray:
        """Load, resize, normalize image to [0, 1] range, and expand batch dimension."""
        if not os.path.exists(image_path):
            raise FileNotFoundError(f"Image not found at path: {image_path}")

        image = Image.open(image_path).convert("RGB")
        image = image.resize(target_size)
        image_array = np.array(image, dtype=np.float32) / 255.0
        image_batch = np.expand_dims(image_array, axis=0)
        return image_batch

    @staticmethod
    def calculate_food_area_and_size(image_path: str) -> Tuple[float, str]:
        """Estimate the segmented food area using OpenCV contour analysis and assign portion tier."""
        if not os.path.exists(image_path):
            raise FileNotFoundError(f"Image not found at path: {image_path}")

        image = Image.open(image_path).convert("RGB")
        image_np = np.array(image)

        # Convert to Grayscale & Threshold
        gray = cv2.cvtColor(image_np, cv2.COLOR_RGB2GRAY)
        _, thresh = cv2.threshold(gray, CONTOUR_THRESHOLD, 255, cv2.THRESH_BINARY)

        # Find external contours
        contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        food_area = float(sum(cv2.contourArea(contour) for contour in contours))

        # Classify portion size based on contour area
        if food_area < SMALL_PORTION_MAX_AREA:
            size_label = "Small"
        elif food_area < MEDIUM_PORTION_MAX_AREA:
            size_label = "Medium"
        else:
            size_label = "Large"

        return food_area, size_label

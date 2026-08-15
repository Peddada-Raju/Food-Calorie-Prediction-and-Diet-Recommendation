"""Unit tests for image preprocessing and OpenCV portion calculation."""

import numpy as np
import pytest
from src.config import SAMPLES_DIR
from src.image_processor import FoodImageProcessor


def test_is_allowed_file():
    assert FoodImageProcessor.is_allowed_file("meal.jpg") is True
    assert FoodImageProcessor.is_allowed_file("salad.PNG") is True
    assert FoodImageProcessor.is_allowed_file("food.webp") is True
    assert FoodImageProcessor.is_allowed_file("script.py") is False
    assert FoodImageProcessor.is_allowed_file("virus.exe") is False


def test_preprocess_for_prediction():
    sample_images = list(SAMPLES_DIR.glob("*.jpg"))
    if not sample_images:
        pytest.skip("No sample images available for testing.")

    sample_path = str(sample_images[0])
    batch = FoodImageProcessor.preprocess_for_prediction(sample_path)

    assert batch.shape == (1, 64, 64, 3)
    assert batch.dtype == np.float32
    assert batch.min() >= 0.0
    assert batch.max() <= 1.0


def test_calculate_food_area_and_size():
    sample_images = list(SAMPLES_DIR.glob("*.jpg"))
    if not sample_images:
        pytest.skip("No sample images available for testing.")

    sample_path = str(sample_images[0])
    area, size_label = FoodImageProcessor.calculate_food_area_and_size(sample_path)

    assert isinstance(area, float)
    assert area >= 0.0
    assert size_label in ["Small", "Medium", "Large"]

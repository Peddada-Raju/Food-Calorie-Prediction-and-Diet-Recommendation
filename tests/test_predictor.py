"""Unit tests for CNN predictor and analysis pipeline."""

import pytest
from src.config import SAMPLES_DIR
from src.predictor import get_predictor


def test_predictor_initialization():
    predictor = get_predictor()
    assert predictor.model is not None
    assert predictor.label_encoder is not None


def test_predictor_analyze():
    sample_images = list(SAMPLES_DIR.glob("*.jpg"))
    if not sample_images:
        pytest.skip("No sample images found for predictor tests.")

    predictor = get_predictor()
    sample_path = str(sample_images[0])
    result = predictor.analyze(sample_path)

    assert "predicted_class" in result
    assert "confidence" in result
    assert "size" in result
    assert "food_area" in result
    assert "nutrition_info" in result
    assert "diet_recommendations" in result
    assert "all_predictions" in result
    assert len(result["all_predictions"]) == 9

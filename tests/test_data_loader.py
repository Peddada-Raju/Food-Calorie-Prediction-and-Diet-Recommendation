"""Unit tests for data loader and nutrition parsing."""

import math
import numpy as np
import pytest
from src.data_loader import convert_measurement, get_nutrition_loader


def test_convert_measurement():
    assert convert_measurement("10g") == 10.0
    assert convert_measurement("500mg") == 0.5
    assert convert_measurement("1000mcg") == 0.001
    assert math.isclose(convert_measurement("100IU"), 100 * 0.025 / 1_000_000, rel_tol=1e-5)
    assert convert_measurement("42") == 42.0
    assert np.isnan(convert_measurement("invalid_data"))


def test_nutrition_loader_initialization():
    loader = get_nutrition_loader()
    assert loader.data is not None
    assert not loader.data.empty
    assert "calories" in loader.data.columns
    assert "protein" in loader.data.columns
    assert "total_fat" in loader.data.columns


def test_find_closest_dish():
    loader = get_nutrition_loader()
    match = loader.find_closest_dish("bread")
    assert match is not None
    assert isinstance(match, str)


def test_get_nutrition_for_dish():
    loader = get_nutrition_loader()
    nutrition = loader.get_nutrition_for_dish("bread", food_area=300000)
    assert nutrition is not None
    assert "calories" in nutrition
    assert "protein" in nutrition
    assert "total_fat" in nutrition
    assert "calories_base" in nutrition
    assert nutrition["scale_ratio"] == 1.0

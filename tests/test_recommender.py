"""Unit tests for diet recommendation logic."""

from src.recommender import DietRecommender


def test_low_calorie_recommendations():
    nutrition = {
        "calories_base": 60.0,
        "protein_base": 2.0,
        "total_fat_base": 0.5
    }
    recs = DietRecommender.generate_recommendations(nutrition, "rawfood")
    assert any("Low-Calorie" in r for r in recs)
    assert any("Low Protein" in r for r in recs)
    assert any("Phytonutrient" in r for r in recs)


def test_high_protein_recommendations():
    nutrition = {
        "calories_base": 250.0,
        "protein_base": 28.0,
        "total_fat_base": 12.0
    }
    recs = DietRecommender.generate_recommendations(nutrition, "meat")
    assert any("High Protein" in r for r in recs)
    assert any("Essential Amino Acids" in r for r in recs)


def test_empty_nutrition():
    recs = DietRecommender.generate_recommendations(None, "unknown")
    assert len(recs) == 1
    assert "Unable to provide" in recs[0]

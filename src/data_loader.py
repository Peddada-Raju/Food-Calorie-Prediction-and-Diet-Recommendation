"""Nutrition data loader, cleaner, and fuzzy matching engine."""

import re
import difflib
import logging
from functools import lru_cache
from typing import Dict, Optional, Any
import numpy as np
import pandas as pd

from src.config import RAW_DATA_PATH, BASE_AREA_SCALE

logger = logging.getLogger(__name__)


def convert_measurement(value: Any) -> float:
    """Convert measurement units (mcg, mg, g, IU) into standardized grams or numeric values."""
    try:
        val_str = str(value).strip().replace(" ", "")
        if not val_str or val_str.lower() == "nan":
            return np.nan
        if "mcg" in val_str:
            return float(val_str.replace("mcg", "")) / 1_000_000
        elif "mg" in val_str:
            return float(val_str.replace("mg", "")) / 1_000
        elif "g" in val_str:
            return float(val_str.replace("g", ""))
        elif "iu" in val_str.lower():
            return float(re.sub(r"[^\d.]", "", val_str)) * 0.025 / 1_000_000
        else:
            return float(val_str)
    except (ValueError, TypeError):
        return np.nan


class NutritionDataLoader:
    """Loads, cleans, caches, and queries food nutrition datasets."""

    def __init__(self, data_path: Optional[str] = None):
        self.data_path = str(data_path or RAW_DATA_PATH)
        self.data: Optional[pd.DataFrame] = None
        self._load_and_clean_data()

    def _load_and_clean_data(self) -> None:
        """Load CSV data and standardize numeric measurement columns."""
        logger.info(f"Loading nutrition dataset from {self.data_path}")
        df = pd.read_csv(self.data_path)
        
        # Standardize nutrition columns (from column index 2 onwards)
        columns_to_convert = df.columns[2:]
        for col in columns_to_convert:
            df[col] = df[col].apply(convert_measurement)
            
        self.data = df.dropna(subset=["calories", "protein", "total_fat"]).copy()
        logger.info(f"Successfully loaded {len(self.data)} clean food nutrition entries.")

    @lru_cache(maxsize=1024)
    def find_closest_dish(self, query_name: str) -> Optional[str]:
        """Find the best matching dish name in the database using fuzzy sequence matching."""
        if self.data is None or self.data.empty or not query_name:
            return None

        query_lower = query_name.lower().strip()
        names = self.data["name"].values

        # Exact or substring match check first (fast path)
        for name in names:
            if query_lower == name.lower():
                return name
                
        # Sequence matcher for best fuzzy match
        best_name = None
        highest_ratio = 0.0
        for name in names:
            ratio = difflib.SequenceMatcher(None, query_lower, name.lower()).ratio()
            if ratio > highest_ratio:
                highest_ratio = ratio
                best_name = name
                
        return best_name

    def get_nutrition_for_dish(self, dish_name: str, food_area: float = BASE_AREA_SCALE) -> Optional[Dict[str, Any]]:
        """Retrieve both base (per 100g) and scaled portion nutrition for a given dish."""
        if self.data is None or not dish_name:
            return None

        closest_dish = self.find_closest_dish(dish_name)
        if not closest_dish:
            return None

        dish_row = self.data[self.data["name"] == closest_dish].iloc[0]

        # Base standardized values (per 100g)
        calories_base = float(dish_row.get("calories", 0))
        protein_base = float(dish_row.get("protein", 0))
        total_fat_base = float(dish_row.get("total_fat", 0))

        # Scale factor derived from segmented food area
        scale_ratio = max(0.2, min(3.0, food_area / BASE_AREA_SCALE))
        calories_scaled = round(calories_base * scale_ratio, 2)
        protein_scaled = round(protein_base * scale_ratio, 2)
        total_fat_scaled = round(total_fat_base * scale_ratio, 2)

        return {
            "name": closest_dish,
            "calories": calories_scaled,
            "protein": protein_scaled,
            "total_fat": total_fat_scaled,
            "calories_base": round(calories_base, 2),
            "protein_base": round(protein_base, 2),
            "total_fat_base": round(total_fat_base, 2),
            "scale_ratio": round(scale_ratio, 2)
        }


# Global singleton instance for efficient sharing across requests
_nutrition_loader_instance: Optional[NutritionDataLoader] = None


def get_nutrition_loader() -> NutritionDataLoader:
    """Retrieve or initialize the global NutritionDataLoader instance."""
    global _nutrition_loader_instance
    if _nutrition_loader_instance is None:
        _nutrition_loader_instance = NutritionDataLoader()
    return _nutrition_loader_instance

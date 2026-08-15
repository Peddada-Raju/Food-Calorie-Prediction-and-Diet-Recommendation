"""CNN model prediction and end-to-end food analysis pipeline."""

import logging
from typing import Dict, Any, Optional, List, Tuple
import joblib
import numpy as np
import tensorflow as tf

from src.config import MODEL_PATH, LABEL_ENCODER_PATH
from src.data_loader import get_nutrition_loader
from src.image_processor import FoodImageProcessor
from src.recommender import DietRecommender

logger = logging.getLogger(__name__)


class FoodCaloriePredictor:
    """Handles deep learning model inference and coordinates end-to-end analysis."""

    def __init__(self, model_path: Optional[str] = None, encoder_path: Optional[str] = None):
        self.model_path = str(model_path or MODEL_PATH)
        self.encoder_path = str(encoder_path or LABEL_ENCODER_PATH)
        self.model: Optional[tf.keras.Model] = None
        self.label_encoder = None
        self.nutrition_loader = get_nutrition_loader()
        self._load_artifacts()

    def _load_artifacts(self) -> None:
        """Load Keras CNN weights and Scikit-Learn LabelEncoder."""
        logger.info(f"Loading CNN model from {self.model_path}")
        self.model = tf.keras.models.load_model(self.model_path)
        logger.info(f"Loading LabelEncoder from {self.encoder_path}")
        self.label_encoder = joblib.load(self.encoder_path)

    def predict_class(self, image_path: str) -> Tuple[str, float, List[Dict[str, Any]]]:
        """Predict food class and return top prediction along with all class confidences."""
        if self.model is None or self.label_encoder is None:
            raise RuntimeError("Model artifacts have not been initialized.")

        image_batch = FoodImageProcessor.preprocess_for_prediction(image_path)
        raw_preds = self.model.predict(image_batch, verbose=0)[0]
        
        predicted_idx = int(np.argmax(raw_preds))
        predicted_class = str(self.label_encoder.inverse_transform([predicted_idx])[0])
        confidence = float(raw_preds[predicted_idx])

        # Top-k class confidences for detailed UI breakdown
        top_indices = np.argsort(raw_preds)[::-1]
        all_predictions = []
        for idx in top_indices:
            cls_name = str(self.label_encoder.inverse_transform([idx])[0])
            all_predictions.append({
                "class": cls_name,
                "confidence": round(float(raw_preds[idx]) * 100, 2)
            })

        return predicted_class, confidence, all_predictions

    def analyze(self, image_path: str) -> Dict[str, Any]:
        """Run complete analysis: CNN recognition, portion geometry estimation, nutrition lookup, and diet guidance."""
        predicted_class, confidence, all_preds = self.predict_class(image_path)
        food_area, size_label = FoodImageProcessor.calculate_food_area_and_size(image_path)
        
        nutrition_info = self.nutrition_loader.get_nutrition_for_dish(predicted_class, food_area)
        recommendations = DietRecommender.generate_recommendations(nutrition_info, predicted_class)

        return {
            "predicted_class": predicted_class,
            "confidence": round(confidence * 100, 2),
            "size": size_label,
            "food_area": round(food_area, 2),
            "nutrition_info": nutrition_info,
            "diet_recommendations": recommendations,
            "all_predictions": all_preds
        }


# Global singleton instance for efficient memory usage
_predictor_instance: Optional[FoodCaloriePredictor] = None


def get_predictor() -> FoodCaloriePredictor:
    """Retrieve or initialize the global FoodCaloriePredictor instance."""
    global _predictor_instance
    if _predictor_instance is None:
        _predictor_instance = FoodCaloriePredictor()
    return _predictor_instance

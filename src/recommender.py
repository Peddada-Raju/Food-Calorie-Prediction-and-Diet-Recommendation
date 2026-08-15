"""Dietary recommendation and nutrition advice generator."""

from typing import Dict, List, Any, Optional


class DietRecommender:
    """Generates personalized nutritional insights and dietary recommendations."""

    @staticmethod
    def generate_recommendations(nutrition_info: Optional[Dict[str, Any]], dish_category: str) -> List[str]:
        """Generate actionable dietary advice based on macronutrient profile and food category."""
        if not nutrition_info:
            return ["⚠️ Unable to provide specific dietary recommendations. Nutrition data is unavailable."]

        recommendations: List[str] = []

        # Standardized values per 100g
        calories = nutrition_info.get("calories_base", nutrition_info.get("calories", 0))
        protein = nutrition_info.get("protein_base", nutrition_info.get("protein", 0))
        total_fat = nutrition_info.get("total_fat_base", nutrition_info.get("total_fat", 0))

        # Caloric Density Analysis
        if calories < 100:
            recommendations.append("✅ Low-Calorie Food (< 100 kcal / 100g): Excellent for calorie deficit and weight management.")
            recommendations.append("💡 Feel free to enjoy generous portions or combine with a lean protein source.")
        elif calories > 400:
            recommendations.append("⚠️ High Caloric Density (> 400 kcal / 100g): High energy content per serving.")
            recommendations.append("💡 Practice portion control and balance with fiber-rich greens throughout the day.")
        else:
            recommendations.append("✅ Moderate Calorie Profile (100–400 kcal / 100g): Well-suited for a balanced daily meal plan.")

        # Protein Profile Analysis
        if protein < 5:
            recommendations.append("💪 Low Protein Content (< 5g / 100g): Consider pairing with tofu, eggs, lentils, or lean meats.")
        elif protein >= 15:
            recommendations.append("💪 High Protein Powerhouse (≥ 15g / 100g): Great for muscle recovery, satiety, and active lifestyles.")

        # Lipid Profile Analysis
        if total_fat > 20:
            recommendations.append("🥑 Higher Fat Content (> 20g / 100g): Monitor overall saturated fats; pair with fresh vegetables.")
        elif total_fat < 3:
            recommendations.append("🥑 Heart-Healthy Low-Fat Option (< 3g / 100g): Fits smoothly into cardio-focused diets.")

        # Food Category Specific Guidance
        cat_clean = dish_category.lower().strip()
        if any(cat in cat_clean for cat in ["bread", "rice", "fastfoods", "fastfood"]):
            recommendations.append("🌾 Carbohydrate Rich: Provides sustained glucose energy; ideal before endurance or physical workouts.")
        elif any(cat in cat_clean for cat in ["meat", "egg"]):
            recommendations.append("🥩 Essential Amino Acids: Rich in complete protein and bioavailable micronutrients like iron and B12.")
        elif "soup" in cat_clean:
            recommendations.append("🍲 Hydrating & Satiating: High water volume promotes fullness with moderate overall calories.")
        elif any(cat in cat_clean for cat in ["desert", "dessert"]):
            recommendations.append("🍰 Indulgence Food: Best enjoyed mindfully in moderation or saved for post-workout glycogen replenishment.")
        elif "rawfood" in cat_clean:
            recommendations.append("🥗 Phytonutrient & Fiber Rich: Supports healthy gut microbiome, digestion, and micronutrient absorption.")
        elif "drink" in cat_clean:
            recommendations.append("🥤 Hydration Check: Ensure sugar content is balanced; pure water remains the ideal base for daily hydration.")

        # General Wellness Habits
        recommendations.append("📊 Track consistent daily macronutrients for long-term health and wellness.")
        recommendations.append("🏃 Complement your nutrition with 30 minutes of daily physical exercise.")

        return recommendations

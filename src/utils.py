"""Utility helper functions for report generation, file sanitization, and formatting."""

import re
import os
from datetime import datetime
from typing import Dict, Any, List


def sanitize_filename(filename: str) -> str:
    """Sanitize filename to prevent directory traversal or invalid characters."""
    clean_name = os.path.basename(filename)
    clean_name = re.sub(r"[^\w\s.-]", "", clean_name).strip()
    return clean_name or "uploaded_food.jpg"


def generate_text_report(analysis_data: Dict[str, Any], filepath: str) -> str:
    """Generate a clean, structured text report of the food analysis."""
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    predicted_class = analysis_data.get("predicted_class", "N/A")
    confidence = float(analysis_data.get("confidence", 0.0))
    size = analysis_data.get("size", "N/A")
    nutrition = analysis_data.get("nutrition_info") or {}
    recommendations: List[str] = analysis_data.get("diet_recommendations") or []

    lines = [
        "=" * 60,
        "   FOOD CALORIE PREDICTION & DIET RECOMMENDATION REPORT",
        "=" * 60,
        f"Generated At      : {now_str}",
        f"Dish Category     : {predicted_class.capitalize()}",
        f"Model Confidence  : {confidence:.2f}%",
        f"Portion Estimate  : {size}",
        "-" * 60,
        "ESTIMATED NUTRITION BREAKDOWN (PORTION-ADJUSTED):",
        "-" * 60,
        f"• Matched Dish    : {nutrition.get('name', predicted_class)}",
        f"• Calories        : {nutrition.get('calories', 0)} kcal",
        f"• Protein         : {nutrition.get('protein', 0)} g",
        f"• Total Fat       : {nutrition.get('total_fat', 0)} g",
        f"• Reference Base  : {nutrition.get('calories_base', 0)} kcal / 100g",
        "-" * 60,
        "ACTIONABLE DIETARY RECOMMENDATIONS:",
        "-" * 60,
    ]

    if recommendations:
        for rec in recommendations:
            lines.append(f"  {rec}")
    else:
        lines.append("  No specific recommendations available.")

    lines.extend([
        "-" * 60,
        "Generated automatically by FoodAI Core Engine",
        "=" * 60,
        ""
    ])

    report_content = "\n".join(lines)
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(report_content)

    return filepath

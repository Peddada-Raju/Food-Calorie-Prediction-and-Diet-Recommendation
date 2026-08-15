"""Root execution script for Food Calorie Prediction and Diet Recommendation."""

import sys
from pathlib import Path

# Add project root to Python search path
PROJECT_ROOT = Path(__file__).resolve().parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.config import SERVER_HOST, SERVER_PORT, DEBUG
from web.app import app

if __name__ == "__main__":
    print("=" * 70)
    print(" 🍱 FOOD CALORIE PREDICTION & DIET RECOMMENDATION SYSTEM")
    print("=" * 70)
    print(f" * Server running on: http://{SERVER_HOST if SERVER_HOST != '0.0.0.0' else '127.0.0.1'}:{SERVER_PORT}")
    print(f" * Debug mode: {DEBUG}")
    print("=" * 70)
    app.run(host=SERVER_HOST, port=SERVER_PORT, debug=DEBUG)

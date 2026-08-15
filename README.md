<div align="center">

# 🍱 Food Calorie Prediction & Diet Recommendation

**An AI-driven computer vision and deep learning system that detects food dishes, estimates portion sizing through geometric contour analysis, calculates calibrated macronutrient breakdown, and provides actionable dietary guidance.**

[![Python](https://img.shields.io/badge/Python-3.10%20%7C%203.11-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-2.15+-FF6F00?logo=tensorflow&logoColor=white)](https://www.tensorflow.org/)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.8+-5C3EE8?logo=opencv&logoColor=white)](https://opencv.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0+-000000?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![Tests](https://img.shields.io/badge/Pytest-18%20Passed-10b981?logo=pytest&logoColor=white)](tests/)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?logo=docker&logoColor=white)](Dockerfile)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

[Key Features](#-key-features) •
[System Architecture](#-system-architecture) •
[Supported Classes](#-supported-food-categories) •
[Project Structure](#-project-structure) •
[Installation & Quickstart](#-quickstart-guide) •
[REST API](#-rest-api-documentation) •
[Automated Tests](#-running-tests)

</div>

---

## 🌟 Key Features

- 📸 **Visual Food Classification**: Identifies dishes into 9 core culinary categories using a 4-block Convolutional Neural Network (CNN).
- 📏 **Portion Sizing via OpenCV**: Analyzes external food contour surface geometry to categorize meal portion scale into **Small**, **Medium**, or **Large**.
- 🥗 **Dynamic Macronutrient Calibrations**: Combines model predictions with a verified 8,700+ item nutritional database to calculate adjusted **Calories (kcal)**, **Protein (g)**, and **Total Fat (g)**.
- 💡 **Personalized Diet Recommendations**: Generates contextual health tips based on caloric density, protein-to-fat balance, and food group classification.
- 💻 **Modern Responsive Web UI**: Drag-and-drop file upload, instant client-side preview, animated progress meters, and text report export.
- 🚀 **RESTful API & Docker Ready**: Includes `/predict_api` for headless automation, health check endpoints, and containerized Docker setup.

---

## 🏗 System Architecture

```mermaid
flowchart TD
    A[User Food Photo] --> B[Image Preprocessing & Validation]
    B --> C[Keras 4-Block CNN Classifier]
    B --> D[OpenCV Contour Segmentation]
    
    C -->|Predicted Class + Confidence| E[Core Analysis Engine]
    D -->|Segmented Food Area & Portion Tier| E
    
    F[(USDA Nutrition Database)] -->|Base 100g Macro Profile| E
    
    E --> G[Portion-Scaled Macro Calculations]
    E --> H[Rule-Based Diet Recommendation Engine]
    
    G --> I[Web UI Dashboard / REST API]
    H --> I
    I --> J[Downloadable Nutrition Report]
```

---

## 🍲 Supported Food Categories

| Category | Primary Macronutrient Focus | Description & Examples |
| :--- | :--- | :--- |
| **🍞 Bread** | Complex Carbohydrates | Bagels, rolls, sandwich breads, loaves |
| **🍚 Rice** | Fast Energy Carbohydrates | Steamed white rice, brown rice, fried rice, pilafs |
| **🥩 Meat** | High Protein & Iron | Chicken breast, steak, pork chops, seafood |
| **🥚 Egg** | Bioavailable Protein & Healthy Fats | Scrambled, boiled, poached, omelettes |
| **🍲 Soups** | Hydration & Low Calorie Density | Vegetable broths, chicken soups, lentil soups |
| **🍰 Deserts** | Sugar & Indulgence Energy | Cakes, pastries, tarts, ice cream |
| **🍔 Fast Foods** | High Caloric Density & Fats | Burgers, French fries, nuggets, pizzas |
| **🥗 Raw Food** | Dietary Fiber & Micronutrients | Fresh salad bowls, raw vegetables, fresh fruits |
| **🥤 Drinks** | Fluid Balance & Hydration | Fresh fruit juices, smoothies, shakes, teas |

---

## 📁 Project Structure

```
Food Calorie prediction and Diet recommendation/
├── .github/
│   └── workflows/
│       └── ci.yml                         # Automated CI pipeline (lint & pytest)
├── data/
│   ├── raw/
│   │   └── nutrition.csv                  # 8,700+ item nutritional dataset
│   ├── samples/                           # Sample test images for instant evaluation
│   └── dataset/                           # Full training image dataset (9 categories)
│       ├── bread/
│       ├── deserts/
│       ├── drinks/
│       ├── egg/
│       ├── fastfoods/
│       ├── meat/
│       ├── rawfood/
│       ├── rice/
│       └── soups/
├── models/
│   ├── saved_models/
│   │   ├── food_cnn_model.h5              # Trained Keras CNN weights
│   │   └── label_encoder.pkl              # 9-class LabelEncoder mapping
│   └── model_metadata.json                # Model specifications & hyperparameters
├── notebooks/
│   └── food_calorie_model_training.ipynb  # Documented Jupyter training notebook
├── src/                                   # Core application modular package
│   ├── __init__.py
│   ├── config.py                          # Paths, image dimensions, portion constants
│   ├── data_loader.py                     # Nutrition dataset loader & fuzzy search
│   ├── image_processor.py                 # OpenCV contour segmentation & portion sizing
│   ├── predictor.py                       # CNN inference & end-to-end analyzer
│   ├── recommender.py                     # Contextual dietary feedback engine
│   └── utils.py                           # Sanitization & text report generator
├── web/                                   # Flask Web Interface
│   ├── app.py                             # Flask application factory and routes
│   ├── templates/
│   │   ├── base.html                      # DRY Jinja2 base layout & navigation
│   │   ├── home.html                      # Landing page with feature showcase
│   │   ├── about.html                     # Model architecture & category gallery
│   │   └── predict.html                   # Food analyzer & nutrition cards
│   └── static/
│       ├── css/                           # Polished styling (main, home, about, predict)
│       ├── js/                            # Drag-and-drop & report export
│       ├── images/                        # UI assets & category thumbnails
│       └── uploads/                       # Runtime storage (.gitkeep)
├── tests/                                 # Automated Test Suite (18 tests)
│   ├── test_data_loader.py                # Nutrition data & unit conversion tests
│   ├── test_image_processor.py            # Contour calculation & validation tests
│   ├── test_predictor.py                  # Model inference tests
│   ├── test_recommender.py                # Dietary recommendation tests
│   └── test_web_routes.py                 # Flask web route & API integration tests
├── .env.example                           # Example environment variables
├── .gitignore                             # Python, Flask, ML, OS gitignore rules
├── .gitattributes                         # Normalized line endings
├── Dockerfile                             # Container build file
├── docker-compose.yml                     # Multi-container / compose runner
├── requirements.txt                       # Production Python dependencies
├── environment.yml                        # Conda environment recipe
├── run.py                                 # Root execution launcher
├── LICENSE                                # MIT License
└── CONTRIBUTING.md                        # Contribution guidelines
```

---

## ⚡ Quickstart Guide

### Option 1: Standard Python / Virtualenv

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Peddada-Raju/Food-Calorie-Prediction-and-Diet-Recommendation.git
   cd Food-Calorie-Prediction-and-Diet-Recommendation
   ```

2. **Create and activate a virtual environment:**
   ```bash
   # Windows
   python -m venv .venv
   .venv\Scripts\activate

   # Linux / macOS
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Launch the application:**
   ```bash
   python run.py
   ```
   Open your browser at `http://127.0.0.1:5000`.

---

### Option 2: Conda Environment

```bash
conda env create -f environment.yml
conda activate food-ai
python run.py
```

---

### Option 3: Docker & Docker Compose

```bash
# Build and run with Docker Compose
docker-compose up --build

# Or standard Docker
docker build -t food-calorie-ai .
docker run -p 5000:5000 food-calorie-ai
```

---

## 📡 REST API Documentation

### 1. Programmatic Food Prediction
- **Endpoint:** `POST /predict_api`
- **Content-Type:** `multipart/form-data`
- **Body:** `file` (Image file: JPG, PNG, WEBP)

**Sample Request (`curl`):**
```bash
curl -X POST http://127.0.0.1:5000/predict_api \
     -F "file=@data/samples/bread.jpg"
```

**Sample Response (`JSON`):**
```json
{
  "status": "success",
  "data": {
    "predicted_class": "bread",
    "confidence": 100.0,
    "size": "Large",
    "food_area": 804212.5,
    "nutrition_info": {
      "name": "Bread, rye",
      "calories": 693.78,
      "protein": 22.77,
      "total_fat": 8.84,
      "calories_base": 259.0,
      "protein_base": 8.5,
      "total_fat_base": 3.3,
      "scale_ratio": 2.68
    },
    "diet_recommendations": [
      "✅ Moderate Calorie Profile (100–400 kcal / 100g): Well-suited for a balanced daily meal plan.",
      "💪 Low Protein Content (< 5g / 100g): Consider pairing with tofu, eggs, lentils, or lean meats.",
      "🌾 Carbohydrate Rich: Provides sustained glucose energy; ideal before endurance or physical workouts."
    ]
  },
  "image_url": "http://127.0.0.1:5000/static/uploads/a1b2c3d4_bread.jpg"
}
```

### 2. Service Health Check
- **Endpoint:** `GET /health`
- **Response:** `{"status": "healthy", "service": "Food Calorie Prediction & Diet Recommendation", "version": "1.0.0"}`

---

## 🧪 Running Tests

Execute the automated pytest suite across all modular units and web routes:

```bash
pytest tests/ -v
```

Expected output:
```text
============================= test session starts =============================
tests/test_data_loader.py::test_convert_measurement PASSED               [  5%]
tests/test_data_loader.py::test_nutrition_loader_initialization PASSED   [ 11%]
tests/test_data_loader.py::test_find_closest_dish PASSED                 [ 16%]
tests/test_data_loader.py::test_get_nutrition_for_dish PASSED            [ 22%]
tests/test_image_processor.py::test_is_allowed_file PASSED               [ 27%]
tests/test_image_processor.py::test_preprocess_for_prediction PASSED     [ 33%]
tests/test_image_processor.py::test_calculate_food_area_and_size PASSED  [ 38%]
tests/test_predictor.py::test_predictor_initialization PASSED            [ 44%]
tests/test_predictor.py::test_predictor_analyze PASSED                   [ 50%]
tests/test_recommender.py::test_low_calorie_recommendations PASSED       [ 55%]
tests/test_recommender.py::test_high_protein_recommendations PASSED      [ 61%]
tests/test_recommender.py::test_empty_nutrition PASSED                   [ 66%]
tests/test_web_routes.py::test_home_page PASSED                          [ 72%]
tests/test_web_routes.py::test_about_page PASSED                         [ 77%]
tests/test_web_routes.py::test_predict_page_get PASSED                   [ 83%]
tests/test_web_routes.py::test_health_endpoint PASSED                    [ 88%]
tests/test_web_routes.py::test_download_results PASSED                   [ 94%]
tests/test_web_routes.py::test_predict_api PASSED                        [100%]
============================= 18 passed in 12.37s =============================
```

---

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

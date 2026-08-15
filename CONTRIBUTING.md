# Contributing Guidelines

Thank you for your interest in contributing to **Food Calorie Prediction and Diet Recommendation**!

## Development Workflow

1. **Fork & Clone**
   ```bash
   git clone https://github.com/Peddada-Raju/Food-Calorie-Prediction-and-Diet-Recommendation.git
   cd Food-Calorie-Prediction-and-Diet-Recommendation
   ```

2. **Set up Environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Create a Feature Branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

4. **Run Automated Tests**
   ```bash
   pytest tests/ -v
   ```

5. **Submit a Pull Request**
   - Ensure all 18+ automated tests pass.
   - Describe changes and relevant test results clearly in the PR description.

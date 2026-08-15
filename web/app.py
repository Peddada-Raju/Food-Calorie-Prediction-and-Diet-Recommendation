"""Flask Web Application for Food Calorie Prediction & Diet Recommendation."""

import os
import uuid
import logging
from flask import (
    Flask,
    render_template,
    request,
    jsonify,
    send_file,
    url_for,
    flash,
    redirect
)
from werkzeug.utils import secure_filename

from src.config import (
    TEMPLATES_DIR,
    STATIC_DIR,
    UPLOAD_DIR,
    MAX_CONTENT_LENGTH,
    SECRET_KEY,
    DEBUG,
    SERVER_HOST,
    SERVER_PORT
)
from src.predictor import get_predictor
from src.image_processor import FoodImageProcessor
from src.utils import generate_text_report, sanitize_filename

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)
logger = logging.getLogger(__name__)


def create_app() -> Flask:
    """Application factory for the Flask web application."""
    app = Flask(
        __name__,
        template_folder=str(TEMPLATES_DIR),
        static_folder=str(STATIC_DIR)
    )
    
    app.config["SECRET_KEY"] = SECRET_KEY
    app.config["MAX_CONTENT_LENGTH"] = MAX_CONTENT_LENGTH
    
    # Ensure runtime upload directory exists
    os.makedirs(UPLOAD_DIR, exist_ok=True)

    @app.route("/")
    def home():
        """Render the landing page."""
        return render_template("home.html")

    @app.route("/about")
    def about():
        """Render the About & Model architecture page."""
        return render_template("about.html")

    @app.route("/predict", methods=["GET", "POST"])
    def predict_page():
        """Render prediction interface on GET, or process uploaded food image on POST."""
        if request.method == "GET":
            return render_template("predict.html", result=None, img_filename=None)

        # Handle POST upload
        if "file" not in request.files:
            flash("No file part provided in request.", "error")
            return redirect(url_for("predict_page"))

        file = request.files["file"]
        if file.filename == "":
            flash("No image file selected.", "error")
            return redirect(url_for("predict_page"))

        if not FoodImageProcessor.is_allowed_file(file.filename):
            flash("Invalid file format. Please upload JPG, PNG, WEBP, or BMP images.", "error")
            return redirect(url_for("predict_page"))

        try:
            # Generate safe unique filename
            clean_name = sanitize_filename(file.filename)
            unique_name = f"{uuid.uuid4().hex[:10]}_{clean_name}"
            file_path = os.path.join(UPLOAD_DIR, unique_name)
            file.save(file_path)

            # Run end-to-end model analysis
            predictor = get_predictor()
            analysis_result = predictor.analyze(file_path)

            # Support direct API JSON requests
            if request.headers.get("Accept") == "application/json":
                return jsonify({
                    "status": "success",
                    "data": analysis_result,
                    "image_url": url_for("static", filename=f"uploads/{unique_name}")
                })

            return render_template(
                "predict.html",
                result=analysis_result,
                img_filename=unique_name
            )

        except Exception as e:
            logger.exception(f"Error during food prediction: {e}")
            flash(f"An error occurred while analyzing the image: {str(e)}", "error")
            return render_template("predict.html", result=None, img_filename=None), 500

    @app.route("/predict_api", methods=["POST"])
    def predict_api():
        """REST API endpoint for programmatic food analysis."""
        if "file" not in request.files:
            return jsonify({"error": "No file uploaded"}), 400

        file = request.files["file"]
        if file.filename == "" or not FoodImageProcessor.is_allowed_file(file.filename):
            return jsonify({"error": "Invalid or missing image file"}), 400

        try:
            unique_name = f"{uuid.uuid4().hex[:10]}_{sanitize_filename(file.filename)}"
            file_path = os.path.join(UPLOAD_DIR, unique_name)
            file.save(file_path)

            predictor = get_predictor()
            analysis_result = predictor.analyze(file_path)

            return jsonify({
                "status": "success",
                "data": analysis_result,
                "image_url": url_for("static", filename=f"uploads/{unique_name}", _external=True)
            })
        except Exception as e:
            logger.exception(f"API prediction error: {e}")
            return jsonify({"error": str(e)}), 500

    @app.route("/download_results", methods=["POST"])
    def download_results():
        """Generate and download text analysis report."""
        try:
            analysis_data = request.get_json(silent=True)
            if not analysis_data:
                return jsonify({"error": "No analysis data provided"}), 400

            report_filename = f"food_analysis_{uuid.uuid4().hex[:8]}.txt"
            report_path = os.path.join(UPLOAD_DIR, report_filename)
            generate_text_report(analysis_data, report_path)

            return send_file(
                report_path,
                as_attachment=True,
                download_name=report_filename,
                mimetype="text/plain"
            )
        except Exception as e:
            logger.exception(f"Report download error: {e}")
            return jsonify({"error": str(e)}), 500

    @app.route("/health")
    def health():
        """Health check probe."""
        return jsonify({
            "status": "healthy",
            "service": "Food Calorie Prediction & Diet Recommendation",
            "version": "1.0.0"
        })

    @app.errorhandler(413)
    def request_entity_too_large(e):
        flash("File is too large. Maximum file size allowed is 16MB.", "error")
        return redirect(url_for("predict_page"))

    @app.errorhandler(404)
    def page_not_found(e):
        return render_template("home.html"), 404

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host=SERVER_HOST, port=SERVER_PORT, debug=DEBUG)

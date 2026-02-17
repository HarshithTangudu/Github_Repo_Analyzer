from flask import Flask, jsonify
from config import Config
from routes.analyze_route import analyze_bp
import logging

app = Flask(__name__)
app.config.from_object(Config)

# Configure Logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Register Blueprints
app.register_blueprint(analyze_bp)

@app.route('/')
def home():
    """Render the frontend"""
    from flask import render_template
    return render_template('index.html')

@app.route('/health')
def health_check():
    return jsonify({"status": "healthy"}), 200

# Global Error Handlers
@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Resource not found"}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({"error": "Internal server error"}), 500

if __name__ == '__main__':
    logger.info("Starting GitHub Repository Analyzer...")
    app.run(debug=app.config['DEBUG'], host='0.0.0.0', port=5000)

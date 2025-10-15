from flask import Flask
from flask_cors import CORS
from routes.overlay_routes import overlay_bp

app = Flask(__name__)
CORS(app)
app.register_blueprint(overlay_bp, url_prefix="/api")

if __name__ == "__main__":
    app.run(debug=True)

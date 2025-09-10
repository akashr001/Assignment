from flask import Flask
from flask_cors import CORS
from models import db
from routes import task_bp

app = Flask(__name__)
app.config.from_object('config.Config')

# Enable CORS for frontend
CORS(app)

# Initialize DB
db.init_app(app)
app.register_blueprint(task_bp, url_prefix='/api')

with app.app_context():
    db.create_all()  # Create DB tables

if __name__ == "__main__":
    app.run(debug=True)

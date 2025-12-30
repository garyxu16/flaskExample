from flask import Flask
from database import db
from routes import main_bp
import os

def create_app():
    app = Flask(__name__)
    
    # Configuration
    # --- Configuration ---
    basedir = os.path.abspath(os.path.dirname(__file__))
    print(basedir)
    # Configure the SQLite database, relative to the app instance folder
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///" + os.path.join(basedir, 'instance2', 'project2.db')
    # app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///project.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False  # Optional, suppresses a warning

    # Initialize extensions
    db.init_app(app)

    # Register Blueprints
    app.register_blueprint(main_bp)

    # Create tables
    with app.app_context():
        db.create_all()

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)

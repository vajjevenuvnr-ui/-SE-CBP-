from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
import os

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    
    # Database configuration
    basedir = os.path.abspath(os.path.dirname(__file__))
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, '../smartsdlc.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Initialize extensions
    db.init_app(app)
    CORS(app)
    
    # Import models
    from app.models.project import Project
    from app.models.diagram import Diagram
    
    # Register blueprints
    from app.routes.advisor import advisor_bp
    from app.routes.diagram import diagram_bp
    
    app.register_blueprint(advisor_bp, url_prefix='/api/advisor')
    app.register_blueprint(diagram_bp, url_prefix='/api/diagram')
    
    # Create tables
    with app.app_context():
        db.create_all()
    
    return app

from app import db
from datetime import datetime

class Project(db.Model):
    __tablename__ = 'projects'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text)
    team_size = db.Column(db.Integer, nullable=False)
    risk_level = db.Column(db.String(20), nullable=False)  # Low, Medium, High
    project_type = db.Column(db.String(50), nullable=False)  # Web, Mobile, Desktop, R&D
    delivery_time = db.Column(db.String(20), nullable=False)  # Short, Medium, Long
    budget = db.Column(db.String(20))  # Low, Medium, High
    complexity = db.Column(db.String(20), nullable=False)  # Simple, Medium, Complex
    recommended_model = db.Column(db.String(50))
    recommendation_reason = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    diagrams = db.relationship('Diagram', backref='project', lazy=True, cascade='all, delete-orphan')
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'team_size': self.team_size,
            'risk_level': self.risk_level,
            'project_type': self.project_type,
            'delivery_time': self.delivery_time,
            'budget': self.budget,
            'complexity': self.complexity,
            'recommended_model': self.recommended_model,
            'recommendation_reason': self.recommendation_reason,
            'created_at': self.created_at,
            'updated_at': self.updated_at
        }

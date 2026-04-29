from app import db
from datetime import datetime

class Diagram(db.Model):
    __tablename__ = 'diagrams'
    
    id = db.Column(db.Integer, primary_key=True)
    project_id = db.Column(db.Integer, db.ForeignKey('projects.id'), nullable=False)
    diagram_type = db.Column(db.String(50), nullable=False)  # use_case, class, sequence, activity
    title = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text)
    mermaid_code = db.Column(db.Text, nullable=False)
    svg_output = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'project_id': self.project_id,
            'diagram_type': self.diagram_type,
            'title': self.title,
            'description': self.description,
            'mermaid_code': self.mermaid_code,
            'svg_output': self.svg_output,
            'created_at': self.created_at,
            'updated_at': self.updated_at
        }

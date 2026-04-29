from flask import Blueprint, request, jsonify
from app import db
from app.models.project import Project
from app.services.sdlc_advisor import SDLCAdvisor

advisor_bp = Blueprint('advisor', __name__)

@advisor_bp.route('/recommend', methods=['POST'])
def recommend_sdlc():
    """
    Recommend SDLC model based on project parameters
    """
    try:
        data = request.json
        
        # Validate required fields
        required_fields = ['title', 'team_size', 'risk_level', 'project_type', 
                          'delivery_time', 'complexity']
        
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        # Get recommendation
        recommendation = SDLCAdvisor.recommend_model(
            team_size=data['team_size'],
            risk_level=data['risk_level'],
            project_type=data['project_type'],
            delivery_time=data['delivery_time'],
            budget=data.get('budget', 'Medium'),
            complexity=data['complexity']
        )
        
        # Save project to database
        project = Project(
            title=data['title'],
            description=data.get('description', ''),
            team_size=data['team_size'],
            risk_level=data['risk_level'],
            project_type=data['project_type'],
            delivery_time=data['delivery_time'],
            budget=data.get('budget', 'Medium'),
            complexity=data['complexity'],
            recommended_model=recommendation['model'],
            recommendation_reason=recommendation['reason']
        )
        
        db.session.add(project)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'project_id': project.id,
            'recommendation': recommendation
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@advisor_bp.route('/projects', methods=['GET'])
def get_projects():
    """Get all projects"""
    try:
        projects = Project.query.all()
        return jsonify({
            'success': True,
            'projects': [p.to_dict() for p in projects]
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@advisor_bp.route('/projects/<int:project_id>', methods=['GET'])
def get_project(project_id):
    """Get specific project by ID"""
    try:
        project = Project.query.get(project_id)
        if not project:
            return jsonify({'error': 'Project not found'}), 404
        
        return jsonify({
            'success': True,
            'project': project.to_dict()
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@advisor_bp.route('/projects/<int:project_id>', methods=['PUT'])
def update_project(project_id):
    """Update project details"""
    try:
        project = Project.query.get(project_id)
        if not project:
            return jsonify({'error': 'Project not found'}), 404
        
        data = request.json
        
        # Update fields
        if 'title' in data:
            project.title = data['title']
        if 'description' in data:
            project.description = data['description']
        if 'team_size' in data:
            project.team_size = data['team_size']
        if 'risk_level' in data:
            project.risk_level = data['risk_level']
        if 'project_type' in data:
            project.project_type = data['project_type']
        if 'delivery_time' in data:
            project.delivery_time = data['delivery_time']
        if 'complexity' in data:
            project.complexity = data['complexity']
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'project': project.to_dict()
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@advisor_bp.route('/projects/<int:project_id>', methods=['DELETE'])
def delete_project(project_id):
    """Delete project"""
    try:
        project = Project.query.get(project_id)
        if not project:
            return jsonify({'error': 'Project not found'}), 404
        
        db.session.delete(project)
        db.session.commit()
        
        return jsonify({'success': True, 'message': 'Project deleted'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@advisor_bp.route('/models', methods=['GET'])
def get_models():
    """Get available SDLC models"""
    return jsonify({
        'success': True,
        'models': SDLCAdvisor.MODELS
    }), 200

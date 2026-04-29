from flask import Blueprint, request, jsonify
from app import db
from app.models.diagram import Diagram
from app.models.project import Project
from app.services.uml_generator import UMLGenerator

diagram_bp = Blueprint('diagram', __name__)

@diagram_bp.route('/generate', methods=['POST'])
def generate_diagram():
    """
    Generate UML diagram
    """
    try:
        data = request.json
        
        diagram_type = data.get('diagram_type')
        project_id = data.get('project_id')
        
        if not diagram_type:
            return jsonify({'error': 'Missing diagram_type'}), 400
        
        # Validate input
        is_valid, message = UMLGenerator.validate_diagram_input(diagram_type, data)
        if not is_valid:
            return jsonify({'error': message}), 400
        
        # Generate diagram
        if diagram_type == 'usecase':
            mermaid_code = UMLGenerator.generate_usecase_diagram(
                data['title'],
                data['actors'],
                data['use_cases']
            )
        elif diagram_type == 'class':
            mermaid_code = UMLGenerator.generate_class_diagram(
                data['title'],
                data['classes']
            )
        elif diagram_type == 'sequence':
            mermaid_code = UMLGenerator.generate_sequence_diagram(
                data['title'],
                data['actors'],
                data['messages']
            )
        elif diagram_type == 'activity':
            mermaid_code = UMLGenerator.generate_activity_diagram(
                data['title'],
                data['activities'],
                data['transitions']
            )
        else:
            return jsonify({'error': 'Invalid diagram type'}), 400
        
        # Save to database if project_id provided
        if project_id:
            project = Project.query.get(project_id)
            if not project:
                return jsonify({'error': 'Project not found'}), 404
            
            diagram = Diagram(
                project_id=project_id,
                diagram_type=diagram_type,
                title=data['title'],
                description=data.get('description', ''),
                mermaid_code=mermaid_code
            )
            
            db.session.add(diagram)
            db.session.commit()
        else:
            diagram = Diagram(
                diagram_type=diagram_type,
                title=data['title'],
                description=data.get('description', ''),
                mermaid_code=mermaid_code
            )
        
        return jsonify({
            'success': True,
            'diagram_id': diagram.id if project_id else None,
            'diagram_type': diagram_type,
            'mermaid_code': mermaid_code,
            'title': data['title']
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@diagram_bp.route('/diagrams/<int:diagram_id>', methods=['GET'])
def get_diagram(diagram_id):
    """Get specific diagram by ID"""
    try:
        diagram = Diagram.query.get(diagram_id)
        if not diagram:
            return jsonify({'error': 'Diagram not found'}), 404
        
        return jsonify({
            'success': True,
            'diagram': diagram.to_dict()
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@diagram_bp.route('/project/<int:project_id>/diagrams', methods=['GET'])
def get_project_diagrams(project_id):
    """Get all diagrams for a project"""
    try:
        project = Project.query.get(project_id)
        if not project:
            return jsonify({'error': 'Project not found'}), 404
        
        diagrams = Diagram.query.filter_by(project_id=project_id).all()
        
        return jsonify({
            'success': True,
            'diagrams': [d.to_dict() for d in diagrams]
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@diagram_bp.route('/diagrams/<int:diagram_id>', methods=['PUT'])
def update_diagram(diagram_id):
    """Update diagram details"""
    try:
        diagram = Diagram.query.get(diagram_id)
        if not diagram:
            return jsonify({'error': 'Diagram not found'}), 404
        
        data = request.json
        
        if 'title' in data:
            diagram.title = data['title']
        if 'description' in data:
            diagram.description = data['description']
        if 'mermaid_code' in data:
            diagram.mermaid_code = data['mermaid_code']
        if 'svg_output' in data:
            diagram.svg_output = data['svg_output']
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'diagram': diagram.to_dict()
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@diagram_bp.route('/diagrams/<int:diagram_id>', methods=['DELETE'])
def delete_diagram(diagram_id):
    """Delete diagram"""
    try:
        diagram = Diagram.query.get(diagram_id)
        if not diagram:
            return jsonify({'error': 'Diagram not found'}), 404
        
        db.session.delete(diagram)
        db.session.commit()
        
        return jsonify({'success': True, 'message': 'Diagram deleted'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

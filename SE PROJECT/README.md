# SmartSDLC - Intelligent SDLC Model Advisor & UML Generator

## Project Overview

SmartSDLC is a comprehensive full-stack web application that combines intelligent software development advisory with automated UML diagram generation. It helps developers, teams, and students select the most appropriate Software Development Life Cycle (SDLC) model and generate professional UML diagrams.

## Features

### 🎯 SDLC Model Advisor
- Intelligent recommendation engine based on project parameters
- Considers: team size, risk level, project type, delivery timeline, budget, and complexity
- Recommends: Agile, Waterfall, Spiral, or V-Model
- Provides detailed explanations for recommendations
- Saves projects to database for future reference

### 📐 UML Diagram Generator
- Automatic generation from structured input
- Supported diagram types:
  - **Use-Case Diagrams**: Define system functions and user interactions
  - **Class Diagrams**: Model system structure and relationships
  - **Sequence Diagrams**: Show interaction flow over time
  - **Activity Diagrams**: Represent business workflows
- Mermaid-based rendering for clean, professional diagrams
- Exportable as SVG/PNG

### 💾 Project Management
- Save and retrieve SDLC recommendations
- Store generated diagrams with projects
- Track project history and changes
- Database persistence

## Technology Stack

### Backend
- **Framework**: Flask (Python)
- **Database**: SQLite
- **ORM**: SQLAlchemy
- **APIs**: RESTful endpoints
- **CORS**: Flask-CORS for cross-origin requests

### Frontend
- **HTML5**: Modern semantic markup
- **CSS3**: Responsive design with gradients
- **JavaScript (Vanilla)**: No build required
- **Mermaid**: Diagram rendering

### Database Schema
- **Projects Table**: Stores SDLC recommendations
- **Diagrams Table**: Stores generated UML diagrams

## Project Structure

```
SmartSDLC/
├── backend/
│   ├── app/
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   ├── project.py       # Project model
│   │   │   └── diagram.py       # Diagram model
│   │   ├── routes/
│   │   │   ├── __init__.py
│   │   │   ├── advisor.py       # SDLC advisor endpoints
│   │   │   └── diagram.py       # Diagram generation endpoints
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── sdlc_advisor.py  # Advisor logic
│   │   │   └── uml_generator.py # UML generation logic
│   │   └── __init__.py          # Flask app initialization
│   ├── run.py                   # Application entry point
│   └── requirements.txt         # Python dependencies
│
├── frontend/
│   ├── index.html               # Single-page application
│   └── package.json             # Frontend dependencies
│
└── README.md                    # This file
```

## Installation & Setup

### Prerequisites
- Python 3.11+
- Node.js (optional, for frontend development)
- pip (Python package manager)

### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
```

3. Activate virtual environment:
   - Windows:
   ```bash
   venv\Scripts\activate
   ```
   - Linux/Mac:
   ```bash
   source venv/bin/activate
   ```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Run the Flask server:
```bash
python run.py
```

The backend will start at `http://localhost:5000`

### Frontend Setup

1. Open `frontend/index.html` in your web browser
   - No build process required
   - Static HTML file with embedded JavaScript
   - Works with any HTTP server

Alternatively, serve with Python:
```bash
cd frontend
python -m http.server 8000
```

Then open `http://localhost:8000/index.html`

## API Endpoints

### SDLC Advisor

#### GET `/api/advisor/models`
Get all available SDLC models
- **Response**: List of SDLC models with descriptions

#### POST `/api/advisor/recommend`
Get SDLC model recommendation
- **Request Body**:
```json
{
  "title": "E-commerce Platform",
  "description": "Online shopping application",
  "team_size": 10,
  "risk_level": "Medium",
  "project_type": "Web",
  "delivery_time": "Medium",
  "budget": "High",
  "complexity": "Complex"
}
```
- **Response**: Recommended model with explanation and project ID

#### GET `/api/advisor/projects`
Get all saved projects

#### GET `/api/advisor/projects/<project_id>`
Get specific project details

#### PUT `/api/advisor/projects/<project_id>`
Update project details

#### DELETE `/api/advisor/projects/<project_id>`
Delete project

### UML Diagram Generator

#### POST `/api/diagram/generate`
Generate UML diagram
- **Request Body Examples**:

**Use-Case Diagram**:
```json
{
  "diagram_type": "usecase",
  "title": "Library Management System",
  "actors": ["Librarian", "Student"],
  "use_cases": [
    {"name": "Register Book", "actors": ["Librarian"]},
    {"name": "Borrow Book", "actors": ["Student"]}
  ],
  "project_id": 1
}
```

**Class Diagram**:
```json
{
  "diagram_type": "class",
  "title": "Student Management",
  "classes": [
    {
      "name": "Student",
      "attributes": [
        {"name": "id", "type": "int"},
        {"name": "name", "type": "String"}
      ],
      "methods": [
        {"name": "register", "parameters": [], "return_type": "void"}
      ]
    }
  ],
  "project_id": 1
}
```

#### GET `/api/diagram/project/<project_id>/diagrams`
Get all diagrams for a project

#### GET `/api/diagram/diagrams/<diagram_id>`
Get specific diagram details

#### PUT `/api/diagram/diagrams/<diagram_id>`
Update diagram details

#### DELETE `/api/diagram/diagrams/<diagram_id>`
Delete diagram

## SDLC Model Recommendations Logic

The advisor uses rule-based reasoning to recommend models:

- **Agile**: Iterative, small teams, short timelines, evolving requirements
- **Waterfall**: Sequential, fixed scope, clear requirements, regulatory compliance
- **Spiral**: High-risk, R&D projects, innovative solutions
- **V-Model**: Quality-focused, rigorous testing, critical systems

Each parameter contributes points to model scores, and the highest-scoring model is recommended.

## UML Diagram Types

### Use-Case Diagrams
Shows system functions (use-cases), actors, and their interactions. Use to define system requirements and functional boundaries.

### Class Diagrams
Models system structure with classes, attributes, methods, and relationships. Use for design and documentation.

### Sequence Diagrams
Shows interaction sequences between participants over time. Use to visualize workflows and communication flows.

### Activity Diagrams
Represents business processes and workflows. Use to model processes and decision flows.

## Testing

### Manual Testing
1. Open frontend in browser
2. Test SDLC Advisor:
   - Fill form with different parameters
   - Verify recommendations change appropriately
3. Test Diagram Generator:
   - Create diagrams with different types
   - Verify JSON structure is correct
4. Test Projects:
   - Verify saved projects appear in list
   - Test CRUD operations

### API Testing
Use tools like Postman or curl:
```bash
curl -X POST http://localhost:5000/api/advisor/recommend \
  -H "Content-Type: application/json" \
  -d '{"title":"Test","team_size":5,"risk_level":"Low","project_type":"Web","delivery_time":"Short","complexity":"Simple"}'
```

## Database

SQLite database automatically created at `/backend/smartsdlc.db`

### Schema

**Projects Table**:
- id (Primary Key)
- title, description
- team_size, risk_level, project_type
- delivery_time, budget, complexity
- recommended_model, recommendation_reason
- created_at, updated_at

**Diagrams Table**:
- id (Primary Key)
- project_id (Foreign Key)
- diagram_type, title, description
- mermaid_code, svg_output
- created_at, updated_at

## Usage Examples

### Example 1: E-commerce Platform
```
Team Size: 10-15
Risk Level: Medium
Project Type: Web
Timeline: 6 months
Budget: High
Complexity: Complex
→ Recommended: Agile (for adaptability) or Spiral (for risk management)
```

### Example 2: Medical Device Software
```
Team Size: 8-10
Risk Level: High
Project Type: R&D
Timeline: 12 months
Budget: High
Complexity: Complex
→ Recommended: Spiral (for innovation and risk mitigation)
```

### Example 3: Information System
```
Team Size: 3-5
Risk Level: Low
Project Type: Web
Timeline: 3 months
Budget: Medium
Complexity: Simple
→ Recommended: Agile (for quick delivery)
```

## Future Enhancements

- [ ] Multi-agent architecture with CrewAI integration
- [ ] LLM-based intelligent explanations
- [ ] Export diagrams as PNG/SVG/PDF
- [ ] Team collaboration features
- [ ] Code generation from diagrams
- [ ] Real-time diagram editing
- [ ] Template library
- [ ] Project timeline visualization
- [ ] Risk analysis module
- [ ] Cost estimation

## Known Issues & Limitations

1. Single database - SQLite suitable for development only
2. No authentication/authorization
3. Diagrams render as Mermaid code (visit mermaid.live for visual rendering)
4. No real-time collaboration
5. Recommendations based on predefined rules (not ML-based)

## Troubleshooting

### Backend won't start
- Ensure Python 3.11+ installed: `python --version`
- Check virtual environment activated
- Reinstall dependencies: `pip install -r requirements.txt --force-reinstall`

### Frontend can't connect to backend
- Verify Flask server running on port 5000
- Check CORS is enabled (should be by default)
- Browser console (F12) for error messages

### Database errors
- Delete `smartsdlc.db` and restart backend to recreate
- Check file permissions in backend directory

## Performance Considerations

- Database queries may be slow with large datasets - consider PostgreSQL for production
- Mermaid rendering can be slow for very complex diagrams
- Frontend tested with 100+ projects without issues

## Security Notes

⚠️ **Development Only**
- No authentication implemented
- No input validation/sanitization
- CORS allows all origins
- Database unencrypted

For production:
- Implement JWT authentication
- Add input validation
- Restrict CORS
- Use PostgreSQL
- Add rate limiting
- Implement audit logging

## Contributing

This is an academic project for course CSE-DS 26, VNRVJIET.

## License

Educational use only

## Authors

- VAJJE VENU (24071A67D2)
- PHANI (24071A67D3)
- AKSHARA (24071A67D6)
- NIHARIKA (25075A6710)

**Course**: Python for Statistical Analysis and Software Engineering Laboratory (22PC2DS211)  
**Guide**: Mrs. Naga Vardhini  
**Institution**: VNRVJIET, Hyderabad

## Support

For issues or questions:
1. Check README.md for common issues
2. Review API endpoints documentation
3. Check database schema
4. Verify all dependencies installed

## Version History

**v1.0.0** (April 2026)
- Initial release
- SDLC Advisor with 4 model recommendations
- UML Diagram Generator (4 types)
- Project management
- Web-based UI

---

**Last Updated**: April 29, 2026

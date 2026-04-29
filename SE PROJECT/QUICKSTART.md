# SmartSDLC - Quick Start Guide

## ⚡ 5-Minute Setup

### Step 1: Install Backend Dependencies
```bash
cd backend
pip install -r requirements.txt
```

### Step 2: Start the Flask Server
```bash
cd backend
python run.py
```
✅ Backend runs on `http://localhost:5000`

### Step 3: Open Frontend
Open `frontend/index.html` in your web browser
✅ Frontend will connect to Flask backend automatically

## 🎯 Quick Test

### Test SDLC Advisor
1. Go to "SDLC Advisor" tab
2. Fill in the form:
   - Project Title: "My First Project"
   - Team Size: 1-5 (Small)
   - Risk Level: Low
   - Project Type: Web Application
   - Delivery Timeline: Short
   - Complexity: Simple
3. Click "Get Recommendation"
4. See "Agile" recommended

### Test UML Diagrams
1. Go to "UML Diagrams" tab
2. Select "Use-Case Diagram"
3. Enter:
   - Title: "Library System"
   - Actors: Librarian, Student
   - Use Cases: 
   ```json
   [
     {"name": "Register Book", "actors": ["Librarian"]},
     {"name": "Borrow Book", "actors": ["Student"]}
   ]
   ```
4. Click "Generate Diagram"
5. View Mermaid code output

### View Projects
1. Go to "My Projects" tab
2. See all saved projects
3. Click "Refresh" to reload

## 📁 Project Structure

```
SmartSDLC/
├── backend/          ← Flask API server
│   ├── app/
│   │   ├── models/   ← Database models
│   │   ├── routes/   ← API endpoints
│   │   └── services/ ← Business logic
│   ├── run.py        ← Start server here
│   └── requirements.txt
├── frontend/         ← Web UI
│   └── index.html    ← Open in browser
└── README.md         ← Full documentation
```

## 🔌 API Quick Reference

### SDLC Recommendation
```bash
curl -X POST http://localhost:5000/api/advisor/recommend \
  -H "Content-Type: application/json" \
  -d '{
    "title": "My App",
    "team_size": 5,
    "risk_level": "Low",
    "project_type": "Web",
    "delivery_time": "Short",
    "complexity": "Simple"
  }'
```

### Generate Diagram
```bash
curl -X POST http://localhost:5000/api/diagram/generate \
  -H "Content-Type: application/json" \
  -d '{
    "diagram_type": "usecase",
    "title": "My System",
    "actors": ["User", "Admin"],
    "use_cases": [
      {"name": "Login", "actors": ["User"]}
    ]
  }'
```

## 📊 SDLC Models Explained

| Model | Best For | Timeline | Team |
|-------|----------|----------|------|
| **Agile** | Evolving requirements, web apps | Short-Medium | Small-Medium |
| **Waterfall** | Fixed scope, clear requirements | Long | Medium-Large |
| **Spiral** | High-risk, R&D projects | Long | Medium |
| **V-Model** | Quality-critical systems | Long | Medium-Large |

## 🐛 Troubleshooting

### Backend won't start
```bash
# Check Python version (needs 3.11+)
python --version

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall

# Check port 5000 is available
netstat -an | grep 5000
```

### Frontend can't connect
- Open browser console (F12)
- Check if Flask server is running
- Verify URL is `http://localhost:5000`

### Database issues
```bash
# Delete and recreate database
rm smartsdlc.db
python run.py  # Will recreate on start
```

## 📚 Diagram Format Examples

### Use-Case
```json
{
  "diagram_type": "usecase",
  "title": "System Diagram",
  "actors": ["User", "Admin"],
  "use_cases": [
    {"name": "Login", "actors": ["User", "Admin"]},
    {"name": "Manage Users", "actors": ["Admin"]}
  ]
}
```

### Class
```json
{
  "diagram_type": "class",
  "title": "Data Model",
  "classes": [
    {
      "name": "User",
      "attributes": [
        {"name": "id", "type": "int"},
        {"name": "name", "type": "string"}
      ],
      "methods": [
        {"name": "login", "parameters": [], "return_type": "bool"}
      ]
    }
  ]
}
```

### Sequence
```json
{
  "diagram_type": "sequence",
  "title": "Login Flow",
  "actors": ["User", "Server", "Database"],
  "messages": [
    {"from": "User", "to": "Server", "message": "Login Request"},
    {"from": "Server", "to": "Database", "message": "Check Credentials"},
    {"from": "Database", "to": "Server", "message": "User Found"},
    {"from": "Server", "to": "User", "message": "Login Success"}
  ]
}
```

### Activity
```json
{
  "diagram_type": "activity",
  "title": "Process Flow",
  "activities": ["Start", "Check Email", "Send Verification", "Confirm Email"],
  "transitions": [
    {"from": 0, "to": 1},
    {"from": 1, "to": 2},
    {"from": 2, "to": 3}
  ]
}
```

## 📞 Support

- Check `/backend/smartsdlc.db` to verify database is created
- Visit `http://mermaid.live` to visualize Mermaid diagrams
- Read full README.md for complete documentation
- All API endpoints return JSON responses

## 🚀 Next Steps

1. Explore different SDLC recommendation scenarios
2. Try all 4 diagram types
3. Save multiple projects
4. Read the full README.md for advanced features
5. Modify rules in `backend/app/services/sdlc_advisor.py` to customize recommendations

---

**Happy coding! 🎉**

Questions? Check README.md or review the API documentation.

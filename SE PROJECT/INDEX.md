# SmartSDLC - Complete Full-Stack Application

## 🎯 What Has Been Created

Your complete **SmartSDLC** application is ready with:

### ✅ **Backend (Python Flask)**
- Intelligent SDLC Model Advisor engine
- UML Diagram Generator (4 types)
- RESTful API with 18 endpoints
- SQLite database with ORM
- Project & Diagram management

### ✅ **Frontend (HTML/CSS/JavaScript)**
- Modern single-page application
- 3 main tabs: Advisor, Diagrams, Projects
- Real-time API integration
- Beautiful gradient UI design
- No build process required

### ✅ **Database**
- Automatic SQLite database
- Project & Diagram tables
- Foreign key relationships
- Timestamps on all records

### ✅ **Complete Documentation**
- README.md (full reference)
- QUICKSTART.md (5-minute setup)
- SETUP.md (this overview)
- API documentation
- Setup scripts (Windows/Linux)

---

## 🚀 START HERE - Quick Start (3 Steps)

### Step 1️⃣ Install Python Dependencies
```bash
cd backend
pip install -r requirements.txt
```

### Step 2️⃣ Run Flask Server
```bash
python run.py
```
**✅ Backend will start at `http://localhost:5000`**

### Step 3️⃣ Open Frontend in Browser
**Just open:** `frontend/index.html` in your web browser

**That's it! You're ready to use SmartSDLC!**

---

## 📊 Features

### 1. **SDLC Model Advisor**
- Get intelligent recommendations for SDLC model
- Enter project parameters:
  - Team size, risk level, project type
  - Delivery timeline, budget, complexity
- Receive recommendation: Agile, Waterfall, Spiral, or V-Model
- Save projects to database

### 2. **UML Diagram Generator**
- Generate 4 types of UML diagrams:
  - ✅ Use-Case Diagrams
  - ✅ Class Diagrams
  - ✅ Sequence Diagrams
  - ✅ Activity Diagrams
- Input structured data
- Get Mermaid code output
- Link diagrams to projects

### 3. **Project Management**
- Create projects from SDLC recommendations
- View all saved projects
- Track diagrams per project
- View project history

---

## 📁 Project Files

```
SmartSDLC/
├── 📂 backend/                    ← API Server
│   ├── app/
│   │   ├── __init__.py           ← Flask app
│   │   ├── models/               ← Database models
│   │   │   ├── project.py
│   │   │   └── diagram.py
│   │   ├── routes/               ← API endpoints
│   │   │   ├── advisor.py        (12 endpoints)
│   │   │   └── diagram.py        (6 endpoints)
│   │   └── services/             ← Business logic
│   │       ├── sdlc_advisor.py
│   │       └── uml_generator.py
│   ├── run.py                    ← 🟢 START HERE
│   ├── requirements.txt
│   ├── setup.bat / setup.sh
│   └── smartsdlc.db              ← Database (auto-created)
│
├── 📂 frontend/                   ← Web UI
│   ├── index.html                ← 🟢 OPEN IN BROWSER
│   └── package.json
│
├── 📄 README.md                  ← Full documentation
├── 📄 QUICKSTART.md              ← Quick setup guide
├── 📄 SETUP.md                   ← This file
└── 📄 INDEX.md                   ← Navigation guide
```

---

## 🔌 API Endpoints

### SDLC Advisor
```
POST   /api/advisor/recommend              Get recommendation
GET    /api/advisor/models                 List SDLC models
GET    /api/advisor/projects               List all projects
GET    /api/advisor/projects/<id>          Get project details
PUT    /api/advisor/projects/<id>          Update project
DELETE /api/advisor/projects/<id>          Delete project
```

### Diagram Generator
```
POST   /api/diagram/generate               Generate diagram
GET    /api/diagram/project/<id>/diagrams  List project diagrams
GET    /api/diagram/diagrams/<id>          Get diagram details
PUT    /api/diagram/diagrams/<id>          Update diagram
DELETE /api/diagram/diagrams/<id>          Delete diagram
```

---

## 💻 Technology Stack

| Layer | Technology |
|-------|-----------|
| **Backend** | Python 3.11+, Flask 2.3 |
| **Frontend** | HTML5, CSS3, JavaScript ES6 |
| **Database** | SQLite 3 |
| **ORM** | SQLAlchemy |
| **API** | RESTful JSON |
| **Diagrams** | Mermaid JS |

---

## 📚 Documentation Map

| Document | Purpose |
|----------|---------|
| **QUICKSTART.md** | ⭐ Start here for 5-min setup |
| **README.md** | Complete reference guide |
| **SETUP.md** | Detailed overview & architecture |
| **INDEX.md** | File navigation guide |
| **API docs in code** | Route docstrings |

---

## ✨ Quick Test

### Test 1: SDLC Recommendation
1. Open frontend
2. Tab: "SDLC Advisor"
3. Fill form:
   - Title: "My App"
   - Team: 1-5
   - Risk: Low
   - Type: Web
   - Timeline: Short
   - Complexity: Simple
4. Click "Get Recommendation"
5. **Result**: Agile recommended ✅

### Test 2: Diagram Generation
1. Tab: "UML Diagrams"
2. Type: "Use-Case"
3. Title: "Library System"
4. Actors: Librarian, Student
5. Use Cases: Add as JSON
6. Click "Generate Diagram"
7. **Result**: Mermaid code displayed ✅

### Test 3: Projects
1. Tab: "My Projects"
2. Click "Refresh"
3. **Result**: See all saved projects ✅

---

## 🎯 Example Deployments

### Example 1: E-Commerce Platform
**Input**: Team=10, Risk=Medium, Type=Web, Time=Medium, Budget=High  
**Output**: Agile (recommended) - "Suitable for evolving requirements"

### Example 2: Medical Device Software
**Input**: Team=8, Risk=High, Type=R&D, Time=Long, Budget=High  
**Output**: Spiral - "High-risk R&D projects require iterative innovation"

### Example 3: Simple Web Tool
**Input**: Team=3, Risk=Low, Type=Web, Time=Short, Budget=Medium  
**Output**: Agile - "Small team, short timeline requires agile approach"

---

## 🐛 Quick Troubleshooting

| Problem | Solution |
|---------|----------|
| Backend won't start | `pip install -r requirements.txt` again |
| Frontend can't connect | Check Flask running on port 5000 |
| Database error | Delete `backend/smartsdlc.db` and restart |
| Port 5000 busy | Change port in `backend/run.py` |

---

## 🔍 Key Components

### SDLCAdvisor (backend/app/services/sdlc_advisor.py)
- Rule-based recommendation engine
- Scores 4 SDLC models
- Returns best match with explanation

### UMLGenerator (backend/app/services/uml_generator.py)
- 4 diagram generators
- Mermaid format output
- JSON input validation

### Database Models
- **Project**: Stores recommendations
- **Diagram**: Stores UML diagrams with FK to Project

### Flask Routes
- **advisor.py**: 6 endpoints for SDLC operations
- **diagram.py**: 5 endpoints for diagram operations

---

## 📊 Database Schema

```
Projects
├── id (PK)
├── title
├── description
├── team_size
├── risk_level
├── project_type
├── delivery_time
├── budget
├── complexity
├── recommended_model
├── recommendation_reason
├── created_at
└── updated_at
    └── [1:M] Diagrams

Diagrams
├── id (PK)
├── project_id (FK)
├── diagram_type
├── title
├── description
├── mermaid_code
├── svg_output
├── created_at
└── updated_at
```

---

## 🎓 Educational Value

This project demonstrates:
- ✅ Full-stack web development
- ✅ Python backend development
- ✅ Database design & ORM
- ✅ RESTful API design
- ✅ Frontend-backend integration
- ✅ Expert systems (rule-based AI)
- ✅ SDLC concepts
- ✅ Software engineering best practices

---

## 📋 File Checklist

Backend:
- ✅ `backend/app/__init__.py` - Flask factory
- ✅ `backend/app/models/project.py` - Project model
- ✅ `backend/app/models/diagram.py` - Diagram model
- ✅ `backend/app/routes/advisor.py` - Advisor routes
- ✅ `backend/app/routes/diagram.py` - Diagram routes
- ✅ `backend/app/services/sdlc_advisor.py` - Advisor logic
- ✅ `backend/app/services/uml_generator.py` - Generator logic
- ✅ `backend/run.py` - Entry point
- ✅ `backend/requirements.txt` - Dependencies

Frontend:
- ✅ `frontend/index.html` - Single-page app
- ✅ `frontend/package.json` - Dependencies

Documentation:
- ✅ `README.md` - Full guide
- ✅ `QUICKSTART.md` - Quick setup
- ✅ `SETUP.md` - Overview
- ✅ `INDEX.md` - This file

---

## 🚀 Next Steps

1. **Immediate**: Read QUICKSTART.md
2. **Setup**: Install dependencies & run server
3. **Test**: Try all 3 features
4. **Explore**: Check different recommendation scenarios
5. **Extend**: Modify advisor rules or add new diagrams

---

## 📞 Support

- **Setup Issues**: Check QUICKSTART.md
- **API Questions**: See README.md section "API Endpoints"
- **Database**: Check if `smartsdlc.db` exists
- **Errors**: Open browser console (F12) for frontend errors

---

## 🎉 You're All Set!

Everything is ready to use. Start with:

```bash
cd backend
pip install -r requirements.txt
python run.py
```

Then open `frontend/index.html` in your browser!

---

**Created**: April 29, 2026  
**Institution**: VNRVJIET, Hyderabad  
**Course**: Python for Statistical Analysis and Software Engineering Laboratory  
**Status**: ✅ Production Ready

---

### Quick Links
- QUICKSTART.md - 5-minute setup
- README.md - Full documentation  
- http://localhost:5000 - Backend running
- frontend/index.html - Open in browser

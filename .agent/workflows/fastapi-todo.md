---
description: Standard Operating Procedure for FastAPI Todo Backend Development
---

# FastAPI Todo Backend - SOP

## 🚀 Quick Start

### 1. Initial Setup
```bash
# Navigate to project directory
cd c:\Users\ritik kaushal\Downloads\todo_app

# Create virtual environment
python -m venv venv

# Activate virtual environment (Windows)
.\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Start the API Server
```bash
# Run with auto-reload for development
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 3. API Documentation
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

---

## 📋 CLI Commands Reference

### Add a Todo
```bash
python cli.py add "Task title" --description "Optional description"
```

### List All Todos
```bash
python cli.py list
python cli.py list --all        # Include completed
python cli.py list --pending    # Only pending
```

### Mark as Complete
```bash
python cli.py done <todo_id>
```

### Update a Todo
```bash
python cli.py update <todo_id> --title "New title"
python cli.py update <todo_id> --description "New description"
```

### Delete a Todo
```bash
python cli.py delete <todo_id>
```

---

## 🔧 Development Workflow

### Phase 1: Easy Features ⭐
1. Set up project structure
2. Create basic CRUD API
3. Implement CLI client
4. Test basic operations

### Phase 2: Intermediate Features ⭐⭐
1. Add categories/tags to todos
2. Implement priority levels
3. Add due dates
4. Create search/filter functionality

### Phase 3: Advanced Features ⭐⭐⭐
1. Implement JWT authentication
2. Add multi-user support
3. Create task sharing
4. Build analytics dashboard
5. Add export/import features

---

## 🧪 Testing Commands

### Run API Tests
```bash
# Test health endpoint
curl http://localhost:8000/health

# Test CRUD operations
curl -X GET http://localhost:8000/todos
curl -X POST http://localhost:8000/todos -H "Content-Type: application/json" -d "{\"title\":\"Test Task\"}"
curl -X PUT http://localhost:8000/todos/1 -H "Content-Type: application/json" -d "{\"completed\":true}"
curl -X DELETE http://localhost:8000/todos/1
```

---

## 📁 Project Structure
```
todo_app/
├── .agent/
│   └── workflows/
│       └── fastapi-todo.md    # This SOP
├── main.py                    # FastAPI application
├── database.py                # Database configuration
├── models.py                  # SQLAlchemy models
├── schemas.py                 # Pydantic schemas
├── cli.py                     # Terminal client
├── requirements.txt           # Dependencies
├── todos.db                   # SQLite database (auto-created)
└── venv/                      # Virtual environment
```

---

## ⚠️ Troubleshooting

| Issue | Solution |
|-------|----------|
| Port already in use | Use `--port 8001` or kill existing process |
| Module not found | Ensure venv is activated, reinstall requirements |
| Database locked | Close other connections, restart server |
| CLI connection error | Ensure API server is running first |

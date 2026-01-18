# Todo App 📝

A modern todo application with FastAPI backend, CLI client, and web frontend.

## Features

- ✅ **RESTful API** - Full CRUD operations
- 🖥️ **CLI Client** - Manage todos from terminal
- 🌐 **Web Frontend** - Beautiful dark mode UI
- 💾 **SQLite Database** - Persistent storage

## Quick Start

### 1. Setup
```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
.\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Run the Server
```bash
python -m uvicorn main:app --reload
```

### 3. Access
- **Web App**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

## CLI Usage

```bash
python cli.py add "My task"       # Add todo
python cli.py list                # List todos
python cli.py done 1              # Mark #1 complete
python cli.py delete 1            # Delete #1
```

## Tech Stack

- **Backend**: FastAPI, SQLAlchemy, Pydantic
- **Database**: SQLite
- **CLI**: Typer, Rich
- **Frontend**: HTML, CSS, JavaScript

## License

MIT

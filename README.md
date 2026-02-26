# Financial Document Analyzer (CrewAI Debugged & Upgraded)

## 🚀 Overview

This project is a Financial Document Analyzer built using:

- FastAPI
- CrewAI (multi-agent orchestration)
- OpenAI API
- Redis (message broker)
- Celery (background worker queue)
- SQLite (database persistence)
- SQLAlchemy (ORM)

The original codebase contained deterministic bugs, dependency conflicts, poor prompt design, and lacked scalability.

This submission:

- Fixes all deterministic issues
- Improves prompt quality and output reliability
- Upgrades architecture to handle concurrent requests
- Adds database persistence for task lifecycle tracking
- Converts the project into a production-style backend system

---

# ✅ Bugs Found & How They Were Fixed

## 1️⃣ Import & Module Errors

### Problem
- Incorrect imports (`tool` imported from wrong modules)
- Circular dependencies between main.py and tasks
- Missing Celery task modules

### Fix
- Refactored architecture into:
  - `main.py` → API layer
  - `crew_runner.py` → CrewAI execution
  - `tasks.py` → Celery background tasks
- Removed incorrect imports
- Ensured clean separation of concerns

---

## 2️⃣ Dependency Conflicts

### Problem
- Conflicting `pydantic`, `openai`, `crewai` versions
- Missing `python-multipart`
- Pip resolver errors

### Fix
- Used Python 3.11 isolated virtual environment
- Cleaned requirements.txt
- Installed correct compatible versions

---

## 3️⃣ FastAPI File Upload Failure

### Error
Form data requires "python-multipart"


### Fix

pip install python-multipart


---

## 4️⃣ Celery Worker Failing on Windows

### Error

PermissionError: WinError 5

### Cause
Celery prefork pool is incompatible with Windows.

### Fix
Run worker with:

celery -A celery_app:celery_app worker --loglevel=info --pool=solo

---

## 5️⃣ Uvicorn Syntax Errors

### Problem
Improper try/except block indentation and misplaced database code.

### Fix
Rewritten structured and clean `main.py`.

---

# 🧠 Prompt Improvements

The original prompts were vague and allowed hallucinations.

### Improvements:

- Clear role definition for each agent
- Explicit hallucination prevention
- Deterministic input passing (`query`, `file_path`)
- Structured JSON output enforcement
- Confidence scoring
- Separation of factual statements from assumptions

### Enforced JSON Output Format

```json
{
  "document_summary": "...",
  "financial_highlights": [],
  "risks": [],
  "investment_insights": [],
  "confidence_level": "High | Medium | Low"
}

This improves reliability and makes outputs machine-readable.

🏗️ Architecture Upgrade (Bonus Implementation)
Before

Synchronous request → model execution

After

Scalable async system:

User
↓
FastAPI
↓
Redis Queue
↓
Celery Worker
↓
CrewAI Agents
↓
SQLite Database

🚀 Bonus Enhancements
✅ Queue Worker Model

-Redis used as message broker
-Celery for background task processing
-Non-blocking API
-Status polling endpoint
-Concurrent request handling

✅ Database Integration

-SQLite database
-SQLAlchemy ORM
-Persistent task tracking
-Task lifecycle states:
    -processing
    -completed
    -failed
    -/history endpoint for retrieving past analyses

📦 Project Structure
financial-document-analyzer/
│
├── main.py              # FastAPI application
├── celery_app.py        # Celery configuration
├── tasks.py             # Background task definitions
├── crew_runner.py       # CrewAI execution logic
├── agents.py            # Agent definitions
├── task.py              # CrewAI task definitions
├── tools.py             # Custom tools
├── database.py          # DB connection setup
├── models.py            # SQLAlchemy models
│
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore

⚙️ Setup Instructions
1️⃣ Clone Repository
git clone <repo-url>
cd financial-document-analyzer

2️⃣ Create Virtual Environment (Python 3.11)
python -m venv .venv311
.\.venv311\Scripts\activate

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Create .env File
Create a file named .env:
OPENAI_API_KEY=your_api_key_here

5️⃣ Install & Start Redis (WSL Ubuntu)
Install Ubuntu:
wsl --install -d Ubuntu
Start Redis:
sudo service redis-server start
Verify:
redis-cli ping
Should return:
PONG

6️⃣ Start Celery Worker
celery -A celery_app:celery_app worker --loglevel=info --pool=solo

7️⃣ Start FastAPI
uvicorn main:app --reload

📚 API Documentation

Swagger UI available at:
http://127.0.0.1:8000/docs

🔹 POST /analyze
Upload financial document.

Returns:

{
  "status": "processing",
  "task_id": "uuid"
}

🔹 GET /status/{task_id}
Check background task status.
Possible responses:
Pending:

{
  "status": "pending"
}

Completed:

{
  "status": "completed",
  "analysis": { ... }
}

Failed:

{
  "status": "failed",
  "error": "..."
}

🔹 GET /history
Returns all stored analysis records.
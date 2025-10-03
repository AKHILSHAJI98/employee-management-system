# employee-management-system (FastAPI)
REST API for managing employees using FastAPI and SQLite

## Features
- Create, List, Update, Delete Employees
- Filter by department
- Pagination (`skip`, `limit`)
- Search by name (bonus)
- Export in CSV/JSON

## Run Locally
```bash
git clone https://github.com/AKHILSHAJI98/employee-management-system.git
cd employee-management-system
pip install -r requirements.txt
uvicorn app.main:app --reload

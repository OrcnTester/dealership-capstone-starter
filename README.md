# Dealership Reviews Capstone — Starter Kit (Template)

This repository is a **starter template** to help you complete the capstone rubric items (Django + React).
It is **not** a complete, submission-ready solution.

## What you need to do
- Implement the API logic in `server/api/views.py` (marked with TODOs)
- Run the app locally and **record real outputs** into the required files (cURL outputs, server logs)
- Take **your own screenshots** and replace the placeholder images under `submission/`
- Deploy and update `submission/deploymentURL`

## Quick start (local)

```bash
cd server
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Frontend (optional for the rubric files; recommended for screenshots):

```bash
cd server/frontend
npm install
npm run dev
```

## Rubric artifact locations
All rubric-required “files named X” and screenshots live in:
- `submission/`

Replace placeholders with your real outputs/screenshots before submission.

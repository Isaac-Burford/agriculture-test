# Interview REST API

A FastAPI project scaffold.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
uvicorn app.main:app --reload
```

- API: http://127.0.0.1:8000
- Interactive docs: http://127.0.0.1:8000/docs
- Health: http://127.0.0.1:8000/health

## Structure

```
app/
├── main.py          # App entrypoint, root & health routes
├── api/
│   ├── routes.py    # API v1 route handlers
│   └── ...
├── core/            # Config, security, shared logic
└── ...
```

# enterprise-transformation-validator

Minimal FastAPI starter project for validating enterprise transformation plans.

## Project structure

```text
app/
  main.py
  models.py
  validator.py
  sample_data.py
  scoring.py
tests/
  test_validator.py
requirements.txt
README.md
.gitignore
```

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run the API

```bash
uvicorn app.main:app --reload
```

Open:
- Swagger UI: http://127.0.0.1:8000/docs
- Health endpoint: http://127.0.0.1:8000/health
- Legacy invoice: http://127.0.0.1:8000/legacy/invoice
- Transformed invoice: http://127.0.0.1:8000/transformed/invoice
- Validation summary: http://127.0.0.1:8000/validate/invoice

## Run tests

```bash
pytest
```

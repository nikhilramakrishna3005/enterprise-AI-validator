from fastapi import FastAPI

from app.models import TransformationInput
from app.sample_data import SAMPLE_TRANSFORMATION
from app.validator import validate_transformation

app = FastAPI(title="enterprise-transformation-validator")


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/sample")
def get_sample_data() -> dict:
    return SAMPLE_TRANSFORMATION


@app.post("/validate")
def validate(payload: TransformationInput):
    return validate_transformation(payload)

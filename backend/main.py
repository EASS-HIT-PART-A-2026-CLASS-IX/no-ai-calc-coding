import logging

from calculator_models import CalculationRequest, CalculationResponse
from fastapi import FastAPI

logger = logging.getLogger(__name__)

app = FastAPI(title="Calculator API", version="1.0.0")

@app.get("/")
def root():
    return {"service": "calculator-api", "status": "ok"}


@app.get("/healthz")
def healthz():
    return {"status": "ok"}


def calculate(req: CalculationRequest, operator: str) -> CalculationResponse:
    logger.info("request=%s id=%s a=%s b=%s", operator, req.id, req.a, req.b)
    result = req.a + req.b if operator == "add" else req.a - req.b
    return CalculationResponse(**req.model_dump(), res=result)


@app.post("/add", response_model=CalculationResponse)
def add(req: CalculationRequest) -> CalculationResponse:
    return calculate(req, "add")


@app.post("/sub", response_model=CalculationResponse)
def sub(req: CalculationRequest) -> CalculationResponse:
    return calculate(req, "sub")

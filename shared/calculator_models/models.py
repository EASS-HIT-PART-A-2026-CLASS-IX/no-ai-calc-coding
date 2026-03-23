from pydantic import BaseModel


class CalculationRequest(BaseModel):
    id: int = 0
    a: float
    b: float


class CalculationResponse(CalculationRequest):
    res: float

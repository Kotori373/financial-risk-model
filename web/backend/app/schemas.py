from pydantic import BaseModel, Field


class RiskAnalyzeRequest(BaseModel):
    age: int = Field(ge=18, le=80)
    monthly_income: float = Field(gt=0)
    debt_ratio: float = Field(ge=0, le=100)
    overdue_count: int = Field(ge=0, le=24)
    income_stability: str = Field(min_length=1, max_length=30)
    transaction_feature: str = Field(min_length=1, max_length=80)


class RiskAnalyzeResponse(BaseModel):
    risk_level: str
    reasons: list[str]
    suggestion: str
    raw_text: str

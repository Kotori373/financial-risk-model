from fastapi.testclient import TestClient
import pytest
import httpx

from app.main import app


class FakeRiskService:
    async def analyze(self, payload):
        return {
            "risk_level": "高风险",
            "reasons": ["负债收入比较高", "近6个月存在逾期记录"],
            "suggestion": "建议降低授信额度或要求补充担保。",
            "raw_text": "风险等级：高风险\n主要原因：\n1. 负债收入比较高\n2. 近6个月存在逾期记录\n审核建议：建议降低授信额度或要求补充担保。",
        }


def test_analyze_returns_structured_result():
    app.state.risk_service = FakeRiskService()
    client = TestClient(app)

    response = client.post(
        "/api/risk/analyze",
        json={
            "age": 32,
            "monthly_income": 8000,
            "debt_ratio": 62,
            "overdue_count": 2,
            "income_stability": "收入波动较大",
            "transaction_feature": "大额资金快进快出",
        },
    )

    assert response.status_code == 200
    assert response.json()["risk_level"] == "高风险"
    assert "负债收入比较高" in response.json()["reasons"]


def test_analyze_rejects_invalid_payload():
    client = TestClient(app)

    response = client.post(
        "/api/risk/analyze",
        json={
            "age": 12,
            "monthly_income": -1,
            "debt_ratio": 300,
            "overdue_count": -1,
            "income_stability": "",
            "transaction_feature": "",
        },
    )

    assert response.status_code == 422


class FailingRiskService:
    async def analyze(self, payload):
        raise httpx.ConnectError("connection failed")


def test_analyze_reports_model_api_connection_error():
    app.state.risk_service = FailingRiskService()
    client = TestClient(app)

    response = client.post(
        "/api/risk/analyze",
        json={
            "age": 32,
            "monthly_income": 8000,
            "debt_ratio": 62,
            "overdue_count": 2,
            "income_stability": "收入波动较大",
            "transaction_feature": "大额资金快进快出",
        },
    )

    assert response.status_code == 502
    assert "LLaMA-Factory API" in response.json()["detail"]

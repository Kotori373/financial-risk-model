import asyncio

from app.risk_service import RiskService
from app.schemas import RiskAnalyzeRequest


class FakeResponse:
    def raise_for_status(self):
        return None

    def json(self):
        return {
            "choices": [
                {
                    "message": {
                        "content": (
                            "风险等级：高风险\n"
                            "主要原因：\n"
                            "1. 负债收入比较高\n"
                            "2. 近6个月存在逾期记录\n"
                            "审核建议：建议降低授信额度或要求补充担保。"
                        )
                    }
                }
            ]
        }


class FakeAsyncClient:
    calls = []

    def __init__(self, **kwargs):
        self.calls.append(kwargs)

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc, traceback):
        return None

    async def post(self, *args, **kwargs):
        return FakeResponse()


def test_model_api_client_ignores_proxy_environment(monkeypatch):
    FakeAsyncClient.calls = []
    monkeypatch.setattr("app.risk_service.httpx.AsyncClient", FakeAsyncClient)

    service = RiskService()
    payload = RiskAnalyzeRequest(
        age=35,
        monthly_income=12000,
        debt_ratio=58,
        overdue_count=2,
        income_stability="收入稳定",
        transaction_feature="正常消费",
    )

    asyncio.run(service.analyze(payload))

    assert FakeAsyncClient.calls[0]["trust_env"] is False


def test_parse_response_accepts_inline_reason():
    text = (
        "风险等级：高风险\n"
        "主要原因：负债收入比为62%，近6个月逾期2次，收入波动较大，且存在大额资金快速进出特征\n"
        "审核建议：拒绝申请、降低授信额度或要求补充担保"
    )

    result = RiskService()._parse_response(text)

    assert result.risk_level == "高风险"
    assert result.reasons == [
        "负债收入比为62%，近6个月逾期2次，收入波动较大，且存在大额资金快速进出特征"
    ]
    assert result.suggestion == "拒绝申请、降低授信额度或要求补充担保"

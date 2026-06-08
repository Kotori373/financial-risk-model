import re

import httpx

from app.schemas import RiskAnalyzeRequest, RiskAnalyzeResponse


class RiskService:
    def __init__(
        self,
        api_url: str = "http://127.0.0.1:8000/v1/chat/completions",
        model: str = "qwen2.5-1.5b-financial-risk",
        timeout: float = 120.0,
    ) -> None:
        self.api_url = api_url
        self.model = model
        self.timeout = timeout

    async def analyze(self, payload: RiskAnalyzeRequest) -> RiskAnalyzeResponse:
        prompt = self._build_prompt(payload)
        async with httpx.AsyncClient(timeout=self.timeout, trust_env=False) as client:
            response = await client.post(
                self.api_url,
                json={
                    "model": self.model,
                    "messages": [
                        {
                            "role": "system",
                            "content": "你是金融风控审核助手，只输出风险等级、主要原因和审核建议。",
                        },
                        {"role": "user", "content": prompt},
                    ],
                    "temperature": 0.2,
                    "top_p": 0.9,
                    "max_tokens": 512,
                },
            )
            response.raise_for_status()

        data = response.json()
        content = data["choices"][0]["message"]["content"].strip()
        return self._parse_response(content)

    def _build_prompt(self, payload: RiskAnalyzeRequest) -> str:
        return (
            "请根据客户信息判断贷款风险等级，并说明主要原因和审核建议。\n"
            "请严格使用以下格式：\n"
            "风险等级：低风险/中风险/高风险\n"
            "主要原因：\n"
            "1. ...\n"
            "2. ...\n"
            "审核建议：...\n\n"
            f"客户年龄{payload.age}岁，月收入{payload.monthly_income:.0f}元，"
            f"负债收入比{payload.debt_ratio:.0f}%，近6个月逾期{payload.overdue_count}次，"
            f"{payload.income_stability}，交易特征为{payload.transaction_feature}。"
        )

    def _parse_response(self, text: str) -> RiskAnalyzeResponse:
        level_match = re.search(r"风险等级[:：]\s*(低风险|中风险|高风险)", text)
        suggestion_match = re.search(r"审核建议[:：]\s*(.+)", text, re.S)
        reason_matches = re.findall(r"(?:^|\n)\s*\d+[.、]\s*(.+)", text)
        inline_reason_match = re.search(r"主要原因[:：]\s*(.+?)(?:\n\s*审核建议[:：]|$)", text, re.S)
        parsed_reasons = [reason.strip() for reason in reason_matches]
        if not parsed_reasons and inline_reason_match:
            parsed_reasons = [
                reason.strip()
                for reason in re.split(r"[；;]\s*", inline_reason_match.group(1).strip())
                if reason.strip()
            ]

        return RiskAnalyzeResponse(
            risk_level=level_match.group(1) if level_match else "未识别",
            reasons=parsed_reasons or ["模型未按预期格式返回原因。"],
            suggestion=suggestion_match.group(1).strip() if suggestion_match else "请人工复核模型输出。",
            raw_text=text,
        )

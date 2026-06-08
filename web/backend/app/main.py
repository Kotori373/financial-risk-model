import os
from pathlib import Path

import httpx
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.risk_service import RiskService
from app.schemas import RiskAnalyzeRequest, RiskAnalyzeResponse


BASE_DIR = Path(__file__).resolve().parents[2]
FRONTEND_DIR = BASE_DIR / "frontend"

app = FastAPI(title="Financial Risk AI Demo")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.state.risk_service = RiskService(
    api_url=os.getenv("LLM_API_URL", "http://127.0.0.1:8000/v1/chat/completions"),
    model=os.getenv("LLM_MODEL", "qwen2.5-1.5b-financial-risk"),
)


@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/api/risk/analyze", response_model=RiskAnalyzeResponse)
async def analyze_risk(payload: RiskAnalyzeRequest) -> RiskAnalyzeResponse:
    try:
        return await app.state.risk_service.analyze(payload)
    except httpx.ConnectError as exc:
        raise HTTPException(
            status_code=502,
            detail="无法连接 LLaMA-Factory API，请先在 8000 端口启动模型服务。",
        ) from exc
    except httpx.HTTPStatusError as exc:
        raise HTTPException(
            status_code=502,
            detail=f"LLaMA-Factory API 返回错误状态：{exc.response.status_code}",
        ) from exc
    except (KeyError, IndexError, TypeError) as exc:
        raise HTTPException(
            status_code=502,
            detail="LLaMA-Factory API 返回格式不符合 OpenAI chat/completions 格式。",
        ) from exc


app.mount("/", StaticFiles(directory=FRONTEND_DIR, html=True), name="frontend")

# 项目状态

## 已整理

- 已复制旧数据集项目到 `dataset/`
- 已复制旧前后端展示系统到 `web/`
- 已复制历史导出包到 `outputs/financial-risk-web.zip`
- 已复制训练后的 LoRA adapter 和 checkpoint 到 `models/qwen2.5-1.5b-lora-financial-risk/`
- 已新增 `configs/`，里面的 LLaMA-Factory 配置直接指向本项目内的 adapter

## 当前能力

- 数据集：训练集 200 条，评测集 40 条
- 微调配置：`Qwen2.5-1.5B + LoRA`，另有 `Qwen2.5-7B + QLoRA` 配置
- 模型产物：`Qwen2.5-1.5B` 金融风控 LoRA adapter，约 163 MB
- 后端：FastAPI，接口 `/api/risk/analyze`
- 前端：静态页面，调用后端展示风险等级、主要原因、审核建议和模型原始输出

## 最近修复

- 后端调用本地 LLaMA-Factory API 时设置 `trust_env=False`，避免本地请求被系统代理影响。
- 后端解析模型输出时支持 `主要原因：...` 同行格式。

## 常用命令

```powershell
cd C:\Users\admin\Documents\Codex\financial-risk-model\web\backend
pytest
uvicorn app.main:app --host 127.0.0.1 --port 7861
```

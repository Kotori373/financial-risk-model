# 金融风控智能分析系统

该项目是 `Qwen2.5-1.5B + LoRA` 金融风控模型的展示界面。

## 架构

```text
浏览器页面
  -> FastAPI /api/risk/analyze
  -> LLaMA-Factory OpenAI 兼容 API
  -> Qwen2.5-1.5B + financial-risk LoRA Adapter
```

## 1. 启动 LLaMA-Factory API

在 `C:\Users\admin\LLaMA-Factory` 执行：

```powershell
conda activate llamafactory311
cd C:\Users\admin\LLaMA-Factory
$env:API_PORT="8000"
llamafactory-cli api finetune/infer_qwen25_1_5b_lora.yaml
```

保持这个窗口不要关闭。

## 2. 启动展示系统

新开一个 PowerShell，进入本项目：

```powershell
conda activate llamafactory311
cd backend
pip install -r requirements.txt
uvicorn app.main:app --host 127.0.0.1 --port 7861
```

浏览器打开：

```text
http://127.0.0.1:7861
```

## 3. 后端配置

默认调用：

```text
http://127.0.0.1:8000/v1/chat/completions
```

如需修改：

```powershell
$env:LLM_API_URL="http://127.0.0.1:8000/v1/chat/completions"
$env:LLM_MODEL="qwen2.5-1.5b-financial-risk"
```

## 4. 测试

```powershell
cd backend
pytest
```

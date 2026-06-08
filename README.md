# 金融风控大模型微调项目

该项目整理自之前的金融风控微调和前后端展示系统，包含数据集、LLaMA-Factory 微调配置、FastAPI 后端和浏览器页面。

## 目录

- `dataset/`：金融风控指令微调数据集和训练配置
- `models/`：训练后的 LoRA adapter、checkpoint、训练日志和评估结果
- `configs/`：指向本项目模型产物的 LLaMA-Factory 推理/导出配置
- `web/`：前后端展示系统
- `outputs/`：历史导出文件

## 启动模型 API

在 `C:\Users\admin\LLaMA-Factory` 执行：

```powershell
conda activate llamafactory311
cd C:\Users\admin\LLaMA-Factory
$env:API_PORT="8000"
llamafactory-cli api finetune/infer_qwen25_1_5b_lora.yaml
```

训练后的 LoRA adapter 已整理到：

```text
C:\Users\admin\Documents\Codex\financial-risk-model\models\qwen2.5-1.5b-lora-financial-risk
```

如果要让 LLaMA-Factory 直接使用本项目里的 adapter，可把推理配置里的 `adapter_name_or_path` 指向该目录。

本项目已经提供对应配置：

```powershell
llamafactory-cli api C:\Users\admin\Documents\Codex\financial-risk-model\configs\llamafactory_infer_project_adapter.yaml
```

如需导出完整合并模型：

```powershell
llamafactory-cli export C:\Users\admin\Documents\Codex\financial-risk-model\configs\llamafactory_export_project_adapter.yaml
```

## 启动展示系统

新开一个 PowerShell：

```powershell
conda activate llamafactory311
cd C:\Users\admin\Documents\Codex\financial-risk-model\web\backend
$env:LLM_API_URL="http://127.0.0.1:8000/v1/chat/completions"
$env:LLM_MODEL="qwen2.5-1.5b-financial-risk"
uvicorn app.main:app --host 127.0.0.1 --port 7861
```

浏览器打开：

```text
http://127.0.0.1:7861
```

## 验证

```powershell
cd C:\Users\admin\Documents\Codex\financial-risk-model\web\backend
pytest
```

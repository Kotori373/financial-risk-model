# Project Instructions

## Communication

- 默认使用中文说明项目进展。
- 命令、路径、API 名称、错误信息保留英文原文。
- 修改代码前先查看本文件和相关 `README.md`。

## Project Scope

- `dataset/`：金融风控指令微调数据集、生成脚本、校验脚本、LLaMA-Factory 微调配置。
- `web/`：金融风控智能分析系统，包含 FastAPI 后端和静态前端页面。
- `outputs/`：可交付压缩包或导出文件。

## Development Rules

- 代码改动优先先补测试，再实现，再运行相关验证。
- 不修改密钥、凭据或真实敏感数据。
- 不引入新依赖，除非明确需要并说明原因。
- 保留现有目录结构，不做无关重构。

## Verification

- 数据集校验：

```powershell
cd dataset
python scripts/validate_dataset.py
python scripts/validate_finetune_files.py
```

- Web 后端测试：

```powershell
cd web\backend
pytest
```


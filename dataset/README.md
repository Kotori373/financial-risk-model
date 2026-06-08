# 金融风控指令微调数据集

该目录提供第一版可复现数据集，用于“智能微调-金融风控大模型微调”项目。

## 数据比例

- `70%` 规则生成的金融风控指令数据
- `20%` 公开信贷风险字段风格数据
- `10%` 金融文本风险分析样例

## 文件

- `scripts/generate_risk_dataset.py`：生成 `train.json` 和 `eval.json`
- `scripts/validate_dataset.py`：校验字段完整性和数据比例
- `datasets/train.json`：训练集，200 条
- `datasets/eval.json`：评测集，40 条
- `datasets/dataset_info.json`：LLaMA-Factory 数据集注册文件
- `finetune/qwen25_1_5b_lora_sft.yaml`：Qwen2.5-1.5B LoRA 微调配置
- `finetune/qwen25_7b_qlora_sft.yaml`：Qwen2.5-7B QLoRA 微调配置
- `finetune/INSTALL_AND_TRAIN.md`：安装与训练说明

## 格式

```json
{
  "instruction": "请根据客户信息判断贷款风险等级，并说明主要原因和审核建议。",
  "input": "客户A，年龄35岁，月收入12000元，负债收入比58%，近6个月逾期2次。",
  "output": "该客户为高风险。主要原因是负债收入比较高，且存在逾期记录，建议降低授信额度或要求补充担保。",
  "source_type": "rule_generated",
  "task_type": "loan_risk_assessment",
  "risk_level": "高风险"
}
```

## 使用

```bash
python scripts/generate_risk_dataset.py
python scripts/validate_dataset.py
python scripts/validate_finetune_files.py
```

生成的数据可直接转换为 LLaMA-Factory 的 Alpaca 格式使用。

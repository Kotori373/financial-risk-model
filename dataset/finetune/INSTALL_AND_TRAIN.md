# LLaMA-Factory 微调说明

## 推荐环境

- Python 3.10+
- NVIDIA GPU
- CUDA 版本需匹配 PyTorch
- 低配优先使用 `Qwen/Qwen2.5-1.5B-Instruct`
- 显存充足再使用 `Qwen/Qwen2.5-7B-Instruct`

## 安装

```bash
git clone https://github.com/hiyouga/LLaMA-Factory.git
cd LLaMA-Factory
pip install -e ".[torch,metrics]"
```

如果使用 `qwen25_7b_qlora_sft.yaml`，还需要：

```bash
pip install bitsandbytes
```

## 放置数据

把本项目的 `datasets` 目录复制到 `LLaMA-Factory` 根目录：

```text
LLaMA-Factory/
  datasets/
    dataset_info.json
    train.json
    eval.json
```

把本项目的 `finetune` 目录也复制到 `LLaMA-Factory` 根目录：

```text
LLaMA-Factory/
  finetune/
    qwen25_1_5b_lora_sft.yaml
    qwen25_7b_qlora_sft.yaml
```

## 开始训练

低配版本：

```bash
llamafactory-cli train finetune/qwen25_1_5b_lora_sft.yaml
```

高配 QLoRA 版本：

```bash
llamafactory-cli train finetune/qwen25_7b_qlora_sft.yaml
```

## 导出模型

```bash
llamafactory-cli export finetune/export_qwen25_1_5b_lora.yaml
```

## 推理测试

```bash
llamafactory-cli chat finetune/infer_qwen25_1_5b_lora.yaml
```

测试问题：

```text
请根据客户信息判断贷款风险等级，并说明主要原因和审核建议。
客户年龄32岁，月收入8000元，负债收入比62%，近6个月逾期2次，收入波动较大。
```

## 说明

本配置使用 `datasets/dataset_info.json` 注册自定义数据集。`train.json` 和 `eval.json` 均为 Alpaca 风格字段：

- `instruction`
- `input`
- `output`

LLaMA-Factory 会通过 `columns` 映射读取这些字段。

# 模型产物说明

## 已保存到本项目

训练后的 LoRA adapter 已复制到：

```text
models/qwen2.5-1.5b-lora-financial-risk/
```

该目录来自：

```text
C:\Users\admin\LLaMA-Factory\saves\qwen2.5-1.5b\lora\financial-risk
```

包含：

- `adapter_model.safetensors`：训练后的 LoRA 权重
- `adapter_config.json`：LoRA adapter 配置
- `tokenizer.json`、`tokenizer_config.json`、`chat_template.jinja`：推理相关 tokenizer/template 文件
- `trainer_log.jsonl`、`trainer_state.json`、`train_results.json`、`eval_results.json`、`all_results.json`：训练和评估记录
- `training_loss.png`、`training_eval_loss.png`：训练曲线
- `checkpoint-39/`：训练 checkpoint，包含 adapter、optimizer、scheduler 等状态

## 未保存到本项目

基础模型 `Qwen/Qwen2.5-1.5B-Instruct` 没有复制进项目。该基础模型通常位于 Hugging Face 缓存或由 LLaMA-Factory 按 `model_name_or_path` 自动加载，体积较大，不适合作为项目源码一起搬运。

没有发现已导出的完整合并模型目录：

```text
C:\Users\admin\LLaMA-Factory\exports
```

当前运行方式是基础模型加 LoRA adapter：

```text
Qwen/Qwen2.5-1.5B-Instruct
  + models/qwen2.5-1.5b-lora-financial-risk
```


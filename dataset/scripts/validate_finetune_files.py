import json
import sys
from pathlib import Path


REQUIRED_TRAIN_KEYS = [
    "model_name_or_path",
    "stage",
    "do_train",
    "finetuning_type",
    "dataset",
    "dataset_dir",
    "template",
    "output_dir",
    "learning_rate",
    "num_train_epochs",
]


def parse_simple_yaml(path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or ":" not in stripped:
            continue
        key, value = stripped.split(":", 1)
        values[key.strip()] = value.strip()
    return values


def main() -> int:
    base_dir = Path(__file__).resolve().parents[1]
    errors: list[str] = []

    dataset_info_path = base_dir / "datasets" / "dataset_info.json"
    dataset_info = json.loads(dataset_info_path.read_text(encoding="utf-8"))
    for dataset_name, config in dataset_info.items():
        file_name = config.get("file_name")
        if not file_name:
            errors.append(f"{dataset_name} missing file_name")
            continue
        if not (dataset_info_path.parent / file_name).exists():
            errors.append(f"{dataset_name} points to missing file: {file_name}")

    for yaml_path in [
        base_dir / "finetune" / "qwen25_1_5b_lora_sft.yaml",
        base_dir / "finetune" / "qwen25_7b_qlora_sft.yaml",
    ]:
        values = parse_simple_yaml(yaml_path)
        missing = [key for key in REQUIRED_TRAIN_KEYS if key not in values]
        if missing:
            errors.append(f"{yaml_path.name} missing keys: {missing}")
        if values.get("dataset") not in dataset_info:
            errors.append(f"{yaml_path.name} uses unknown dataset: {values.get('dataset')}")
        eval_dataset = values.get("eval_dataset")
        if eval_dataset and eval_dataset not in dataset_info:
            errors.append(f"{yaml_path.name} uses unknown eval_dataset: {eval_dataset}")

    if errors:
        print("\n".join(errors))
        return 1

    print("finetune file validation passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())

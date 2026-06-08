import json
import random
from pathlib import Path


SEED = 20260605
RNG = random.Random(SEED)


CUSTOMER_NAMES = [
    "客户A",
    "客户B",
    "客户C",
    "客户D",
    "客户E",
    "客户F",
    "客户G",
    "客户H",
]

INDUSTRIES = [
    "制造业",
    "餐饮服务",
    "跨境电商",
    "建筑工程",
    "物流运输",
    "教育培训",
    "零售贸易",
    "软件服务",
]

TRANSACTION_SCENES = [
    "短时间多笔转账",
    "夜间集中提现",
    "频繁向陌生账户付款",
    "大额资金快进快出",
    "交易金额与收入明显不匹配",
]

TEXT_SCENES = [
    "担保合同存在连带责任条款，但未明确反担保措施。",
    "企业公告显示主营收入下降，同时短期借款明显增加。",
    "贷款用途说明较笼统，资金流向缺少有效凭证。",
    "财报摘要显示应收账款周转放缓，经营现金流连续为负。",
    "授信申请材料中收入证明与银行流水存在差异。",
]


def risk_level(overdue_count: int, debt_ratio: float, income_stable: bool, abnormal_score: int) -> str:
    score = 0
    if overdue_count >= 3:
        score += 3
    elif overdue_count >= 1:
        score += 1
    if debt_ratio >= 0.65:
        score += 3
    elif debt_ratio >= 0.45:
        score += 1
    if not income_stable:
        score += 1
    score += abnormal_score

    if score >= 5:
        return "高风险"
    if score >= 2:
        return "中风险"
    return "低风险"


def recommendation(level: str) -> str:
    if level == "高风险":
        return "建议拒绝申请、降低授信额度或要求补充担保。"
    if level == "中风险":
        return "建议补充核验收入、负债和资金用途后再审批。"
    return "建议正常审批，并保持常规贷后监测。"


def make_rule_generated(index: int) -> dict:
    age = RNG.randint(22, 58)
    monthly_income = RNG.choice([4500, 6500, 8000, 12000, 18000, 26000, 35000])
    debt_ratio = RNG.choice([0.18, 0.26, 0.34, 0.48, 0.56, 0.68, 0.77])
    overdue_count = RNG.choice([0, 0, 1, 1, 2, 3, 4])
    income_stable = RNG.choice([True, True, True, False])
    abnormal_score = RNG.choice([0, 0, 1, 2])
    level = risk_level(overdue_count, debt_ratio, income_stable, abnormal_score)
    stable_text = "收入稳定" if income_stable else "收入波动较大"
    scene = RNG.choice(TRANSACTION_SCENES)

    return {
        "instruction": "请根据客户信息判断贷款风险等级，并说明主要原因和审核建议。",
        "input": (
            f"{CUSTOMER_NAMES[index % len(CUSTOMER_NAMES)]}，年龄{age}岁，月收入{monthly_income}元，"
            f"负债收入比{int(debt_ratio * 100)}%，近6个月逾期{overdue_count}次，"
            f"{stable_text}，交易特征为{scene}。"
        ),
        "output": (
            f"该客户为{level}。主要原因是负债收入比为{int(debt_ratio * 100)}%，"
            f"近6个月逾期{overdue_count}次，{stable_text}，且存在{scene}特征。"
            f"{recommendation(level)}"
        ),
        "source_type": "rule_generated",
        "task_type": "loan_risk_assessment",
        "risk_level": level,
    }


def make_public_credit(index: int) -> dict:
    age = RNG.randint(21, 65)
    revolving_utilization = RNG.choice([0.12, 0.31, 0.49, 0.72, 0.91])
    debt_ratio = RNG.choice([0.22, 0.39, 0.51, 0.66, 0.83])
    late_30_59 = RNG.choice([0, 0, 1, 2, 3])
    open_credit_lines = RNG.randint(2, 15)
    dependents = RNG.choice([0, 1, 2, 3])
    level = risk_level(late_30_59, debt_ratio, True, 1 if revolving_utilization > 0.7 else 0)

    return {
        "instruction": "请参考公开信贷风险字段，判断客户信用风险等级并给出审批建议。",
        "input": (
            f"年龄{age}岁，循环额度使用率{revolving_utilization:.2f}，"
            f"负债收入比{debt_ratio:.2f}，30-59天逾期次数{late_30_59}，"
            f"开放信贷账户数{open_credit_lines}，家属人数{dependents}。"
        ),
        "output": (
            f"该客户为{level}。判断依据是循环额度使用率为{revolving_utilization:.2f}，"
            f"负债收入比为{debt_ratio:.2f}，30-59天逾期次数为{late_30_59}。"
            f"{recommendation(level)}"
        ),
        "source_type": "public_credit",
        "task_type": "credit_scoring",
        "risk_level": level,
    }


def make_financial_text(index: int) -> dict:
    text = TEXT_SCENES[index % len(TEXT_SCENES)]
    high_keywords = ["连带责任", "短期借款", "缺少有效凭证", "连续为负", "存在差异"]
    hit_count = sum(1 for keyword in high_keywords if keyword in text)
    level = "高风险" if hit_count >= 1 and index % 3 == 0 else "中风险"

    return {
        "instruction": "请从金融文本中识别风险点，判断风险等级，并给出处理建议。",
        "input": text,
        "output": (
            f"该文本反映的风险等级为{level}。风险点包括：{text}"
            f"建议补充核验原始材料、合同条款和资金流向，必要时提交人工复核。"
        ),
        "source_type": "financial_text",
        "task_type": "financial_text_risk_extraction",
        "risk_level": level,
    }


def build_dataset(total: int) -> list[dict]:
    counts = {
        "rule_generated": int(total * 0.70),
        "public_credit": int(total * 0.20),
        "financial_text": total - int(total * 0.70) - int(total * 0.20),
    }
    rows = []
    for index in range(counts["rule_generated"]):
        rows.append(make_rule_generated(index))
    for index in range(counts["public_credit"]):
        rows.append(make_public_credit(index))
    for index in range(counts["financial_text"]):
        rows.append(make_financial_text(index))
    RNG.shuffle(rows)
    return rows


def write_json(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(rows, f, ensure_ascii=False, indent=2)
        f.write("\n")


def main() -> None:
    base_dir = Path(__file__).resolve().parents[1] / "datasets"
    write_json(base_dir / "train.json", build_dataset(200))
    write_json(base_dir / "eval.json", build_dataset(40))


if __name__ == "__main__":
    main()

const form = document.querySelector("#riskForm");
const submitBtn = document.querySelector("#submitBtn");
const statusBadge = document.querySelector("#statusBadge");
const riskLevel = document.querySelector("#riskLevel");
const riskCard = document.querySelector(".risk-card");
const reasons = document.querySelector("#reasons");
const suggestion = document.querySelector("#suggestion");
const rawText = document.querySelector("#rawText");

function setStatus(text, state) {
  statusBadge.textContent = text;
  statusBadge.className = `badge ${state}`;
}

function setRiskStyle(level) {
  riskCard.classList.remove("high", "medium", "low");
  if (level.includes("高")) riskCard.classList.add("high");
  if (level.includes("中")) riskCard.classList.add("medium");
  if (level.includes("低")) riskCard.classList.add("low");
}

function readPayload() {
  const data = new FormData(form);
  return {
    age: Number(data.get("age")),
    monthly_income: Number(data.get("monthly_income")),
    debt_ratio: Number(data.get("debt_ratio")),
    overdue_count: Number(data.get("overdue_count")),
    income_stability: data.get("income_stability"),
    transaction_feature: data.get("transaction_feature"),
  };
}

function renderResult(data) {
  riskLevel.textContent = data.risk_level;
  setRiskStyle(data.risk_level);
  reasons.replaceChildren();
  data.reasons.forEach((item) => {
    const li = document.createElement("li");
    li.textContent = item;
    reasons.appendChild(li);
  });
  suggestion.textContent = data.suggestion;
  rawText.textContent = data.raw_text;
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  submitBtn.disabled = true;
  setStatus("分析中", "loading");

  try {
    const response = await fetch("/api/risk/analyze", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(readPayload()),
    });

    if (!response.ok) {
      const text = await response.text();
      throw new Error(text || "请求失败");
    }

    const data = await response.json();
    renderResult(data);
    setStatus("已完成", "done");
  } catch (error) {
    riskLevel.textContent = "调用失败";
    setRiskStyle("");
    reasons.replaceChildren();
    suggestion.textContent = "请确认 LLaMA-Factory API 已启动，并检查后端控制台错误。";
    rawText.textContent = error.message;
    setStatus("错误", "error");
  } finally {
    submitBtn.disabled = false;
  }
});

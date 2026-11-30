
import os
import json
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langsmith import Client, traceable, evaluate
import re

ROOT = Path(__file__).resolve().parents[2]
load_dotenv(ROOT / ".env")

os.environ["LANGSMITH_TRACING"] = "true"


client = Client()

data = pd.read_csv(
    ROOT / "round1/data/processed/procurement_analysis.csv"
)

workflow = json.loads(
    (ROOT / "round1/n8n/workflow.json").read_text(encoding="utf-8")
)

prompt_template = next(
    node["parameters"]["text"]
    for node in workflow["nodes"]
    if node["name"] == "Procurement Risk Analysis"
)

model = ChatOpenAI(model="gpt-4o-mini")

request = (
    "Analyse delivery delays, stockout risks and supplier "
    "performance, and recommend appropriate procurement actions."
)

@traceable(name="Procurement Risk Analysis")
def analyse_order(po_id):
    row = data.loc[data["purchase_order_id"] == po_id].iloc[0]
    record = row.to_json()

    prompt = prompt_template.lstrip("=").replace(
        "{{ JSON.stringify($json) }}", record
    ).replace(
        """{{ $('Procurement Exception & Supplier Risk Assistant').first().json["Analysis Request"] }}""",
        request
    )

    if "{{" in prompt:
        raise ValueError("Unresolved n8n prompt expression")

    response = model.invoke(prompt)

    return {
        "purchase_order_id": po_id,
        "report": response.content,
        "token_usage": response.usage_metadata
    }


def evaluation_target(inputs):
    return analyse_order(int(inputs["po_id"]))


def severity_accuracy(outputs, reference_outputs):
    report = outputs["report"]
    report = report.replace("*", "").replace("#", "")

    expected = reference_outputs["severity"].lower()

    match = re.search(
        r"Purchase Order Exception Severity\s*:?\s*"
        r"(?:-?\s*Severity(?: Level)?\s*:\s*)?"
        r"(Low|Medium|High)\b",
        report,
        re.IGNORECASE
    )

    actual = match.group(1).lower() if match else None

    return {
        "key": "severity_accuracy",
        "score": int(actual == expected),
        "comment": f"Expected: {expected}; Extracted: {actual}"
    }



results = evaluate(
    evaluation_target,
    data="Procurement Risk Unseen Evaluation",
    evaluators=[severity_accuracy],
    experiment_prefix="procurement-poc-unseen",
    max_concurrency=1,
    client=client
)

client.flush()
print("\nLangSmith unseen evaluation completed.")

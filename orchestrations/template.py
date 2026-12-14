import re
from pathlib import Path

TEMPLATE = Path("council_request_template.md").read_text()

def build_request(**fields) -> str:
    return re.sub(
        r"\{\{(\w+)\}\}",
        lambda m: str(fields.get(m.group(1).lower(), "Not provided")),
        TEMPLATE,
    )

task = build_request(
    request_id="PR-2026-042",
    project_title="Permit Application Triage Assistant",
    proposed_solution="Build a custom RAG agent on Microsoft Foundry that ...",
)

# async for event in workflow.run(task, stream=True):
#     ...
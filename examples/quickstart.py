"""PolicyForge quick start. Run from the repository root: ``python examples/quickstart.py``."""

from __future__ import annotations

from datetime import date
from pathlib import Path

from policyforge import PolicyBuilder

# The documented minimal call.
builder = PolicyBuilder()
policy = builder.generate(framework="ISO27001", policy_type="Access Control")
print(
    policy.title,
    "->",
    len(policy.requirements),
    "requirements,",
    len(policy.control_mappings),
    "ISO 27001 controls",
)

# Organization metadata, parameters and a fixed effective date for reproducible output.
builder = PolicyBuilder(
    organization={
        "name": "Brightpath Cloud (sample)",
        "approver": "Executive Risk Committee",
        "document_prefix": "BPC",
    },
    today=date(2026, 12, 1),
)
incident = builder.generate(
    framework="SOC 2",
    policy_type="Incident Response Policy",
    parameters={"sev1_response_minutes": "15"},
)
out = Path("policies-out")
incident.write(out / "incident-response.md")
incident.write(out / "incident-response.html")

# A complete policy set with a control coverage matrix.
pack = builder.generate_all("NIST CSF")
pack.write(out / "nist-csf", formats=("md", "html"))
print(f"NIST CSF coverage: {pack.coverage_ratio:.0%} across {len(pack.policies)} policies")

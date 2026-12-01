from __future__ import annotations

from datetime import date
from pathlib import Path

import pytest

from policyforge import PolicyBuilder

REPO = Path(__file__).resolve().parents[1]
FRAMEWORKS = ("soc2", "iso27001", "nist_csf", "cis", "gdpr")
POLICY_TYPES = (
    "Access Control",
    "Incident Response",
    "Vendor Management",
    "Remote Access",
    "Business Continuity",
    "Security Awareness",
)


@pytest.fixture
def builder() -> PolicyBuilder:
    return PolicyBuilder(
        organization={"name": "Brightpath Cloud (sample)", "document_prefix": "BPC"},
        today=date(2026, 12, 1),
    )


@pytest.fixture
def custom_dir() -> Path:
    return REPO / "examples" / "custom-templates"

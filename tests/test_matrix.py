"""Every built-in policy type renders for every framework with complete, well-formed content."""

from __future__ import annotations

import pytest

from policyforge import PolicyBuilder
from policyforge.templates import PLACEHOLDER

from .conftest import FRAMEWORKS, POLICY_TYPES


@pytest.mark.parametrize("framework", FRAMEWORKS)
@pytest.mark.parametrize("policy_type", POLICY_TYPES)
def test_policy_matrix(builder: PolicyBuilder, framework: str, policy_type: str) -> None:
    policy = builder.generate(framework=framework, policy_type=policy_type)
    assert policy.title == f"{policy_type} Policy"
    assert policy.purpose and policy.scope and policy.exceptions and policy.enforcement
    assert len(policy.roles) >= 3
    assert len(policy.requirements) >= 8
    assert policy.control_mappings, "every policy maps to at least one control"
    assert not policy.uncovered_controls, f"expected controls missing: {policy.uncovered_controls}"
    assert policy.review_cadence_months >= 1 and policy.review_triggers
    md = policy.to_markdown()
    for heading in (
        "## 1. Purpose",
        "## 2. Scope",
        "## 3. Roles",
        "## 4. Policy requirements",
        "## 5. Framework alignment",
        "## 6. Exceptions",
        "## 8. Review",
    ):
        assert heading in md
    assert "not legal advice" in md
    assert not PLACEHOLDER.search(md), "unrendered placeholder"
    assert "Brightpath Cloud (sample)" in md


# GDPR maps only the requirements that have a personal-data dimension, so it is excluded here.
@pytest.mark.parametrize("framework", [f for f in FRAMEWORKS if f != "gdpr"])
def test_every_requirement_maps_for_security_frameworks(
    builder: PolicyBuilder, framework: str
) -> None:
    for policy_type in POLICY_TYPES:
        policy = builder.generate(framework, policy_type)
        unmapped = [r.id for r in policy.requirements if not r.controls]
        assert not unmapped, f"{policy.title}/{framework}: {unmapped}"


@pytest.mark.parametrize("framework", FRAMEWORKS)
def test_policy_pack_full_coverage(builder: PolicyBuilder, framework: str) -> None:
    pack = builder.generate_all(framework)
    assert len(pack.policies) == 6
    assert pack.coverage_ratio == 1.0
    assert all(row.covered for row in pack.coverage)

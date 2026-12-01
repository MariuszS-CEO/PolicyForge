from __future__ import annotations

from datetime import date

import pytest

from policyforge import (
    Organization,
    ParameterError,
    Policy,
    PolicyBuilder,
    UnknownFrameworkError,
    UnknownPolicyTypeError,
    __version__,
)


def test_documented_example_runs_exactly() -> None:
    builder = PolicyBuilder()
    policy = builder.generate(framework="ISO27001", policy_type="Access Control")
    assert isinstance(policy, Policy)
    assert policy.title == "Access Control Policy"
    assert policy.framework.key == "iso27001"
    assert policy.organization.name == "Your Organization"
    assert policy.requirements
    assert "A.5.15" in policy.control_ids


@pytest.mark.parametrize(
    "alias", ["ISO27001", "iso27001", "ISO 27001", "iso-27001", "ISO/IEC 27001:2022"]
)
def test_framework_aliases(alias: str) -> None:
    assert PolicyBuilder().generate(alias, "Access Control").framework.key == "iso27001"


@pytest.mark.parametrize(
    ("alias", "key"),
    [
        ("SOC 2", "soc2"),
        ("soc2", "soc2"),
        ("NIST CSF", "nist_csf"),
        ("csf 2.0", "nist_csf"),
        ("CIS", "cis"),
        ("CIS Controls v8.1", "cis"),
        ("gdpr", "gdpr"),
        ("EU GDPR", "gdpr"),
    ],
)
def test_other_framework_aliases(alias: str, key: str) -> None:
    assert PolicyBuilder().frameworks.resolve(alias).key == key


@pytest.mark.parametrize(
    "name",
    ["Access Control", "Access Control Policy", "access-control", "access_control", "AC", "IAM"],
)
def test_policy_type_aliases(name: str) -> None:
    assert PolicyBuilder().generate("ISO27001", name).template_id == "access-control"


def test_unknown_framework_lists_choices() -> None:
    with pytest.raises(UnknownFrameworkError, match=r"supported: .*ISO 27001"):
        PolicyBuilder().generate("PCI-DSS", "Access Control")


def test_unknown_policy_type() -> None:
    with pytest.raises(UnknownPolicyTypeError, match="available"):
        PolicyBuilder().generate("ISO27001", "Clean Desk")


def test_organization_metadata(builder: PolicyBuilder) -> None:
    policy = builder.generate(
        "SOC 2",
        "Vendor Management",
        owner="Head of GRC",
        approver="Audit Committee",
        effective_date="2027-01-15",
        policy_version="2.1",
        review_cadence_months=6,
    )
    assert policy.organization.name == "Brightpath Cloud (sample)"
    assert policy.organization.owner == "Head of GRC"
    assert policy.document_id == "BPC-POL-VM"
    assert policy.effective_date == date(2027, 1, 15)
    assert policy.next_review == date(2027, 7, 15)
    assert policy.policy_version == "2.1"
    assert "Audit Committee" in policy.to_markdown()


def test_organization_coercion() -> None:
    assert Organization.coerce("Acme Example").prefix == "AE"
    assert Organization.coerce({"name": "X", "document_prefix": "xy"}).prefix == "XY"
    with pytest.raises(TypeError):
        Organization.coerce({"nme": "typo"})


def test_review_date_clamps_month_end() -> None:
    policy = PolicyBuilder().generate(
        "GDPR", "BCP", effective_date=date(2026, 8, 31), review_cadence_months=6
    )
    assert policy.next_review == date(2027, 2, 28)


def test_parameters_are_applied(builder: PolicyBuilder) -> None:
    policy = builder.generate(
        "ISO27001", "Access Control", parameters={"deprovision_sla": "4 hours"}
    )
    assert "within 4 hours of the departure" in policy.to_markdown()
    assert policy.parameters["deprovision_sla"] == "4 hours"


def test_builder_default_parameters_only_apply_where_declared() -> None:
    b = PolicyBuilder(parameters={"tier1_rto": "1 hour"})
    assert "RTO of 1 hour" in b.generate("ISO27001", "Business Continuity").to_markdown()
    b.generate("ISO27001", "Access Control")  # does not declare tier1_rto: silently ignored


def test_unknown_parameter_rejected(builder: PolicyBuilder) -> None:
    with pytest.raises(ParameterError, match="no parameter 'mfa'"):
        builder.generate("ISO27001", "Access Control", parameters={"mfa": "yes"})


@pytest.mark.parametrize("bad", [{"deprovision_sla": "  "}])
def test_empty_parameter_rejected(builder: PolicyBuilder, bad: dict[str, str]) -> None:
    with pytest.raises(ParameterError):
        builder.generate("ISO27001", "Access Control", parameters=bad)


def test_bad_inputs(builder: PolicyBuilder) -> None:
    with pytest.raises(ParameterError):
        builder.generate("ISO27001", "Access Control", effective_date="01/12/2026")
    with pytest.raises(ParameterError):
        builder.generate("ISO27001", "Access Control", review_cadence_months=-1)


def test_generation_is_deterministic(builder: PolicyBuilder) -> None:
    a = builder.generate("NIST CSF", "Incident Response").to_markdown()
    b = builder.generate("NIST CSF", "Incident Response").to_markdown()
    assert a == b


def test_to_dict_round_trips_json(builder: PolicyBuilder) -> None:
    import json

    data = json.loads(builder.generate("CIS", "Remote Access").to_json())
    assert data["framework"]["key"] == "cis"
    assert data["effective_date"] == "2026-12-01"
    assert data["sections"][0]["requirements"][0]["controls"]


def test_gdpr_only_requirements_are_conditional(builder: PolicyBuilder) -> None:
    gdpr = builder.generate("GDPR", "Incident Response")
    iso = builder.generate("ISO27001", "Incident Response")
    assert "72 hours" in gdpr.to_markdown()
    assert "IR-5.3" in {r.id for r in gdpr.requirements}
    assert "IR-5.3" not in {r.id for r in iso.requirements}


def test_list_helpers() -> None:
    b = PolicyBuilder()
    assert b.list_frameworks() == ["CIS Controls", "GDPR", "ISO 27001", "NIST CSF", "SOC 2"]
    assert len(b.list_policy_types()) == 6


def test_custom_template_dir(custom_dir) -> None:  # type: ignore[no-untyped-def]
    b = PolicyBuilder(template_dirs=[custom_dir])
    policy = b.generate("SOC 2", "AUP")
    assert policy.title == "Acceptable Use Policy"
    assert "limited personal use" in policy.to_markdown()


def test_version_is_exposed() -> None:
    assert __version__.count(".") == 2

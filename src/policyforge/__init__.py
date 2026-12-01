"""PolicyForge: framework-mapped security and compliance policy templates.

Quick start::

    from policyforge import PolicyBuilder

    builder = PolicyBuilder()
    policy = builder.generate(framework="ISO27001", policy_type="Access Control")
    policy.write("access-control.md")

Generated documents are templates. They are not legal advice, not a certification and not a
substitute for qualified counsel or an auditor.
"""

from __future__ import annotations

from .builder import PolicyBuilder
from .errors import (
    ParameterError,
    PolicyForgeError,
    RendererUnavailableError,
    TemplateError,
    UnknownFrameworkError,
    UnknownPolicyTypeError,
)
from .models import (
    ControlMapping,
    ControlRef,
    Organization,
    Policy,
    PolicyPack,
    Requirement,
    Section,
)

__version__ = "1.0.0"

__all__ = [
    "ControlMapping",
    "ControlRef",
    "Organization",
    "ParameterError",
    "Policy",
    "PolicyBuilder",
    "PolicyForgeError",
    "PolicyPack",
    "RendererUnavailableError",
    "Requirement",
    "Section",
    "TemplateError",
    "UnknownFrameworkError",
    "UnknownPolicyTypeError",
    "__version__",
]

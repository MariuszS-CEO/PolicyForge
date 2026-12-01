"""Exception hierarchy for PolicyForge.

Every error raised on purpose by the library derives from :class:`PolicyForgeError`, so callers can
catch one type at an integration boundary.
"""

from __future__ import annotations


class PolicyForgeError(Exception):
    """Base class for all PolicyForge errors."""


class UnknownFrameworkError(PolicyForgeError, ValueError):
    """Raised when a framework name or alias is not recognised."""


class UnknownPolicyTypeError(PolicyForgeError, ValueError):
    """Raised when a policy type name or alias is not recognised."""


class TemplateError(PolicyForgeError):
    """Raised when a template file is malformed or cannot be rendered."""


class ParameterError(PolicyForgeError, ValueError):
    """Raised when caller-supplied template parameters are invalid."""


class RendererUnavailableError(PolicyForgeError, RuntimeError):
    """Raised when an optional output format is requested but its extra is not installed."""

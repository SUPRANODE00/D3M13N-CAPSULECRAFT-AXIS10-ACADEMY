"""AXIS-10 reference package. Creator: Erik Ivan Rivera, DBA D3M13N CAPSULECRAFT.

Simulated training code only. external_actions_enabled is always False.
"""
from .core import EvidenceLedger, RightsGuard, validate_telemetry, PROHIBITED_OBJECTIVES

__version__ = "0.1.0"
__all__ = ["EvidenceLedger", "RightsGuard", "validate_telemetry", "PROHIBITED_OBJECTIVES", "__version__"]

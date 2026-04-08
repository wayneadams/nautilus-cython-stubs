# -------------------------------------------------------------------------------------------------
#  Auto-generated stub for nautilus_trader.serialization.base
#  Do not edit manually — regenerate with: python scripts/generate_stubs.py
# -------------------------------------------------------------------------------------------------

from __future__ import annotations

from typing import Any

class Serializer:
    """
    The base class for all serializers.

    Warnings
    --------
    This class should not be used directly, but through a concrete subclass.
    """
    def __init__(self) -> None: ...
    def serialize(self, obj: Any) -> bytes:
        """Abstract method (implement in subclass)."""
    def deserialize(self, obj_bytes: bytes) -> Any:
        """Abstract method (implement in subclass)."""

# -------------------------------------------------------------------------------------------------
#  Auto-generated stub for nautilus_trader.backtest.models.latency
#  Do not edit manually — regenerate with: python scripts/generate_stubs.py
# -------------------------------------------------------------------------------------------------

from __future__ import annotations

from typing import Any

class LatencyModel:
    """
    Provides a latency model for simulated exchange message I/O.

    Parameters
    ----------
    base_latency_nanos : int, default 1_000_000_000
    The base latency (nanoseconds) for the model.
    insert_latency_nanos : int, default 0
    The order insert latency (nanoseconds) for the model.
    update_latency_nanos : int, default 0
    The order update latency (nanoseconds) for the model.
    cancel_latency_nanos : int, default 0
    The order cancel latency (nanoseconds) for the model.
    config : FillModelConfig, optional
    The configuration for the model.

    Raises
    ------
    ValueError
    If `base_latency_nanos` is negative (< 0).
    ValueError
    If `insert_latency_nanos` is negative (< 0).
    ValueError
    If `update_latency_nanos` is negative (< 0).
    ValueError
    If `cancel_latency_nanos` is negative (< 0).
    """
    def __init__(self, base_latency_nanos: int = ..., insert_latency_nanos: int = 0, update_latency_nanos: int = 0, cancel_latency_nanos: int = 0, config: Any = None) -> None: ...
    @property
    def base_latency_nanos(self) -> int:
        """The default latency to the exchange."""
    @property
    def insert_latency_nanos(self) -> int:
        """The latency (nanoseconds) for order insert messages to reach the exchange."""
    @property
    def update_latency_nanos(self) -> int:
        """The latency (nanoseconds) for order update messages to reach the exchange."""
    @property
    def cancel_latency_nanos(self) -> int:
        """The latency (nanoseconds) for order cancel messages to reach the exchange."""

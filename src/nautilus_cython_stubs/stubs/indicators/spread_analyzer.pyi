# -------------------------------------------------------------------------------------------------
#  Auto-generated stub for nautilus_trader.indicators.spread_analyzer
#  Do not edit manually — regenerate with: python scripts/generate_stubs.py
# -------------------------------------------------------------------------------------------------

from __future__ import annotations

from typing import Any

from nautilus_trader.indicators.base import Indicator
from nautilus_trader.model.identifiers import InstrumentId

class SpreadAnalyzer(Indicator):
    """
    Provides various spread analysis metrics.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the tick updates.
    capacity : int
    The max length for the internal `QuoteTick` deque (determines averages).

    Raises
    ------
    ValueError
    If `capacity` is not positive (> 0).
    """
    def __init__(self, instrument_id: InstrumentId, capacity: int) -> None: ...
    @property
    def instrument_id(self) -> InstrumentId:
        """The indicators instrument ID."""
    @property
    def capacity(self) -> int:
        """The indicators spread capacity."""
    @property
    def current(self) -> float:
        """The current spread."""
    @property
    def average(self) -> float:
        """The current average spread."""

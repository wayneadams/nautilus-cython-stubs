# -------------------------------------------------------------------------------------------------
#  Auto-generated stub for nautilus_trader.risk.sizing
#  Do not edit manually — regenerate with: python scripts/generate_stubs.py
# -------------------------------------------------------------------------------------------------

from __future__ import annotations

from typing import Any

from nautilus_trader.model.instruments.base import Instrument
from nautilus_trader.model.objects import Money
from nautilus_trader.model.objects import Price
from nautilus_trader.model.objects import Quantity

class PositionSizer:
    """
    The base class for all position sizers.

    Parameters
    ----------
    instrument : Instrument
    The instrument for position sizing.

    Warnings
    --------
    This class should not be used directly, but through a concrete subclass.
    """
    def __init__(self, instrument: Instrument) -> None: ...
    @property
    def instrument(self) -> Instrument:
        """The instrument for position sizing."""
    def update_instrument(self, instrument: Instrument) -> None:
        """
        Update the internal instrument with the given instrument.

        Parameters
        ----------
        instrument : Instrument
        The instrument for the update.

        Raises
        ------
        ValueError
        If `instrument` does not equal the currently held instrument.
        """
    def calculate(self, entry: Price, stop_loss: Price, equity: Money, risk: Any, commission_rate: Any = ..., exchange_rate: Any = ..., hard_limit: Any = ..., unit_batch_size: Any = ..., units: int = ...) -> Quantity:
        """Abstract method (implement in subclass)."""

class FixedRiskSizer(PositionSizer):
    """
    Provides position sizing calculations based on a given risk.

    Parameters
    ----------
    instrument : Instrument
    The instrument for position sizing.
    """
    def __init__(self, instrument: Instrument) -> None: ...

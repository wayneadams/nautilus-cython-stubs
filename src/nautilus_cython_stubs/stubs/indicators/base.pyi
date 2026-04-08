# -------------------------------------------------------------------------------------------------
#  Auto-generated stub for nautilus_trader.indicators.base
#  Do not edit manually — regenerate with: python scripts/generate_stubs.py
# -------------------------------------------------------------------------------------------------

from __future__ import annotations


from nautilus_trader.model.data import Bar
from nautilus_trader.model.data import QuoteTick
from nautilus_trader.model.data import TradeTick

class Indicator:
    """
    The base class for all indicators.

    Parameters
    ----------
    params : list
    The initialization parameters for the indicator.

    Warnings
    --------
    This class should not be used directly, but through a concrete subclass.
    """
    def __init__(self, params: list) -> None: ...
    def __repr__(self) -> str: ...
    @property
    def name(self) -> str:
        """The name of the indicator."""
    @property
    def has_inputs(self) -> bool:
        """If the indicator has received inputs."""
    @property
    def initialized(self) -> bool:
        """If the indicator is warmed up and initialized."""
    def handle_quote_tick(self, tick: QuoteTick) -> None:
        """Abstract method (implement in subclass)."""
    def handle_trade_tick(self, tick: TradeTick) -> None:
        """Abstract method (implement in subclass)."""
    def handle_bar(self, bar: Bar) -> None:
        """Abstract method (implement in subclass)."""
    def reset(self) -> None:
        """
        Reset the indicator.

        All stateful fields are reset to their initial value.
        """

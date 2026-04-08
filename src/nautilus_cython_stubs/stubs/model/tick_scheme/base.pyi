# -------------------------------------------------------------------------------------------------
#  Auto-generated stub for nautilus_trader.model.tick_scheme.base
#  Do not edit manually — regenerate with: python scripts/generate_stubs.py
# -------------------------------------------------------------------------------------------------

from __future__ import annotations


from nautilus_trader.model.objects import Price

TICK_SCHEMES: dict[str, TickScheme]

def round_down(value: float, base: float) -> float: ...
def round_up(value: float, base: float) -> float: ...
def register_tick_scheme(tick_scheme: TickScheme) -> None: ...
def get_tick_scheme(name: str) -> TickScheme: ...

class TickScheme:
    """
    Represents an instrument tick scheme.

    Maps the valid prices available for an instrument.

    Parameters
    ----------
    name : str
    The name of the tick scheme.
    min_tick : Price
    The minimum possible tick `Price`.
    max_tick: Price
    The maximum possible tick `Price`.

    Raises
    ------
    ValueError
    If `name` is not a valid string.
    """
    def __init__(self, name: str, min_tick: Price, max_tick: Price) -> None: ...
    @property
    def name(self) -> str:
        """The name of the scheme."""
    @property
    def min_price(self) -> Price:
        """The minimum valid price for the scheme."""
    @property
    def max_price(self) -> Price:
        """The maximum valid price for the scheme."""
    def next_ask_price(self, value: float, n: int = ...) -> Price:
        """
        Return the price `n` ask ticks away from value.

        If a given price is between two ticks, n=0 will find the nearest ask tick (inclusive).

        Parameters
        ----------
        value : double
        The reference value.
        n : int, default 0
        The number of ticks to move.

        Returns
        -------
        Price
        """
    def next_bid_price(self, value: float, n: int = ...) -> Price:
        """
        Return the price `n` bid ticks away from value.

        If a given price is between two ticks, n=0 will find the nearest bid tick (inclusive).

        Parameters
        ----------
        value : double
        The reference value.
        n : int, default 0
        The number of ticks to move.

        Returns
        -------
        Price
        """

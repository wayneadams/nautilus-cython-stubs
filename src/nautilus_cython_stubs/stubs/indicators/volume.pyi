# -------------------------------------------------------------------------------------------------
#  Auto-generated stub for nautilus_trader.indicators.volume
#  Do not edit manually — regenerate with: python scripts/generate_stubs.py
# -------------------------------------------------------------------------------------------------

from __future__ import annotations

from typing import Any
from datetime import datetime

from nautilus_trader.indicators.averages import MovingAverage
from nautilus_trader.indicators.base import Indicator
from nautilus_trader.indicators.averages import MovingAverageType

class OnBalanceVolume(Indicator):
    """
    An indicator which calculates the momentum of relative positive or negative
    volume.

    Parameters
    ----------
    period : int
    The period for the indicator, zero indicates no window (>= 0).

    Raises
    ------
    ValueError
    If `period` is negative (< 0).
    """
    def __init__(self, period: int = 0) -> None: ...
    @property
    def period(self) -> int: ...
    @property
    def value(self) -> float: ...
    def update_raw(self, open: float, close: float, volume: float) -> None:
        """
        Update the indicator with the given raw values.

        Parameters
        ----------
        open : double
        The high price.
        close : double
        The low price.
        volume : double
        The close price.
        """

class VolumeWeightedAveragePrice(Indicator):
    """An indicator which calculates the volume weighted average price for the day."""
    def __init__(self) -> None: ...
    @property
    def value(self) -> float: ...
    def update_raw(self, price: float, volume: float, timestamp: datetime) -> None:
        """
        Update the indicator with the given raw values.

        Parameters
        ----------
        price : double
        The update price.
        volume : double
        The update volume.
        timestamp : datetime
        The current timestamp.
        """

class KlingerVolumeOscillator(Indicator):
    """
    This indicator was developed by Stephen J. Klinger. It is designed to predict
    price reversals in a market by comparing volume to price.

    Parameters
    ----------
    fast_period : int
    The period for the fast moving average (> 0).
    slow_period : int
    The period for the slow moving average (> 0 & > fast_sma).
    signal_period : int
    The period for the moving average difference's moving average (> 0).
    ma_type : MovingAverageType
    The moving average type for the calculations.
    """
    def __init__(self, fast_period: int, slow_period: int, signal_period: int, ma_type: MovingAverageType = ...) -> None: ...
    @property
    def fast_period(self) -> int: ...
    @property
    def slow_period(self) -> int: ...
    @property
    def signal_period(self) -> int: ...
    @property
    def value(self) -> float: ...
    def update_raw(self, high: float, low: float, close: float, volume: float) -> None:
        """
        Update the indicator with the given raw values.

        Parameters
        ----------
        high : double
        The high price.
        low : double
        The low price.
        close : double
        The close price.
        volume : double
        The volume.
        """

class Pressure(Indicator):
    """
    An indicator which calculates the relative volume (multiple of average volume)
    to move the market across a relative range (multiple of ATR).

    Parameters
    ----------
    period : int
    The period for the indicator (> 0).
    ma_type : MovingAverageType
    The moving average type for the calculations.
    atr_floor : double
    The ATR floor (minimum) output value for the indicator (>= 0.).

    Raises
    ------
    ValueError
    If `period` is not positive (> 0).
    ValueError
    If `atr_floor` is negative (< 0).
    """
    def __init__(self, period: int, ma_type: MovingAverageType = ..., atr_floor: float = 0) -> None: ...
    @property
    def period(self) -> int: ...
    @property
    def value(self) -> float: ...
    @property
    def value_cumulative(self) -> float: ...
    def update_raw(self, high: float, low: float, close: float, volume: float) -> None:
        """
        Update the indicator with the given raw values.

        Parameters
        ----------
        high : double
        The high price.
        low : double
        The low price.
        close : double
        The close price.
        volume : double
        The volume.
        """

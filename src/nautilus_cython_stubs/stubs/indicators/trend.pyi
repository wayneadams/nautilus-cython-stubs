# -------------------------------------------------------------------------------------------------
#  Auto-generated stub for nautilus_trader.indicators.trend
#  Do not edit manually — regenerate with: python scripts/generate_stubs.py
# -------------------------------------------------------------------------------------------------

from __future__ import annotations

from typing import Any
from datetime import datetime

from nautilus_trader.indicators.averages import MovingAverage
from nautilus_trader.indicators.base import Indicator
from nautilus_trader.indicators.volatility import AverageTrueRange
from nautilus_trader.model.data import Bar
from nautilus_trader.indicators.averages import MovingAverageType
from nautilus_trader.model.enums import PriceType

class ArcherMovingAveragesTrends(Indicator):
    """
    Archer Moving Averages Trends indicator.

    Parameters
    ----------
    fast_period : int
    The period for the fast moving average (> 0).
    slow_period : int
    The period for the slow moving average (> 0 & > fast_sma).
    signal_period : int
    The period for lookback price array (> 0).
    ma_type : MovingAverageType
    The moving average type for the calculations.

    References
    ----------
    https://github.com/twopirllc/pandas-ta/blob/bc3b292bf1cc1d5f2aba50bb750a75209d655b37/pandas_ta/trend/amat.py
    """
    def __init__(self, fast_period: int, slow_period: int, signal_period: int, ma_type: MovingAverageType = ...) -> None: ...
    @property
    def fast_period(self) -> int: ...
    @property
    def slow_period(self) -> int: ...
    @property
    def signal_period(self) -> int: ...
    @property
    def long_run(self) -> long: ...
    @property
    def short_run(self) -> long: ...
    def update_raw(self, value: float) -> None:
        """
        Update the indicator with the given close price value.

        Parameters
        ----------
        close : double
        The close price.
        """

class AroonOscillator(Indicator):
    """
    The Aroon (AR) indicator developed by Tushar Chande attempts to
    determine whether an instrument is trending, and how strong the trend is.
    AroonUp and AroonDown lines make up the indicator with their formulas below.

    Parameters
    ----------
    period : int
    The rolling window period for the indicator (> 0).
    """
    def __init__(self, period: int) -> None: ...
    @property
    def period(self) -> int:
        """The window period."""
    @property
    def value(self) -> float:
        """The current value."""
    @property
    def aroon_up(self) -> float:
        """The current aroon up value."""
    @property
    def aroon_down(self) -> float:
        """The current aroon down value."""
    def update_raw(self, high: float, low: float) -> None:
        """
        Update the indicator with the given raw values.

        Parameters
        ----------
        high : double
        The high price.
        low : double
        The low price.
        """

class DirectionalMovement(Indicator):
    """
    Two oscillators that capture positive and negative trend movement.

    Parameters
    ----------
    period : int
    The rolling window period for the indicator (> 0).
    ma_type : MovingAverageType
    The moving average type for the indicator (cannot be None).
    """
    def __init__(self, period: int, ma_type: MovingAverageType = ...) -> None: ...
    @property
    def period(self) -> int: ...
    @property
    def value(self) -> float: ...
    @property
    def pos(self) -> float: ...
    @property
    def neg(self) -> float: ...
    def update_raw(self, high: float, low: float) -> None:
        """
        Update the indicator with the given raw values.

        Parameters
        ----------
        high : double
        The high price.
        low : double
        The low price.
        """

class MovingAverageConvergenceDivergence(Indicator):
    """
    An indicator which calculates the difference between two moving averages.
    Different moving average types can be selected for the inner calculation.

    Parameters
    ----------
    fast_period : int
    The period for the fast moving average (> 0).
    slow_period : int
    The period for the slow moving average (> 0 & > fast_sma).
    ma_type : MovingAverageType
    The moving average type for the calculations.
    price_type : PriceType
    The specified price type for extracting values from quotes.

    Raises
    ------
    ValueError
    If `fast_period` is not positive (> 0).
    ValueError
    If `slow_period` is not positive (> 0).
    ValueError
    If `fast_period` is not < `slow_period`.
    """
    def __init__(self, fast_period: int, slow_period: int, ma_type: MovingAverageType = ..., price_type: PriceType = ...) -> None: ...
    @property
    def fast_period(self) -> int: ...
    @property
    def slow_period(self) -> int: ...
    @property
    def value(self) -> float: ...
    def update_raw(self, value: float) -> None:
        """
        Update the indicator with the given close price.

        Parameters
        ----------
        close : double
        The close price.
        """

class IchimokuCloud(Indicator):
    """
    Ichimoku Cloud (Kinko Hyo) with five components.

    - Tenkan-sen (Conversion Line): (tenkan_period high + tenkan_period low) / 2.
    - Kijun-sen (Base Line): (kijun_period high + kijun_period low) / 2.
    - Senkou Span A (Leading Span A): (Tenkan + Kijun) / 2, displaced forward by displacement.
    - Senkou Span B (Leading Span B): (senkou_period high + senkou_period low) / 2, displaced forward by displacement.
    - Chikou Span (Lagging Span): Close displaced backward by displacement.

    The indicator becomes ``initialized`` after ``senkou_period`` bars,
    at which point tenkan_sen, kijun_sen are valid. The displaced outputs
    (senkou_span_a, senkou_span_b, chikou_span) require an additional
    ``displacement`` bars before they become non-zero.

    Parameters
    ----------
    tenkan_period : int
    Period for Tenkan-sen (default 9).
    kijun_period : int
    Period for Kijun-sen (default 26).
    senkou_period : int
    Period for Senkou Span B (default 52).
    displacement : int
    Displacement for leading/lagging spans (default 26).

    Raises
    ------
    ValueError
    If any period or displacement is not positive.
    ValueError
    If senkou_period is not >= kijun_period or kijun_period is not >= tenkan_period.
    """
    def __init__(self, tenkan_period: int = 9, kijun_period: int = 26, senkou_period: int = 52, displacement: int = 26) -> None: ...
    @property
    def tenkan_period(self) -> int: ...
    @property
    def kijun_period(self) -> int: ...
    @property
    def senkou_period(self) -> int: ...
    @property
    def displacement(self) -> int: ...
    @property
    def tenkan_sen(self) -> float: ...
    @property
    def kijun_sen(self) -> float: ...
    @property
    def senkou_span_a(self) -> float: ...
    @property
    def senkou_span_b(self) -> float: ...
    @property
    def chikou_span(self) -> float: ...
    def update_raw(self, high: float, low: float, close: float) -> None: ...

class LinearRegression(Indicator):
    """
    An indicator that calculates a simple linear regression.

    Parameters
    ----------
    period : int
    The period for the indicator.

    Raises
    ------
    ValueError
    If `period` is not greater than zero.
    """
    def __init__(self, period: int = 0) -> None: ...
    @property
    def period(self) -> int: ...
    @property
    def slope(self) -> float: ...
    @property
    def intercept(self) -> float: ...
    @property
    def degree(self) -> float: ...
    @property
    def cfo(self) -> float: ...
    @property
    def R2(self) -> float: ...
    @property
    def value(self) -> float: ...
    def update_raw(self, value: float) -> None:
        """
        Update the indicator with the given raw values.

        Parameters
        ----------
        close_price : double
        The close price.
        """

class Bias(Indicator):
    """
    Rate of change between the source and a moving average.

    Parameters
    ----------
    period : int
    The rolling window period for the indicator (> 0).
    ma_type : MovingAverageType
    The moving average type for the indicator (cannot be None).
    """
    def __init__(self, period: int, ma_type: MovingAverageType = ...) -> None: ...
    @property
    def period(self) -> int: ...
    @property
    def value(self) -> float: ...
    def update_raw(self, close: float) -> None:
        """
        Update the indicator with the given raw values.

        Parameters
        ----------
        close : double
        The close price.
        """

class Swings(Indicator):
    """
    A swing indicator which calculates and stores various swing metrics.

    Parameters
    ----------
    period : int
    The rolling window period for the indicator (> 0).
    """
    def __init__(self, period: int) -> None: ...
    @property
    def period(self) -> int: ...
    @property
    def direction(self) -> int: ...
    @property
    def changed(self) -> bool: ...
    @property
    def high_datetime(self) -> datetime: ...
    @property
    def low_datetime(self) -> datetime: ...
    @property
    def high_price(self) -> float: ...
    @property
    def low_price(self) -> float: ...
    @property
    def length(self) -> float: ...
    @property
    def duration(self) -> int: ...
    @property
    def since_high(self) -> int: ...
    @property
    def since_low(self) -> int: ...
    def handle_bar(self, bar: Bar) -> None:
        """
        Update the indicator with the given bar.

        Parameters
        ----------
        bar : Bar
        The update bar.
        """
    def update_raw(self, high: float, low: float, timestamp: datetime) -> None:
        """
        Update the indicator with the given raw values.

        Parameters
        ----------
        high : double
        The high price.
        low : double
        The low price.
        timestamp : datetime
        The current timestamp.
        """

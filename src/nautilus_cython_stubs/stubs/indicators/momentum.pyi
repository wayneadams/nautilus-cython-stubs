# -------------------------------------------------------------------------------------------------
#  Auto-generated stub for nautilus_trader.indicators.momentum
#  Do not edit manually — regenerate with: python scripts/generate_stubs.py
# -------------------------------------------------------------------------------------------------

from __future__ import annotations

from typing import Any

from nautilus_trader.indicators.averages import MovingAverage
from nautilus_trader.indicators.base import Indicator
from nautilus_trader.model.data import Bar

class RelativeStrengthIndex(Indicator):
    """
    An indicator which calculates a relative strength index (RSI) across a rolling window.

    Parameters
    ----------
    ma_type : int
    The moving average type for average gain/loss.
    period : MovingAverageType
    The rolling window period for the indicator.

    Raises
    ------
    ValueError
    If `period` is not positive (> 0).
    """
    def __init__(self, period: int, ma_type: Any = None) -> None: ...
    @property
    def period(self) -> int:
        """The window period."""
    @property
    def value(self) -> float:
        """The current value."""
    def update_raw(self, value: float) -> None:
        """
        Update the indicator with the given value.

        Parameters
        ----------
        value : double
        The update value.
        """

class RateOfChange(Indicator):
    """
    An indicator which calculates the rate of change of price over a defined period.
    The return output can be simple or log.

    Parameters
    ----------
    period : int
    The period for the indicator.
    use_log : bool
    Use log returns for value calculation.

    Raises
    ------
    ValueError
    If `period` is not > 1.
    """
    def __init__(self, period: int, use_log: bool = False) -> None: ...
    @property
    def period(self) -> int:
        """The window period."""
    @property
    def value(self) -> float:
        """The current value."""
    def update_raw(self, value: float) -> None:
        """
        Update the indicator with the given price.

        Parameters
        ----------
        price : double
        The update price.
        """

class ChandeMomentumOscillator(Indicator):
    """
    Attempts to capture the momentum of an asset with overbought at 50 and
    oversold at -50.

    Parameters
    ----------
    ma_type : int
    The moving average type for average gain/loss.
    period : MovingAverageType
    The rolling window period for the indicator.
    """
    def __init__(self, period: int, ma_type: Any = None) -> None: ...
    @property
    def period(self) -> int:
        """The window period."""
    @property
    def value(self) -> float:
        """The current value."""
    def update_raw(self, close: float) -> None:
        """
        Update the indicator with the given value.

        Parameters
        ----------
        value : double
        The update value.
        """

class Stochastics(Indicator):
    """
    An oscillator which can indicate when an asset may be over bought or over
    sold.

    Parameters
    ----------
    period_k : int
    The period for the K line (highest high / lowest low lookback).
    period_d : int
    The period for the D line (smoothing period).
    slowing : int, optional
    The slowing period for %K smoothing (1 = no slowing, > 1 = MA smoothed).
    Default is 1 for backward compatibility.
    ma_type : MovingAverageType, optional
    The MA type for slowing and MA-based %D. Default is EXPONENTIAL.
    d_method : str, optional
    The %D calculation method: "ratio" (Nautilus native) or "moving_average" (cTrader-like).
    Default is "ratio" for backward compatibility.

    Raises
    ------
    ValueError
    If `period_k` is not positive (> 0).
    ValueError
    If `period_d` is not positive (> 0).
    ValueError
    If `slowing` is not positive (> 0).

    References
    ----------
    https://www.forextraders.com/forex-education/forex-indicators/stochastics-indicator-explained/
    """
    def __init__(self, period_k: int, period_d: int, slowing: int = 1, ma_type: Any = None, d_method: str = ...) -> None: ...
    @property
    def period_k(self) -> int:
        """The k period."""
    @property
    def period_d(self) -> int:
        """The d period."""
    @property
    def slowing(self) -> int:
        """The slowing period for %K smoothing."""
    @property
    def ma_type(self) -> Any:
        """The MA type for slowing and MA-based %D."""
    @property
    def d_method(self) -> str:
        """The %D calculation method ('ratio' or 'moving_average')."""
    @property
    def value_k(self) -> float:
        """The k value."""
    @property
    def value_d(self) -> float:
        """The d value."""
    def update_raw(self, high: float, low: float, close: float) -> None:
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
        """

class CommodityChannelIndex(Indicator):
    """
    Commodity Channel Index is a momentum oscillator used to primarily identify
    overbought and oversold levels relative to a mean.

    Parameters
    ----------
    period : int
    The rolling window period for the indicator (> 0).
    scalar : double
    A positive float to scale the bands
    ma_type : MovingAverageType
    The moving average type for prices.

    References
    ----------
    https://www.tradingview.com/support/solutions/43000502001-commodity-channel-index-cci/
    """
    def __init__(self, period: int, scalar: float = ..., ma_type: Any = None) -> None: ...
    @property
    def period(self) -> int: ...
    @property
    def scalar(self) -> float:
        """The positive float to scale the bands."""
    @property
    def value(self) -> float:
        """The current value."""
    def handle_bar(self, bar: Bar) -> None:
        """
        Update the indicator with the given bar.

        Parameters
        ----------
        bar : Bar
        The update bar.
        """
    def update_raw(self, high: float, low: float, close: float) -> None:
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
        """

class EfficiencyRatio(Indicator):
    """
    An indicator which calculates the efficiency ratio across a rolling window.
    The Kaufman Efficiency measures the ratio of the relative market speed in
    relation to the volatility, this could be thought of as a proxy for noise.

    Parameters
    ----------
    period : int
    The rolling window period for the indicator (>= 2).

    Raises
    ------
    ValueError
    If `period` is not >= 2.
    """
    def __init__(self, period: int) -> None: ...
    @property
    def period(self) -> int:
        """The window period."""
    @property
    def value(self) -> float:
        """The current value."""
    def update_raw(self, price: float) -> None:
        """
        Update the indicator with the given price.

        Parameters
        ----------
        price : double
        The update price.
        """

class RelativeVolatilityIndex(Indicator):
    """
    The Relative Volatility Index (RVI) was created in 1993 and revised in 1995.
    Instead of adding up price changes like RSI based on price direction, the RVI
    adds up standard deviations based on price direction.

    Parameters
    ----------
    period : int
    The rolling window period for the indicator (> 0).
    scalar : double
    A positive float to scale the bands.
    ma_type : MovingAverageType
    The moving average type for the vip and vim (cannot be None).
    """
    def __init__(self, period: int, scalar: float = ..., ma_type: Any = None) -> None: ...
    @property
    def period(self) -> int: ...
    @property
    def scalar(self) -> float: ...
    @property
    def value(self) -> float: ...
    def handle_bar(self, bar: Bar) -> None:
        """
        Update the indicator with the given bar.

        Parameters
        ----------
        bar : Bar
        The update bar.
        """
    def update_raw(self, close: float) -> None:
        """
        Update the indicator with the given raw values.

        Parameters
        ----------
        close : double
        The close price.
        """

class PsychologicalLine(Indicator):
    """
    The Psychological Line is an oscillator-type indicator that compares the
    number of the rising periods to the total number of periods. In other
    words, it is the percentage of bars that close above the previous
    bar over a given period.

    Parameters
    ----------
    period : int
    The rolling window period for the indicator (> 0).
    ma_type : MovingAverageType
    The moving average type for the indicator (cannot be None).
    """
    def __init__(self, period: int, ma_type: Any = None) -> None: ...
    @property
    def period(self) -> int: ...
    @property
    def value(self) -> float: ...
    def update_raw(self, close: float) -> None:
        """
        Update the indicator with the given raw value.

        Parameters
        ----------
        close : double
        The close price.
        """

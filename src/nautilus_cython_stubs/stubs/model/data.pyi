# -------------------------------------------------------------------------------------------------
#  Auto-generated stub for nautilus_trader.model.data
#  Do not edit manually — regenerate with: python scripts/generate_stubs.py
# -------------------------------------------------------------------------------------------------

from __future__ import annotations

import numpy as np
import pandas as pd
from nautilus_trader.core import nautilus_pyo3
from typing import Any
from enum import IntEnum
from datetime import timedelta

from nautilus_trader.core.data import Data
from nautilus_trader.model.enums import AggregationSource
from nautilus_trader.model.enums import AggressorSide
from nautilus_trader.model.enums import BookAction
from nautilus_trader.model.enums import InstrumentCloseType
from nautilus_trader.model.enums import MarketStatusAction
from nautilus_trader.model.enums import OrderSide
from nautilus_trader.model.enums import PriceType
from nautilus_trader.model.data import BarAggregation
from nautilus_trader.model.data import OrderBookDelta
from nautilus_trader.model.data import OrderBookDeltas
from nautilus_trader.model.identifiers import InstrumentId
from nautilus_trader.model.identifiers import TradeId
from nautilus_trader.model.objects import Price
from nautilus_trader.model.objects import Quantity

NULL_ORDER: ...

class BarAggregation(IntEnum):
    TICK = 1
    TICK_IMBALANCE = 2
    TICK_RUNS = 3
    VOLUME = 4
    VOLUME_IMBALANCE = 5
    VOLUME_RUNS = 6
    VALUE = 7
    VALUE_IMBALANCE = 8
    VALUE_RUNS = 9
    MILLISECOND = 10
    SECOND = 11
    MINUTE = 12
    HOUR = 13
    DAY = 14
    WEEK = 15
    MONTH = 16
    YEAR = 17
    RENKO = 18

class BarIntervalType(IntEnum):
    LEFT_OPEN = 0
    RIGHT_OPEN = 1

def capsule_to_list(capsule: Any) -> list: ...
def capsule_to_data(capsule: Any) -> Data: ...
def supported_bar_aggregations_str() -> str: ...
def bar_aggregation_not_implemented_message(aggregation: BarAggregation) -> str: ...

class DataType:
    """
    Represents a data type including metadata.

    Parameters
    ----------
    type : type
    The `Data` type of the data.
    metadata : dict
    The data types metadata.

    Raises
    ------
    ValueError
    If `type` is not either a subclass of `Data` or meets the `Data` contract.
    TypeError
    If `metadata` contains a key or value which is not hashable.

    Warnings
    --------
    This class may be used as a key in hash maps throughout the system, thus
    the key and value contents of metadata must themselves be hashable.
    """
    def __init__(self, type: type, metadata: dict = ...) -> None: ...
    def __eq__(self, other: DataType) -> bool: ...
    def __lt__(self, other: DataType) -> bool: ...
    def __le__(self, other: DataType) -> bool: ...
    def __gt__(self, other: DataType) -> bool: ...
    def __ge__(self, other: DataType) -> bool: ...
    def __hash__(self) -> int: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...
    @property
    def type(self) -> type:
        """The `Data` type of the data."""
    @property
    def metadata(self) -> dict:
        """The data types metadata."""
    @property
    def topic(self) -> str:
        """The data types topic string."""

class CustomData(Data):
    """
    Provides a wrapper for custom data which includes data type information.

    Parameters
    ----------
    data_type : DataType
    The data type.
    data : Data
    The data object to wrap.
    """
    def __init__(self, data_type: DataType, data: Data) -> None: ...
    def __repr__(self) -> str: ...
    @property
    def data_type(self) -> DataType:
        """The data type."""
    @property
    def data(self) -> Data:
        """The data."""
    @property
    def ts_event(self) -> int:
        """
        UNIX timestamp (nanoseconds) when the data event occurred.

        Returns
        -------
        int
        """
    @property
    def ts_init(self) -> int:
        """
        UNIX timestamp (nanoseconds) when the object was initialized.

        Returns
        -------
        int
        """

class BarSpecification:
    """
    Represents a bar aggregation specification that defines how market data should be
    aggregated into bars (candlesticks).

    A bar specification consists of three main components:
    - **Step**: The quantity or interval for aggregation (e.g., 5 for 5-minute bars)
    - **Aggregation**: The method/rule for aggregation (time, tick, volume, value, etc.)
    - **Price Type**: Which price to use for aggregation (BID, ASK, MID, LAST)

    Bar specifications are used to define different types of bars:

    **Time-based bars**: Aggregate data over fixed time intervals
    - Examples: 1-MINUTE-LAST, 5-MINUTE-MID, 1-HOUR-BID

    **Tick-based bars**: Aggregate data after a certain number of ticks
    - Examples: 100-TICK-LAST, 1000-TICK-MID

    **Volume-based bars**: Aggregate data after a certain volume threshold
    - Examples: 1000-VOLUME-LAST, 10000-VOLUME-MID

    **Value-based bars**: Aggregate data after a certain dollar value threshold
    - Examples: 100000-VALUE-LAST, 1000000-VALUE-MID

    **Information-based bars**: Advanced aggregation based on information flow
    - Examples: 1000-VALUE_IMBALANCE-MID, 500-VALUE_RUNS-LAST

    The specification determines:
    - What triggers bar creation (aggregation method)
    - How often bars are created (step size)
    - Which price level to use for OHLCV calculation (price type)

    Parameters
    ----------
    step : int
    The step size for bar aggregation. Must be positive.
    - For time bars: interval in time units (1=1min, 5=5min, etc.)
    - For tick bars: number of ticks per bar
    - For volume/value bars: threshold amount
    aggregation : BarAggregation
    The aggregation method (MINUTE, TICK, VOLUME, VALUE, etc.)
    price_type : PriceType
    The price type to use (BID, ASK, MID, LAST)

    Raises
    ------
    ValueError
    If step is not valid or if invalid aggregation/price_type combinations

    Notes
    -----
    **Time Bar Aggregation Steps**:

    Time-based bars have specific constraints on allowed step values to ensure
    alignment with standard market time intervals:

    - **MILLISECOND**: Steps 1-999 milliseconds (must divide evenly into 1000)
    Valid: 1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500
    - **SECOND**: Steps 1-59 seconds (must divide evenly into 60)
    Valid: 1, 2, 3, 4, 5, 6, 10, 12, 15, 20, 30
    - **MINUTE**: Steps 1-59 minutes (must divide evenly into 60)
    Valid: 1, 2, 3, 4, 5, 6, 10, 12, 15, 20, 30
    - **HOUR**: Steps 1-23 hours (must divide evenly into 24)
    Valid: 1, 2, 3, 4, 6, 8, 12
    - **DAY**: Only step=1 allowed (1 day intervals)
    - **WEEK**: Only step=1 allowed (1 week intervals)
    - **MONTH**: Steps 1-11 months (must divide evenly into 12)
    Valid: 1, 2, 3, 4, 6 (e.g., 1-month, quarterly, semi-annual)

    Invalid step values will raise ValueError during construction.

    **Composite Bars**:

    Composite bars are created by aggregating smaller time frame bars into larger
    time frame bars internally within the system.
    For example, a 5-minute composite bar can be created by aggregating five 1-minute
    bars.

    Examples
    --------
    Create time bar specifications with valid steps:

    >>> spec1 = BarSpecification(1, BarAggregation.MINUTE, PriceType.LAST)   # 1-min
    >>> spec4h = BarSpecification(4, BarAggregation.HOUR, PriceType.LAST)    # 4-hour
    >>> spec6m = BarSpecification(6, BarAggregation.MONTH, PriceType.LAST)   # semi-annual

    >>> # Invalid steps will raise ValueError
    >>> try:
    ...     invalid = BarSpecification(7, BarAggregation.MINUTE, PriceType.LAST)  # 7 doesn't divide 60
    ... except ValueError as e:
    ...     print(f"Error: {e}")

    Create composite bar setup:

    >>> # Composite 5-minute specification for internal aggregation
    >>> composite_spec = BarSpecification(5, BarAggregation.MINUTE, PriceType.LAST)
    >>> composite_bar_type = BarType(instrument_id, composite_spec, AggregationSource.INTERNAL)

    Check aggregation type and get timedelta:

    >>> spec = BarSpecification(30, BarAggregation.SECOND, PriceType.LAST)
    >>> spec.is_time_aggregated()
    True
    >>> spec.timedelta
    datetime.timedelta(seconds=30)

    >>> # Note: MONTH and YEAR aggregation doesn't support timedelta conversion
    >>> month_spec = BarSpecification(1, BarAggregation.MONTH, PriceType.LAST)
    >>> month_spec.is_time_aggregated()
    True
    >>> # month_spec.timedelta  # This would raise ValueError

    >>> # Threshold-based bars
    >>> tick_spec = BarSpecification(1000, BarAggregation.TICK, PriceType.MID)
    >>> tick_spec.is_threshold_aggregated()
    True
    >>> tick_spec.is_time_aggregated()
    False

    Parse from string representation:

    >>> spec = BarSpecification.from_str("15-MINUTE-BID")
    >>> print(f"Step: {spec.step}, Aggregation: {spec.aggregation}")
    Step: 15, Aggregation: BarAggregation.MINUTE
    """
    def __init__(self, step: int, aggregation: BarAggregation, price_type: PriceType) -> None: ...
    def __getstate__(self): ...
    def __setstate__(self, state: Any): ...
    def __eq__(self, other: BarSpecification) -> bool: ...
    def __lt__(self, other: BarSpecification) -> bool: ...
    def __le__(self, other: BarSpecification) -> bool: ...
    def __gt__(self, other: BarSpecification) -> bool: ...
    def __ge__(self, other: BarSpecification) -> bool: ...
    def __hash__(self) -> int: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...
    @property
    def step(self) -> int:
        """
        Return the step size for the specification.

        Returns
        -------
        int
        """
    @property
    def aggregation(self) -> BarAggregation:
        """
        Return the aggregation for the specification.

        Returns
        -------
        BarAggregation
        """
    @property
    def price_type(self) -> PriceType:
        """
        Return the price type for the specification.

        Returns
        -------
        PriceType
        """
    @property
    def timedelta(self) -> pd.Timedelta:
        """
        Return the timedelta for the specification.

        Returns
        -------
        pandas.Timedelta

        Raises
        ------
        ValueError
        If `aggregation` is not a time aggregation, or is``MONTH`` (which is ambiguous).
        """
    @staticmethod
    def from_str(value: str) -> BarSpecification:
        """
        Return a bar specification parsed from the given string.

        Parameters
        ----------
        value : str
        The bar specification string to parse.

        Examples
        --------
        String format example is '200-TICK-MID'.

        Returns
        -------
        BarSpecification

        Raises
        ------
        ValueError
        If `value` is not a valid string.
        """
    @staticmethod
    def from_timedelta(duration: timedelta, price_type: PriceType) -> BarSpecification:
        """
        Return a bar specification parsed from the given timedelta and price_type.

        Parameters
        ----------
        duration : timedelta
        The bar specification timedelta to parse.
        price_type : PriceType
        The bar specification price_type.

        Examples
        --------
        BarSpecification.from_timedelta(datetime.timedelta(minutes=5), PriceType.LAST).

        Returns
        -------
        BarSpecification

        Raises
        ------
        ValueError
        If `duration` is not rounded step of aggregation.
        """
    @staticmethod
    def check_time_aggregated(aggregation: BarAggregation):
        """
        Check if the given aggregation is a time-based aggregation type.

        Time-based aggregation creates bars at fixed time intervals, where each bar
        represents market data for a specific time period. These bars are emitted
        when the time interval expires, regardless of trading activity level.

        Time-based aggregation types include:
        - ``MILLISECOND``: Bars created every N milliseconds
        - ``SECOND``: Bars created every N seconds
        - ``MINUTE``: Bars created every N minutes
        - ``HOUR``: Bars created every N hours
        - ``DAY``: Bars created every N days (calendar days)
        - ``WEEK``: Bars created every N weeks (calendar weeks)
        - ``MONTH``: Bars created every N months (calendar months)
        - ``YEAR``: Bars created every N years (calendar years)

        This is distinct from threshold-based aggregation (TICK, VOLUME, VALUE)
        which creates bars when activity thresholds are reached, and information-based
        aggregation (RUNS) which creates bars based on market microstructure patterns.

        Parameters
        ----------
        aggregation : BarAggregation
        The aggregation type to check.

        Returns
        -------
        bool
        True if the aggregation is time-based, else False.

        Examples
        --------
        >>> BarSpecification.check_time_aggregated(BarAggregation.MINUTE)
        True
        >>> BarSpecification.check_time_aggregated(BarAggregation.TICK)
        False
        """
    @staticmethod
    def check_threshold_aggregated(aggregation: BarAggregation):
        """
        Check if the given aggregation is a threshold-based aggregation type.

        Threshold-based aggregation creates bars when accumulated market activity
        reaches predefined thresholds, providing activity-driven sampling rather
        than time-driven sampling. These bars capture market dynamics based on
        actual trading patterns and volumes.

        Threshold-based aggregation types include:
        - ``TICK``: Bars created after N ticks (price changes)
        - ``TICK_IMBALANCE``: Bars created when tick imbalance reaches threshold
        - ``VOLUME``: Bars created after N units of volume are traded
        - ``VOLUME_IMBALANCE``: Bars created when volume imbalance reaches threshold
        - ``VALUE``: Bars created after N units of notional value are traded
        - ``VALUE_IMBALANCE``: Bars created when value imbalance reaches threshold

        This differs from time-based aggregation which creates bars at fixed time
        intervals, and information-based aggregation which creates bars based on
        market microstructure patterns and runs.

        Parameters
        ----------
        aggregation : BarAggregation
        The aggregation type to check.

        Returns
        -------
        bool
        True if the aggregation is threshold-based, else False.

        Examples
        --------
        >>> BarSpecification.check_threshold_aggregated(BarAggregation.VOLUME)
        True
        >>> BarSpecification.check_threshold_aggregated(BarAggregation.MINUTE)
        False
        """
    @staticmethod
    def check_information_aggregated(aggregation: BarAggregation):
        """
        Check if the given aggregation is an information-based aggregation type.

        Information-based aggregation creates bars based on market microstructure
        patterns and sequential runs of similar market events. These bars capture
        information flow and market efficiency patterns by detecting sequences
        of directionally similar price movements or trading activity.

        Information-based aggregation types include:
        - ``TICK_RUNS``: Bars created when runs of tick price movements occur
        - ``VOLUME_RUNS``: Bars created when runs of volume patterns occur
        - ``VALUE_RUNS``: Bars created when runs of value patterns occur

        Runs are sequences of consecutive events with the same directional property
        (e.g., consecutive upticks or downticks). This aggregation method is useful
        for analyzing market microstructure, information flow, and detecting
        patterns in high-frequency trading activity.

        This differs from time-based aggregation (fixed intervals) and threshold-based
        aggregation (activity levels), focusing instead on sequential patterns and
        information content of market events.

        Parameters
        ----------
        aggregation : BarAggregation
        The aggregation type to check.

        Returns
        -------
        bool
        True if the aggregation is information-based, else False.

        Examples
        --------
        >>> BarSpecification.check_information_aggregated(BarAggregation.TICK_RUNS)
        True
        >>> BarSpecification.check_information_aggregated(BarAggregation.VOLUME)
        False
        """
    def get_interval_ns(self) -> int:
        """
        Return the interval length in nanoseconds for time-based bar specifications.

        Converts the bar specification's time interval to nanoseconds based on its
        aggregation type and step size. This method is used for time calculations
        and (TODO: bar alignment).

        Returns
        -------
        uint64_t
        The interval length in nanoseconds.

        Raises
        ------
        ValueError
        If the aggregation is not a time-based aggregation.

        Notes
        -----
        Only time-based aggregations can be converted to nanosecond intervals.
        Threshold-based and information-based aggregations will raise a ValueError.

        Month or year intervals use proxy values to estimate their respective durations.

        Examples
        --------
        >>> spec = BarSpecification(5, BarAggregation.MINUTE, PriceType.LAST)
        >>> spec.get_interval_ns()  # Returns 5 minutes in nanoseconds
        300000000000
        """
    def is_time_aggregated(self) -> bool:
        """
        Return a value indicating whether the aggregation method is time-driven.

        Time-based aggregation creates bars at fixed time intervals based on calendar
        or clock time, providing consistent temporal sampling of market data. Each bar
        covers a specific time period regardless of trading activity level.

        Time-based aggregation types supported:
        - ``MILLISECOND``: Fixed millisecond intervals (high-frequency sampling)
        - ``SECOND``: Fixed second intervals (short-term patterns)
        - ``MINUTE``: Fixed minute intervals (most common for retail trading)
        - ``HOUR``: Fixed hour intervals (intraday analysis)
        - ``DAY``: Fixed daily intervals (daily charts, longer-term analysis)
        - ``WEEK``: Fixed weekly intervals (weekly patterns, medium-term trends)
        - ``MONTH``: Fixed monthly intervals (long-term analysis, seasonal patterns)
        - ``YEAR``: Fixed yearly intervals (annual trends, long-term investment)

        Time-based bars are ideal for:
        - Regular time-series analysis and charting
        - Consistent temporal sampling across different market conditions
        - Traditional technical analysis and pattern recognition
        - Comparing market behavior across fixed time periods

        This differs from threshold aggregation (volume/tick-based) which creates
        bars when activity levels are reached, and information aggregation which
        creates bars based on market microstructure patterns.

        Returns
        -------
        bool
        True if the aggregation method is time-based, else False.

        See Also
        --------
        is_threshold_aggregated : Check for threshold-based aggregation
        is_information_aggregated : Check for information-based aggregation

        Examples
        --------
        Create a 5-minute bar specification using last price:

        >>> spec = BarSpecification(5, BarAggregation.MINUTE, PriceType.LAST)
        >>> str(spec)
        '5-MINUTE-LAST'

        Create a tick bar specification:

        >>> spec = BarSpecification(1000, BarAggregation.TICK, PriceType.MID)
        >>> str(spec)
        '1000-TICK-MID'

        Parse from string:

        >>> spec = BarSpecification.from_str("15-MINUTE-BID")
        >>> spec.step
        15
        >>> spec.aggregation
        BarAggregation.MINUTE

        Check aggregation type:

        >>> spec = BarSpecification(1, BarAggregation.HOUR, PriceType.LAST)
        >>> spec.is_time_aggregated()
        True
        >>> spec.is_threshold_aggregated()
        False
        """
    def is_threshold_aggregated(self) -> bool:
        """
        Return a value indicating whether the aggregation method is threshold-based.

        Threshold-based aggregation types trigger bar creation when cumulative
        activity reaches predefined levels, making them ideal for volume and
        value-driven analysis rather than time-based intervals.

        **Threshold-Based Aggregation Types**

        Activity threshold types supported:
        - ``TICK``: Bars based on tick count thresholds (every N ticks)
        - ``VOLUME``: Bars based on volume thresholds (every N units traded)
        - ``VALUE``: Bars based on notional value thresholds (every N dollars/currency traded)

        Imbalance threshold types supported:
        - ``TICK_IMBALANCE``: Bars based on cumulative tick flow imbalances
        - ``VOLUME_IMBALANCE``: Bars based on cumulative volume imbalances
        - ``VALUE_IMBALANCE``: Bars based on cumulative value flow imbalances

        Threshold-based bars are ideal for:
        - Volume and activity-based analysis independent of time
        - Capturing market activity during varying trading intensities
        - Equal-activity sampling for statistical analysis
        - Risk management based on position sizing and exposure levels
        - Algorithmic trading strategies sensitive to market participation

        This differs from time-based aggregation (fixed time intervals) and
        information-based aggregation (information content patterns), focusing
        instead on measurable activity and participation thresholds.

        Returns
        -------
        bool
        True if the aggregation method is threshold-based, else False.

        See Also
        --------
        check_threshold_aggregated : Static method for threshold aggregation checking
        is_time_aggregated : Check for time-based aggregation
        is_information_aggregated : Check for information-based aggregation

        Examples
        --------
        >>> spec = BarSpecification(1000, BarAggregation.TICK, PriceType.LAST)
        >>> spec.is_threshold_aggregated()
        True
        >>> spec = BarSpecification(100000, BarAggregation.VOLUME, PriceType.LAST)
        >>> spec.is_threshold_aggregated()
        True
        >>> spec = BarSpecification(5, BarAggregation.MINUTE, PriceType.LAST)
        >>> spec.is_threshold_aggregated()
        False
        """
    def is_information_aggregated(self) -> bool:
        """
        Return a value indicating whether the aggregation method is information-driven.

        Information-based aggregation creates bars based on market microstructure
        patterns and sequential runs of similar market events. This aggregation
        method captures information flow, market efficiency patterns, and the
        sequential nature of trading activity by detecting directional runs.

        Information-based aggregation types supported:
        - ``TICK_RUNS``: Bars based on runs of directional tick movements (upticks/downticks)
        - ``VOLUME_RUNS``: Bars based on runs of volume patterns and clustering
        - ``VALUE_RUNS``: Bars based on runs of notional value patterns

        A "run" is a sequence of consecutive market events with the same directional
        or categorical property. For example, a tick run might be 5 consecutive
        upticks followed by 3 consecutive downticks.

        Information-based bars are ideal for:
        - Market microstructure analysis and information flow studies
        - Detecting patterns in high-frequency trading and market efficiency
        - Analyzing sequential dependencies in market data
        - Capturing information content rather than just time or activity levels
        - Studying market maker behavior and order flow dynamics

        This differs from time-based aggregation (fixed time intervals) and
        threshold-based aggregation (activity levels), focusing instead on the
        sequential information content and patterns within market events.

        Returns
        -------
        bool
        True if the aggregation method is information-based, else False.

        See Also
        --------
        Get timedelta for time-based bars:

        >>> spec = BarSpecification(30, BarAggregation.SECOND, PriceType.LAST)
        >>> spec.timedelta
        datetime.timedelta(seconds=30)

        Examples
        --------
        >>> spec = BarSpecification(1000, BarAggregation.VALUE_RUNS, PriceType.LAST)
        >>> spec.is_information_aggregated()
        True
        >>> spec = BarSpecification(1000, BarAggregation.VOLUME, PriceType.LAST)
        >>> spec.is_information_aggregated()
        False
        """
    def validate_step(self, subunits: int, allow_equal: bool = False): ...

class BarType:
    """
    Represents a bar type including the instrument ID, bar specification and
    aggregation source.

    Parameters
    ----------
    instrument_id : InstrumentId
    The bar type's instrument ID.
    bar_spec : BarSpecification
    The bar type's specification.
    aggregation_source : AggregationSource, default EXTERNAL
    The bar type aggregation source. If ``INTERNAL`` the `DataEngine`
    will subscribe to the necessary ticks and aggregate bars accordingly.
    Else if ``EXTERNAL`` then bars will be subscribed to directly from
    the venue / data provider.

    Notes
    -----
    - Time aggregations support timedelta conversion
    - Threshold aggregations (tick, volume, value) don't have fixed time intervals
    - Information aggregations use complex algorithms for bar creation
    - String representation format: "{step}-{aggregation}-{price_type}"
    It is expected that all bar aggregation methods other than time will be
    internally aggregated.
    """
    def __init__(self, instrument_id: InstrumentId, bar_spec: BarSpecification, aggregation_source: AggregationSource = ...) -> None: ...
    def __getstate__(self): ...
    def __setstate__(self, state: Any): ...
    def __eq__(self, other: BarType) -> bool: ...
    def __lt__(self, other: BarType) -> bool: ...
    def __le__(self, other: BarType) -> bool: ...
    def __gt__(self, other: BarType) -> bool: ...
    def __ge__(self, other: BarType) -> bool: ...
    def __hash__(self) -> int: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...
    @property
    def instrument_id(self) -> InstrumentId:
        """
        Return the instrument ID for the bar type.

        Returns
        -------
        InstrumentId
        """
    @property
    def spec(self) -> BarSpecification:
        """
        Return the specification for the bar type.

        Returns
        -------
        BarSpecification
        """
    @property
    def aggregation_source(self) -> AggregationSource:
        """
        Return the aggregation source for the bar type.

        Returns
        -------
        AggregationSource
        """
    @staticmethod
    def from_str(value: str) -> BarType:
        """
        Return a bar type parsed from the given string.

        Parameters
        ----------
        value : str
        The bar type string to parse.

        Returns
        -------
        BarType

        Raises
        ------
        ValueError
        If `value` is not a valid string.
        """
    @staticmethod
    def new_composite(instrument_id: InstrumentId, bar_spec: BarSpecification, aggregation_source: AggregationSource, composite_step: int, composite_aggregation: BarAggregation, composite_aggregation_source: AggregationSource) -> BarType: ...
    def is_externally_aggregated(self) -> bool:
        """
        Return a value indicating whether the bar aggregation source is ``EXTERNAL``.

        Returns
        -------
        bool
        """
    def is_internally_aggregated(self) -> bool:
        """
        Return a value indicating whether the bar aggregation source is ``INTERNAL``.

        Returns
        -------
        bool
        """
    def is_standard(self) -> bool:
        """
        Return a value indicating whether the bar type corresponds to `BarType::Standard` in Rust.

        Returns
        -------
        bool
        """
    def is_composite(self) -> bool:
        """
        Return a value indicating whether the bar type corresponds to `BarType::Composite` in Rust.

        Returns
        -------
        bool
        """
    def standard(self) -> BarType: ...
    def composite(self) -> BarType: ...
    def id_spec_key(self) -> tuple[InstrumentId, BarSpecification]:
        """
        Return the instrument ID and bar specification as a tuple key.

        Useful as a hashmap key when aggregation source should be ignored,
        such as for indicator registration where INTERNAL and EXTERNAL bars
        should trigger the same indicators.

        Returns
        -------
        tuple[InstrumentId, BarSpecification]
        """

class Bar(Data):
    """
    Represents an aggregated bar.

    Parameters
    ----------
    bar_type : BarType
    The bar type for this bar.
    open : Price
    The bars open price.
    high : Price
    The bars high price.
    low : Price
    The bars low price.
    close : Price
    The bars close price.
    volume : Quantity
    The bars volume.
    ts_event : uint64_t
    UNIX timestamp (nanoseconds) when the data event occurred.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the data object was initialized.
    is_revision : bool, default False
    If this bar is a revision of a previous bar with the same `ts_event`.

    Raises
    ------
    ValueError
    If `high` is not >= `low`.
    ValueError
    If `high` is not >= `close`.
    ValueError
    If `low` is not <= `close`.
    """
    def __init__(self, bar_type: BarType, open: Price, high: Price, low: Price, close: Price, volume: Quantity, ts_event: int, ts_init: int, is_revision: bool = False) -> None: ...
    def __getstate__(self): ...
    def __setstate__(self, state: Any): ...
    def __eq__(self, other: Bar) -> bool: ...
    def __hash__(self) -> int: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...
    @property
    def is_revision(self) -> bool:
        """If this bar is a revision for a previous bar with the same `ts_event`."""
    @property
    def bar_type(self) -> BarType:
        """
        Return the bar type of bar.

        Returns
        -------
        BarType
        """
    @property
    def open(self) -> Price:
        """
        Return the open price of the bar.

        Returns
        -------
        Price
        """
    @property
    def high(self) -> Price:
        """
        Return the high price of the bar.

        Returns
        -------
        Price
        """
    @property
    def low(self) -> Price:
        """
        Return the low price of the bar.

        Returns
        -------
        Price
        """
    @property
    def close(self) -> Price:
        """
        Return the close price of the bar.

        Returns
        -------
        Price
        """
    @property
    def volume(self) -> Quantity:
        """
        Return the volume of the bar.

        Returns
        -------
        Quantity
        """
    @property
    def ts_event(self) -> int:
        """
        UNIX timestamp (nanoseconds) when the data event occurred.

        Returns
        -------
        int
        """
    @property
    def ts_init(self) -> int:
        """
        UNIX timestamp (nanoseconds) when the object was initialized.

        Returns
        -------
        int
        """
    @staticmethod
    def from_raw_arrays_to_list(bar_type: BarType, price_prec: int, size_prec: int, double[: ] opens, double[: ] highs, double[: ] lows, double[: ] closes, double[: ] volumes, uint64_t[: ] ts_events, uint64_t[: ] ts_inits) -> list[Bar]: ...
    @staticmethod
    def from_raw(bar_type: BarType, open: int, high: int, low: int, close: int, price_prec: int, volume: int, size_prec: int, ts_event: int, ts_init: int) -> Bar:
        """
        Create a bar from raw fixed-point values.

        .. warning::

        This method is primarily for **internal use**. Most users should use
        ``from_dict()`` or other higher-level construction methods instead.

        All raw price/size values **must** be valid multiples of the scale factor
        for the given precision. Invalid raw values will raise a ``ValueError``.
        See: https://nautilustrader.io/docs/nightly/concepts/data#fixed-point-precision-and-raw-values
        """
    @staticmethod
    def from_dict(values: dict) -> Bar:
        """
        Return a bar parsed from the given values.

        Parameters
        ----------
        values : dict[str, object]
        The values for initialization.

        Returns
        -------
        Bar
        """
    @staticmethod
    def to_dict(obj: Bar):
        """
        Return a dictionary representation of this object.

        Returns
        -------
        dict[str, object]
        """
    @staticmethod
    def to_pyo3_list(bars: list) -> list[nautilus_pyo3.Bar]:
        """
        Return pyo3 Rust bars converted from the given legacy Cython objects.

        Parameters
        ----------
        bars : list[Bar]
        The legacy Cython bars to convert from.

        Returns
        -------
        list[nautilus_pyo3.Bar]
        """
    @staticmethod
    def from_pyo3_list(pyo3_bars: list) -> list[Bar]:
        """
        Return legacy Cython bars converted from the given pyo3 Rust objects.

        Parameters
        ----------
        pyo3_bars : list[nautilus_pyo3.Bar]
        The pyo3 Rust bars to convert from.

        Returns
        -------
        list[Bar]
        """
    @staticmethod
    def from_pyo3(pyo3_bar: Any) -> Bar:
        """
        Return a legacy Cython bar converted from the given pyo3 Rust object.

        Parameters
        ----------
        pyo3_bar : nautilus_pyo3.Bar
        The pyo3 Rust bar to convert from.

        Returns
        -------
        Bar
        """
    def is_single_price(self) -> bool:
        """
        If the OHLC are all equal to a single price.

        Returns
        -------
        bool
        """
    def to_pyo3(self) -> nautilus_pyo3.Bar:
        """
        Return a pyo3 object from this legacy Cython instance.

        Returns
        -------
        nautilus_pyo3.Bar
        """

class BookOrder:
    """
    Represents an order in a book.

    Parameters
    ----------
    side : OrderSide {``BUY``, ``SELL``}
    The order side.
    price : Price
    The order price.
    size : Quantity
    The order size.
    order_id : uint64_t
    The order ID.
    """
    def __init__(self, side: OrderSide, price: Price, size: Quantity, order_id: int) -> None: ...
    def __getstate__(self): ...
    def __setstate__(self, state: Any): ...
    def __eq__(self, other: BookOrder) -> bool: ...
    def __hash__(self) -> int: ...
    def __repr__(self) -> str: ...
    @property
    def price(self) -> Price:
        """
        Return the book orders price.

        Returns
        -------
        Price
        """
    @property
    def size(self) -> Quantity:
        """
        Return the book orders size.

        Returns
        -------
        Quantity
        """
    @property
    def side(self) -> OrderSide:
        """
        Return the book orders side.

        Returns
        -------
        OrderSide
        """
    @property
    def order_id(self) -> int:
        """
        Return the book orders side.

        Returns
        -------
        uint64_t
        """
    @staticmethod
    def from_raw(side: OrderSide, price_raw: int, price_prec: int, size_raw: int, size_prec: int, order_id: int) -> BookOrder:
        """
        Return a book order from the given raw values.

        .. warning::

        This method is primarily for **internal use**. Most users should use
        other higher-level construction methods instead.

        All raw price/size values **must** be valid multiples of the scale factor
        for the given precision. Invalid raw values will raise a ``ValueError``.
        See: https://nautilustrader.io/docs/nightly/concepts/data#fixed-point-precision-and-raw-values

        Parameters
        ----------
        side : OrderSide {``BUY``, ``SELL``}
        The order side.
        price_raw : int
        The order raw price (as a scaled fixed-point integer).
        price_prec : uint8_t
        The order price precision.
        size_raw : int
        The order raw size (as a scaled fixed-point integer).
        size_prec : uint8_t
        The order size precision.
        order_id : uint64_t
        The order ID.

        Returns
        -------
        BookOrder
        """
    @staticmethod
    def from_dict(values: dict) -> BookOrder:
        """
        Return an order from the given dict values.

        Parameters
        ----------
        values : dict[str, object]
        The values for initialization.

        Returns
        -------
        BookOrder
        """
    @staticmethod
    def to_dict(obj: BookOrder):
        """
        Return a dictionary representation of this object.

        Returns
        -------
        dict[str, object]
        """
    def exposure(self) -> float:
        """
        Return the total exposure for this order (price * size).

        Returns
        -------
        double
        """
    def signed_size(self) -> float:
        """
        Return the signed size of the order (negative for ``SELL``).

        Returns
        -------
        double
        """

class OrderBookDelta(Data):
    """
    Represents a single update/difference on an `OrderBook`.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the book.
    action : BookAction {``ADD``, ``UPDATE``, ``DELETE``, ``CLEAR``}
    The order book delta action.
    order : BookOrder or ``None``
    The book order for the delta.
    flags : uint8_t
    The record flags bit field, indicating event end and data information.
    A value of zero indicates no flags.
    sequence : uint64_t
    The unique sequence number for the update.
    If no sequence number provided in the source data then use a value of zero.
    ts_event : uint64_t
    UNIX timestamp (nanoseconds) when the data event occurred.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the data object was initialized.

    Raises
    ------
    ValueError
    If `action` is `ADD` or `UPDATE` and `order.size` is not positive (> 0).
    """
    def __init__(self, instrument_id: InstrumentId, action: BookAction, BookOrder order: BookOrder | None, flags: int, sequence: int, ts_event: int, ts_init: int) -> None: ...
    def __getstate__(self): ...
    def __setstate__(self, state: Any): ...
    def __eq__(self, other: OrderBookDelta) -> bool: ...
    def __hash__(self) -> int: ...
    def __repr__(self) -> str: ...
    @property
    def instrument_id(self) -> InstrumentId:
        """
        Return the deltas book instrument ID.

        Returns
        -------
        InstrumentId
        """
    @property
    def action(self) -> BookAction:
        """
        Return the deltas book action {``ADD``, ``UPDATE``, ``DELETE``, ``CLEAR``}

        Returns
        -------
        BookAction
        """
    @property
    def is_add(self) -> BookAction:
        """
        If the deltas book action is an ``ADD``.

        Returns
        -------
        bool
        """
    @property
    def is_update(self) -> BookAction:
        """
        If the deltas book action is an ``UPDATE``.

        Returns
        -------
        bool
        """
    @property
    def is_delete(self) -> BookAction:
        """
        If the deltas book action is a ``DELETE``.

        Returns
        -------
        bool
        """
    @property
    def is_clear(self) -> BookAction:
        """
        If the deltas book action is a ``CLEAR``.

        Returns
        -------
        bool
        """
    @property
    def order(self) -> BookOrder | None:
        """
        Return the deltas book order for the action.

        Returns
        -------
        BookOrder
        """
    @property
    def flags(self) -> int:
        """
        Return the flags for the delta.

        Returns
        -------
        uint8_t
        """
    @property
    def sequence(self) -> int:
        """
        Return the sequence number for the delta.

        Returns
        -------
        uint64_t
        """
    @property
    def ts_event(self) -> int:
        """
        UNIX timestamp (nanoseconds) when the data event occurred.

        Returns
        -------
        int
        """
    @property
    def ts_init(self) -> int:
        """
        UNIX timestamp (nanoseconds) when the object was initialized.

        Returns
        -------
        int
        """
    @staticmethod
    def list_from_capsule(capsule: Any) -> list[OrderBookDelta]: ...
    @staticmethod
    def capsule_from_list(items: list): ...
    @staticmethod
    def from_raw(instrument_id: InstrumentId, action: BookAction, side: OrderSide, price_raw: int, price_prec: int, size_raw: int, size_prec: int, order_id: int, flags: int, sequence: int, ts_event: int, ts_init: int) -> OrderBookDelta:
        """
        Return an order book delta from the given raw values.

        .. warning::

        This method is primarily for **internal use**. Most users should use
        other higher-level construction methods instead.

        All raw price/size values **must** be valid multiples of the scale factor
        for the given precision. Invalid raw values will raise a ``ValueError``.
        See: https://nautilustrader.io/docs/nightly/concepts/data#fixed-point-precision-and-raw-values

        Parameters
        ----------
        instrument_id : InstrumentId
        The trade instrument ID.
        action : BookAction {``ADD``, ``UPDATE``, ``DELETE``, ``CLEAR``}
        The order book delta action.
        side : OrderSide {``BUY``, ``SELL``}
        The order side.
        price_raw : int
        The order raw price (as a scaled fixed-point integer).
        price_prec : uint8_t
        The order price precision.
        size_raw : int
        The order raw size (as a scaled fixed-point integer).
        size_prec : uint8_t
        The order size precision.
        order_id : uint64_t
        The order ID.
        flags : uint8_t
        The record flags bit field, indicating event end and data information.
        A value of zero indicates no flags.
        sequence : uint64_t
        The unique sequence number for the update.
        If no sequence number provided in the source data then use a value of zero.
        ts_event : uint64_t
        UNIX timestamp (nanoseconds) when the tick event occurred.
        ts_init : uint64_t
        UNIX timestamp (nanoseconds) when the data object was initialized.

        Returns
        -------
        OrderBookDelta
        """
    @staticmethod
    def from_dict(values: dict) -> OrderBookDelta:
        """
        Return an order book delta from the given dict values.

        Parameters
        ----------
        values : dict[str, object]
        The values for initialization.

        Returns
        -------
        OrderBookDelta
        """
    @staticmethod
    def to_dict(obj: OrderBookDelta):
        """
        Return a dictionary representation of this object.

        Returns
        -------
        dict[str, object]
        """
    @staticmethod
    def clear(instrument_id: InstrumentId, sequence: int, ts_event: int, ts_init: int):
        """
        Return an order book delta which acts as an initial ``CLEAR``.

        Returns
        -------
        OrderBookDelta
        """
    @staticmethod
    def to_pyo3_list(deltas: list[OrderBookDelta]) -> list[nautilus_pyo3.OrderBookDelta]:
        """
        Return pyo3 Rust order book deltas converted from the given legacy Cython objects.

        Parameters
        ----------
        pyo3_deltas : list[OrderBookDelta]
        The pyo3 Rust order book deltas to convert from.

        Returns
        -------
        list[nautilus_pyo3.OrderBookDelta]
        """
    @staticmethod
    def from_pyo3(pyo3_delta: Any) -> OrderBookDelta:
        """
        Return a legacy Cython order book delta converted from the given pyo3 Rust object.

        Parameters
        ----------
        pyo3_delta : nautilus_pyo3.OrderBookDelta
        The pyo3 Rust order book delta to convert from.

        Returns
        -------
        OrderBookDelta
        """
    @staticmethod
    def from_pyo3_list(pyo3_deltas: list) -> list[OrderBookDelta]:
        """
        Return legacy Cython order book deltas converted from the given pyo3 Rust objects.

        Parameters
        ----------
        pyo3_deltas : list[nautilus_pyo3.OrderBookDelta]
        The pyo3 Rust order book deltas to convert from.

        Returns
        -------
        list[OrderBookDelta]
        """

class OrderBookDeltas(Data):
    """
    Represents a batch of `OrderBookDelta` updates for an `OrderBook`.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the book.
    deltas : list[OrderBookDelta]
    The batch of order book changes.

    Raises
    ------
    ValueError
    If `deltas` is an empty list.
    """
    def __init__(self, instrument_id: InstrumentId, deltas: list) -> None: ...
    def __getstate__(self): ...
    def __setstate__(self, state: Any): ...
    def __del__(self) -> None: ...
    def __eq__(self, other: OrderBookDeltas) -> bool: ...
    def __hash__(self) -> int: ...
    def __repr__(self) -> str: ...
    @property
    def instrument_id(self) -> InstrumentId:
        """
        Return the deltas book instrument ID.

        Returns
        -------
        InstrumentId
        """
    @property
    def deltas(self) -> list[OrderBookDelta]:
        """
        Return the contained deltas.

        Returns
        -------
        list[OrderBookDeltas]
        """
    @property
    def is_snapshot(self) -> bool:
        """
        If the deltas is a snapshot.

        Returns
        -------
        bool
        """
    @property
    def flags(self) -> int:
        """
        Return the flags for the last delta.

        Returns
        -------
        uint8_t
        """
    @property
    def sequence(self) -> int:
        """
        Return the sequence number for the last delta.

        Returns
        -------
        uint64_t
        """
    @property
    def ts_event(self) -> int:
        """
        UNIX timestamp (nanoseconds) when the data event occurred.

        Returns
        -------
        int
        """
    @property
    def ts_init(self) -> int:
        """
        UNIX timestamp (nanoseconds) when the object was initialized.

        Returns
        -------
        int
        """
    @staticmethod
    def from_dict(values: dict) -> OrderBookDeltas:
        """
        Return order book deltas from the given dict values.

        Parameters
        ----------
        values : dict[str, object]
        The values for initialization.

        Returns
        -------
        OrderBookDeltas
        """
    @staticmethod
    def to_dict(obj: OrderBookDeltas):
        """
        Return a dictionary representation of this object.

        Returns
        -------
        dict[str, object]
        """
    @staticmethod
    def batch(list data: list[OrderBookDelta]) -> list[OrderBookDeltas]:
        """
        Groups the given list of `OrderBookDelta` records into batches, creating `OrderBookDeltas`
        objects when an `F_LAST` flag is encountered.

        The method iterates through the `data` list and appends each `OrderBookDelta` to the current
        batch. When an `F_LAST` flag is found, it indicates the end of a batch. The batch is then
        appended to the list of completed batches and a new batch is started.

        Returns
        -------
        list[OrderBookDeltas]

        Raises
        ------
        ValueError
        If `data` is empty.
        TypeError
        If `data` is not a list of `OrderBookDelta`.

        Warnings
        --------
        UserWarning
        If there are remaining deltas in the final batch after the last `F_LAST` flag.
        """
    @staticmethod
    def from_pyo3(pyo3_deltas: Any) -> OrderBookDeltas:
        """
        Return legacy Cython orderbook deltas converted from the given pyo3 Rust object.

        Parameters
        ----------
        pyo3_deltas : nautilus_pyo3.OrderBookDeltas
        The pyo3 Rust orderbook deltas to convert from.

        Returns
        -------
        OrderBookDeltas
        """

class OrderBookDepth10(Data):
    """
    Represents a self-contained order book update with a fixed depth of 10 levels per side.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the book.
    bids : list[BookOrder]
    The bid side orders for the update.
    asks : list[BookOrder]
    The ask side orders for the update.
    bid_counts : list[uint32_t]
    The count of bid orders per level for the update. Can be zeros if data not available.
    ask_counts : list[uint32_t]
    The count of ask orders per level for the update. Can be zeros if data not available.
    flags : uint8_t
    The record flags bit field, indicating event end and data information.
    A value of zero indicates no flags.
    sequence : uint64_t
    The unique sequence number for the update.
    If no sequence number provided in the source data then use a value of zero.
    ts_event : uint64_t
    UNIX timestamp (nanoseconds) when the tick event occurred.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the data object was initialized.

    Raises
    ------
    ValueError
    If `bids`, `asks`, `bid_counts`, `ask_counts` lengths are greater than 10.
    ValueError
    If `bids`, `asks`, `bid_counts`, `ask_counts` lengths are not equal.
    """
    def __init__(self, instrument_id: InstrumentId, bids: list, asks: list, bid_counts: list, ask_counts: list, flags: int, sequence: int, ts_event: int, ts_init: int) -> None: ...
    def __getstate__(self): ...
    def __setstate__(self, state: Any): ...
    def __eq__(self, other: OrderBookDepth10) -> bool: ...
    def __hash__(self) -> int: ...
    def __repr__(self) -> str: ...
    @property
    def instrument_id(self) -> InstrumentId:
        """
        Return the depth updates book instrument ID.

        Returns
        -------
        InstrumentId
        """
    @property
    def bids(self) -> list[BookOrder]:
        """
        Return the bid orders for the update.

        Returns
        -------
        list[BookOrder]
        """
    @property
    def asks(self) -> list[BookOrder]:
        """
        Return the ask orders for the update.

        Returns
        -------
        list[BookOrder]
        """
    @property
    def bid_counts(self) -> list[int]:
        """
        Return the count of bid orders per level for the update.

        Returns
        -------
        list[uint32_t]
        """
    @property
    def ask_counts(self) -> list[int]:
        """
        Return the count of ask orders level for the update.

        Returns
        -------
        list[uint32_t]
        """
    @property
    def flags(self) -> int:
        """
        Return the flags for the depth update.

        Returns
        -------
        uint8_t
        """
    @property
    def sequence(self) -> int:
        """
        Return the sequence number for the depth update.

        Returns
        -------
        uint64_t
        """
    @property
    def ts_event(self) -> int:
        """
        UNIX timestamp (nanoseconds) when the data event occurred.

        Returns
        -------
        int
        """
    @property
    def ts_init(self) -> int:
        """
        UNIX timestamp (nanoseconds) when the object was initialized.

        Returns
        -------
        int
        """
    @staticmethod
    def list_from_capsule(capsule: Any) -> list[OrderBookDepth10]: ...
    @staticmethod
    def capsule_from_list(items: list): ...
    @staticmethod
    def from_dict(values: dict) -> OrderBookDepth10:
        """
        Return order book depth from the given dict values.

        Parameters
        ----------
        values : dict[str, object]
        The values for initialization.

        Returns
        -------
        OrderBookDepth10
        """
    @staticmethod
    def to_dict(obj: OrderBookDepth10):
        """
        Return a dictionary representation of this object.

        Returns
        -------
        dict[str, object]
        """
    @staticmethod
    def from_pyo3(pyo3_depth: Any) -> OrderBookDepth10:
        """
        Return a legacy Cython order book depth converted from the given pyo3 Rust object.

        Parameters
        ----------
        pyo3_depth : nautilus_pyo3.OrderBookDepth10
        The pyo3 Rust order book depth to convert from.

        Returns
        -------
        OrderBookDepth10
        """
    @staticmethod
    def from_pyo3_list(pyo3_depths: Any) -> list[OrderBookDepth10]:
        """
        Return legacy Cython order book depths converted from the given pyo3 Rust objects.

        Parameters
        ----------
        pyo3_depths : nautilus_pyo3.OrderBookDepth10
        The pyo3 Rust order book depths to convert from.

        Returns
        -------
        list[OrderBookDepth10]
        """
    def to_quote_tick(self) -> QuoteTick:
        """
        Return a `QuoteTick` created from the top of book levels.

        Returns ``None`` when the top-of-book bid or ask is missing or invalid
        (NULL order or zero size).

        Returns
        -------
        QuoteTick or ``None``
        """

class InstrumentStatus(Data):
    """
    Represents an event that indicates a change in an instrument market status.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the status change.
    action : MarketStatusAction
    The instrument market status action.
    ts_event : uint64_t
    UNIX timestamp (nanoseconds) when the status event occurred.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    reason : str, optional
    Additional details about the cause of the status change.
    trading_event : str, optional
    Further information about the status change (if provided).
    is_trading : bool, optional
    The state of trading in the instrument.
    is_quoting : bool, optional
    The state of quoting in the instrument.
    is_short_sell_restricted : bool, optional
    The state of short sell restrictions for the instrument (if applicable).
    """
    def __init__(self, instrument_id: InstrumentId, action: MarketStatusAction, ts_event: int, ts_init: int, reason: str = None, trading_event: str = None, is_trading: bool | None = None, is_quoting: bool | None = None, is_short_sell_restricted: bool | None = None) -> None: ...
    def __eq__(self, other: InstrumentStatus) -> bool: ...
    def __hash__(self) -> int: ...
    def __repr__(self) -> str: ...
    @property
    def instrument_id(self) -> InstrumentId:
        """The instrument ID."""
    @property
    def action(self) -> MarketStatusAction:
        """The instrument market status action."""
    @property
    def reason(self) -> str | None:
        """Additional details about the cause of the status change."""
    @property
    def trading_event(self) -> str | None:
        """Further information about the status change (if provided)."""
    @property
    def ts_event(self) -> int:
        """UNIX timestamp (nanoseconds) when the data event occurred."""
    @property
    def ts_init(self) -> int:
        """UNIX timestamp (nanoseconds) when the instance was created."""
    @property
    def is_trading(self) -> bool | None:
        """
        Return the state of trading in the instrument (if known).

        returns
        -------
        bool or ``None``
        """
    @property
    def is_quoting(self) -> bool | None:
        """
        Return the state of quoting in the instrument (if known).

        returns
        -------
        bool or ``None``
        """
    @property
    def is_short_sell_restricted(self) -> bool | None:
        """
        Return the state of short sell restrictions for the instrument (if known and applicable).

        returns
        -------
        bool or ``None``
        """
    @staticmethod
    def from_dict(values: dict) -> InstrumentStatus:
        """
        Return an instrument status update from the given dict values.

        Parameters
        ----------
        values : dict[str, object]
        The values for initialization.

        Returns
        -------
        InstrumentStatus
        """
    @staticmethod
    def to_dict(obj: InstrumentStatus):
        """
        Return a dictionary representation of this object.

        Returns
        -------
        dict[str, object]
        """
    @staticmethod
    def from_pyo3_list(pyo3_status_list: list) -> list[QuoteTick]:
        """
        Return legacy Cython instrument status converted from the given pyo3 Rust objects.

        Parameters
        ----------
        pyo3_status_list : list[nautilus_pyo3.InstrumentStatus]
        The pyo3 Rust instrument status list to convert from.

        Returns
        -------
        list[InstrumentStatus]
        """
    @staticmethod
    def from_pyo3(pyo3_status: Any) -> InstrumentStatus:
        """
        Return a legacy Cython quote tick converted from the given pyo3 Rust object.

        Parameters
        ----------
        pyo3_status : nautilus_pyo3.InstrumentStatus
        The pyo3 Rust instrument status to convert from.

        Returns
        -------
        InstrumentStatus
        """
    def to_pyo3(self) -> nautilus_pyo3.InstrumentStatus:
        """
        Return a pyo3 object from this legacy Cython instance.

        Returns
        -------
        nautilus_pyo3.InstrumentStatus
        """

class InstrumentClose(Data):
    """
    Represents an instrument close at a venue.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID.
    close_price : Price
    The closing price for the instrument.
    close_type : InstrumentCloseType
    The type of closing price.
    ts_event : uint64_t
    UNIX timestamp (nanoseconds) when the close price event occurred.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    """
    def __init__(self, instrument_id: InstrumentId, close_price: Price, close_type: InstrumentCloseType, ts_event: int, ts_init: int) -> None: ...
    def __eq__(self, other: InstrumentClose) -> bool: ...
    def __hash__(self) -> int: ...
    def __repr__(self) -> str: ...
    @property
    def instrument_id(self) -> InstrumentId:
        """The event instrument ID."""
    @property
    def close_price(self) -> Price:
        """The instrument close price."""
    @property
    def close_type(self) -> InstrumentCloseType:
        """The instrument close type."""
    @property
    def ts_event(self) -> int:
        """UNIX timestamp (nanoseconds) when the data event occurred."""
    @property
    def ts_init(self) -> int:
        """UNIX timestamp (nanoseconds) when the instance was created."""
    @staticmethod
    def from_dict(values: dict) -> InstrumentClose:
        """
        Return an instrument close price event from the given dict values.

        Parameters
        ----------
        values : dict[str, object]
        The values for initialization.

        Returns
        -------
        InstrumentClose
        """
    @staticmethod
    def to_dict(obj: InstrumentClose):
        """
        Return a dictionary representation of this object.

        Returns
        -------
        dict[str, object]
        """
    @staticmethod
    def to_pyo3_list(closes: list[InstrumentClose]) -> list[nautilus_pyo3.InstrumentClose]:
        """
        Return pyo3 Rust index prices converted from the given legacy Cython objects.

        Parameters
        ----------
        closes : list[InstrumentClose]
        The legacy Cython Rust instrument closes to convert from.

        Returns
        -------
        list[nautilus_pyo3.InstrumentClose]
        """
    @staticmethod
    def from_pyo3_list(pyo3_closes: list) -> list[InstrumentClose]:
        """
        Return legacy Cython instrument closes converted from the given pyo3 Rust objects.

        Parameters
        ----------
        pyo3_closes : list[nautilus_pyo3.InstrumentClose]
        The pyo3 Rust instrument closes to convert from.

        Returns
        -------
        list[InstrumentClose]
        """
    @staticmethod
    def from_pyo3(pyo3_close: Any) -> InstrumentClose:
        """
        Return a legacy Cython instrument close converted from the given pyo3 Rust object.

        Parameters
        ----------
        pyo3_close : nautilus_pyo3InstrumentClose.
        The pyo3 Rust instrument close to convert from.

        Returns
        -------
        InstrumentClose
        """
    def to_pyo3(self) -> nautilus_pyo3.InstrumentClose:
        """
        Return a pyo3 object from this legacy Cython instance.

        Returns
        -------
        nautilus_pyo3.InstrumentClose
        """

class QuoteTick(Data):
    """
    Represents a single quote tick in a market.

    Contains information about the best top-of-book bid and ask.

    Parameters
    ----------
    instrument_id : InstrumentId
    The quotes instrument ID.
    bid_price : Price
    The top-of-book bid price.
    ask_price : Price
    The top-of-book ask price.
    bid_size : Quantity
    The top-of-book bid size.
    ask_size : Quantity
    The top-of-book ask size.
    ts_event : uint64_t
    UNIX timestamp (nanoseconds) when the tick event occurred.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the data object was initialized.

    Raises
    ------
    ValueError
    If `bid.precision` != `ask.precision`.
    ValueError
    If `bid_size.precision` != `ask_size.precision`.
    """
    def __init__(self, instrument_id: InstrumentId, bid_price: Price, ask_price: Price, bid_size: Quantity, ask_size: Quantity, ts_event: int, ts_init: int) -> None: ...
    def __getstate__(self): ...
    def __setstate__(self, state: Any): ...
    def __eq__(self, other: QuoteTick) -> bool: ...
    def __hash__(self) -> int: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...
    @property
    def instrument_id(self) -> InstrumentId:
        """
        Return the tick instrument ID.

        Returns
        -------
        InstrumentId
        """
    @property
    def bid_price(self) -> Price:
        """
        Return the top-of-book bid price.

        Returns
        -------
        Price
        """
    @property
    def ask_price(self) -> Price:
        """
        Return the top-of-book ask price.

        Returns
        -------
        Price
        """
    @property
    def bid_size(self) -> Quantity:
        """
        Return the top-of-book bid size.

        Returns
        -------
        Quantity
        """
    @property
    def ask_size(self) -> Quantity:
        """
        Return the top-of-book ask size.

        Returns
        -------
        Quantity
        """
    @property
    def ts_event(self) -> int:
        """
        UNIX timestamp (nanoseconds) when the data event occurred.

        Returns
        -------
        int
        """
    @property
    def ts_init(self) -> int:
        """
        UNIX timestamp (nanoseconds) when the object was initialized.

        Returns
        -------
        int
        """
    @staticmethod
    def from_raw_arrays_to_list(instrument_id: InstrumentId, price_prec: int, size_prec: int, bid_prices_raw: np.ndarray, ask_prices_raw: np.ndarray, bid_sizes_raw: np.ndarray, ask_sizes_raw: np.ndarray, ts_events: np.ndarray, ts_inits: np.ndarray) -> list[QuoteTick]: ...
    @staticmethod
    def list_from_capsule(capsule: Any) -> list[QuoteTick]: ...
    @staticmethod
    def capsule_from_list(items: list): ...
    @staticmethod
    def from_raw(instrument_id: InstrumentId, bid_price_raw: int, ask_price_raw: int, bid_price_prec: int, ask_price_prec: int, bid_size_raw: int, ask_size_raw: int, bid_size_prec: int, ask_size_prec: int, ts_event: int, ts_init: int) -> QuoteTick:
        """
        Return a quote tick from the given raw values.

        .. warning::

        This method is primarily for **internal use**. Most users should use
        the regular constructor or ``from_dict`` instead.

        All raw price/size values **must** be valid multiples of the scale factor
        for the given precision. Invalid raw values will raise a ``ValueError``.
        See: https://nautilustrader.io/docs/nightly/concepts/data#fixed-point-precision-and-raw-values

        Parameters
        ----------
        instrument_id : InstrumentId
        The quotes instrument ID.
        bid_price_raw : int
        The raw top-of-book bid price (as a scaled fixed-point integer).
        ask_price_raw : int
        The raw top-of-book ask price (as a scaled fixed-point integer).
        bid_price_prec : uint8_t
        The bid price precision.
        ask_price_prec : uint8_t
        The ask price precision.
        bid_size_raw : int
        The raw top-of-book bid size (as a scaled fixed-point integer).
        ask_size_raw : int
        The raw top-of-book ask size (as a scaled fixed-point integer).
        bid_size_prec : uint8_t
        The bid size precision.
        ask_size_prec : uint8_t
        The ask size precision.
        ts_event : uint64_t
        UNIX timestamp (nanoseconds) when the tick event occurred.
        ts_init : uint64_t
        UNIX timestamp (nanoseconds) when the data object was initialized.

        Returns
        -------
        QuoteTick

        Raises
        ------
        ValueError
        If `bid_price_prec` != `ask_price_prec`.
        ValueError
        If `bid_size_prec` != `ask_size_prec`.
        ValueError
        If any raw price/size value is invalid for the given precision.
        """
    @staticmethod
    def from_dict(values: dict) -> QuoteTick:
        """
        Return a quote tick parsed from the given values.

        Parameters
        ----------
        values : dict[str, object]
        The values for initialization.

        Returns
        -------
        QuoteTick
        """
    @staticmethod
    def to_dict(obj: QuoteTick):
        """
        Return a dictionary representation of this object.

        Returns
        -------
        dict[str, object]
        """
    @staticmethod
    def from_pyo3_list(pyo3_quotes: list) -> list[QuoteTick]:
        """
        Return legacy Cython quotes converted from the given pyo3 Rust objects.

        Parameters
        ----------
        pyo3_quotes : list[nautilus_pyo3.QuoteTick]
        The pyo3 Rust quotes to convert from.

        Returns
        -------
        list[QuoteTick]
        """
    @staticmethod
    def to_pyo3_list(quotes: list[QuoteTick]) -> list[nautilus_pyo3.QuoteTick]:
        """
        Return pyo3 Rust quotes converted from the given legacy Cython objects.

        Parameters
        ----------
        quotes : list[QuoteTick]
        The legacy Cython quotes to convert from.

        Returns
        -------
        list[nautilus_pyo3.QuoteTick]
        """
    @staticmethod
    def from_pyo3(pyo3_quote: Any) -> QuoteTick:
        """
        Return a legacy Cython quote tick converted from the given pyo3 Rust object.

        Parameters
        ----------
        pyo3_quote : nautilus_pyo3.QuoteTick
        The pyo3 Rust quote tick to convert from.

        Returns
        -------
        QuoteTick
        """
    def extract_price(self, price_type: PriceType) -> Price:
        """
        Extract the price for the given price type.

        Parameters
        ----------
        price_type : PriceType
        The price type to extract.

        Returns
        -------
        Price
        """
    def extract_size(self, price_type: PriceType) -> Quantity:
        """
        Extract the size for the given price type.

        Parameters
        ----------
        price_type : PriceType
        The price type to extract.

        Returns
        -------
        Quantity
        """
    def to_pyo3(self) -> nautilus_pyo3.QuoteTick:
        """
        Return a pyo3 object from this legacy Cython instance.

        Returns
        -------
        nautilus_pyo3.QuoteTick
        """

class TradeTick(Data):
    """
    Represents a single trade tick in a market.

    Contains information about a single unique trade which matched buyer and
    seller counterparties.

    Parameters
    ----------
    instrument_id : InstrumentId
    The trade instrument ID.
    price : Price
    The traded price.
    size : Quantity
    The traded size.
    aggressor_side : AggressorSide
    The trade aggressor side.
    trade_id : TradeId
    The trade match ID (assigned by the venue).
    ts_event : uint64_t
    UNIX timestamp (nanoseconds) when the tick event occurred.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the data object was initialized.

    Raises
    ------
    ValueError
    If `trade_id` is not a valid string.
    ValueError
    If `size` is not positive (> 0).
    """
    def __init__(self, instrument_id: InstrumentId, price: Price, size: Quantity, aggressor_side: AggressorSide, trade_id: TradeId, ts_event: int, ts_init: int) -> None: ...
    def __getstate__(self): ...
    def __setstate__(self, state: Any): ...
    def __eq__(self, other: TradeTick) -> bool: ...
    def __hash__(self) -> int: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...
    @property
    def instrument_id(self) -> InstrumentId:
        """
        Return the ticks instrument ID.

        Returns
        -------
        InstrumentId
        """
    @property
    def trade_id(self) -> InstrumentId:
        """
        Return the ticks trade match ID.

        Returns
        -------
        Price
        """
    @property
    def price(self) -> Price:
        """
        Return the ticks price.

        Returns
        -------
        Price
        """
    @property
    def size(self) -> Quantity:
        """
        Return the ticks size.

        Returns
        -------
        Quantity
        """
    @property
    def aggressor_side(self) -> AggressorSide:
        """
        Return the ticks aggressor side.

        Returns
        -------
        AggressorSide
        """
    @property
    def ts_event(self) -> int:
        """
        UNIX timestamp (nanoseconds) when the data event occurred.

        Returns
        -------
        int
        """
    @property
    def ts_init(self) -> int:
        """
        UNIX timestamp (nanoseconds) when the object was initialized.

        Returns
        -------
        int
        """
    @staticmethod
    def from_raw_arrays_to_list(instrument_id: InstrumentId, price_prec: int, size_prec: int, double[: ] prices_raw, double[: ] sizes_raw, uint8_t[: ] aggressor_sides, trade_ids: list[str], uint64_t[: ] ts_events, uint64_t[: ] ts_inits) -> list[TradeTick]: ...
    @staticmethod
    def list_from_capsule(capsule: Any) -> list[TradeTick]: ...
    @staticmethod
    def capsule_from_list(items: Any): ...
    @staticmethod
    def from_raw(instrument_id: InstrumentId, price_raw: int, price_prec: int, size_raw: int, size_prec: int, aggressor_side: AggressorSide, trade_id: TradeId, ts_event: int, ts_init: int) -> TradeTick:
        """
        Return a trade tick from the given raw values.

        .. warning::

        This method is primarily for **internal use**. Most users should use
        the regular constructor or ``from_dict`` instead.

        All raw price/size values **must** be valid multiples of the scale factor
        for the given precision. Invalid raw values will raise a ``ValueError``.
        See: https://nautilustrader.io/docs/nightly/concepts/data#fixed-point-precision-and-raw-values

        Parameters
        ----------
        instrument_id : InstrumentId
        The trade instrument ID.
        price_raw : int
        The traded raw price (as a scaled fixed-point integer).
        price_prec : uint8_t
        The traded price precision.
        size_raw : int
        The traded raw size (as a scaled fixed-point integer).
        size_prec : uint8_t
        The traded size precision.
        aggressor_side : AggressorSide
        The trade aggressor side.
        trade_id : TradeId
        The trade match ID (assigned by the venue).
        ts_event : uint64_t
        UNIX timestamp (nanoseconds) when the tick event occurred.
        ts_init : uint64_t
        UNIX timestamp (nanoseconds) when the data object was initialized.

        Returns
        -------
        TradeTick

        Raises
        ------
        ValueError
        If any raw price/size value is invalid for the given precision.
        """
    @staticmethod
    def from_dict(values: dict) -> TradeTick:
        """
        Return a trade tick from the given dict values.

        Parameters
        ----------
        values : dict[str, object]
        The values for initialization.

        Returns
        -------
        TradeTick
        """
    @staticmethod
    def to_dict(obj: TradeTick):
        """
        Return a dictionary representation of this object.

        Returns
        -------
        dict[str, object]
        """
    @staticmethod
    def to_pyo3_list(trades: list[TradeTick]) -> list[nautilus_pyo3.TradeTick]:
        """
        Return pyo3 Rust trades converted from the given legacy Cython objects.

        Parameters
        ----------
        ticks : list[TradeTick]
        The legacy Cython Rust trades to convert from.

        Returns
        -------
        list[nautilus_pyo3.TradeTick]
        """
    @staticmethod
    def from_pyo3_list(pyo3_trades: list) -> list[TradeTick]:
        """
        Return legacy Cython trades converted from the given pyo3 Rust objects.

        Parameters
        ----------
        pyo3_trades : list[nautilus_pyo3.TradeTick]
        The pyo3 Rust trades to convert from.

        Returns
        -------
        list[TradeTick]
        """
    @staticmethod
    def from_pyo3(pyo3_trade: Any) -> TradeTick:
        """
        Return a legacy Cython trade tick converted from the given pyo3 Rust object.

        Parameters
        ----------
        pyo3_trade : nautilus_pyo3.TradeTick
        The pyo3 Rust trade tick to convert from.

        Returns
        -------
        TradeTick
        """
    def to_pyo3(self) -> nautilus_pyo3.TradeTick:
        """
        Return a pyo3 object from this legacy Cython instance.

        Returns
        -------
        nautilus_pyo3.TradeTick
        """

class MarkPriceUpdate(Data):
    """
    Represents a mark price update.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the mark price.
    value : Price
    The mark price.
    ts_event : uint64_t
    UNIX timestamp (nanoseconds) when the update occurred.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the data object was initialized.
    """
    def __init__(self, instrument_id: InstrumentId, value: Price, ts_event: int, ts_init: int) -> None: ...
    def __eq__(self, other: MarkPriceUpdate) -> bool: ...
    def __hash__(self) -> int: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...
    @property
    def instrument_id(self) -> InstrumentId:
        """
        Return the instrument ID.

        Returns
        -------
        InstrumentId
        """
    @property
    def value(self) -> Price:
        """
        The mark price.

        Returns
        -------
        Price
        """
    @property
    def ts_event(self) -> int:
        """
        UNIX timestamp (nanoseconds) when the data event occurred.

        Returns
        -------
        int
        """
    @property
    def ts_init(self) -> int:
        """
        UNIX timestamp (nanoseconds) when the object was initialized.

        Returns
        -------
        int
        """
    @staticmethod
    def from_dict(values: dict) -> MarkPriceUpdate:
        """
        Return a mark price from the given dict values.

        Parameters
        ----------
        values : dict[str, object]
        The values for initialization.

        Returns
        -------
        MarkPriceUpdate
        """
    @staticmethod
    def to_dict(obj: MarkPriceUpdate):
        """
        Return a dictionary representation of this object.

        Returns
        -------
        dict[str, object]
        """
    @staticmethod
    def to_pyo3_list(mark_prices: list[MarkPriceUpdate]) -> list[nautilus_pyo3.MarkPriceUpdate]:
        """
        Return pyo3 Rust mark prices converted from the given legacy Cython objects.

        Parameters
        ----------
        mark_prices : list[MarkPriceUpdate]
        The legacy Cython Rust mark prices to convert from.

        Returns
        -------
        list[nautilus_pyo3.MarkPriceUpdate]
        """
    @staticmethod
    def from_pyo3_list(pyo3_mark_prices: list) -> list[MarkPriceUpdate]:
        """
        Return legacy Cython trades converted from the given pyo3 Rust objects.

        Parameters
        ----------
        pyo3_mark_prices : list[nautilus_pyo3.MarkPriceUpdate]
        The pyo3 Rust mark prices to convert from.

        Returns
        -------
        list[MarkPriceUpdate]
        """
    @staticmethod
    def from_pyo3(pyo3_mark_price: Any) -> MarkPriceUpdate:
        """
        Return a legacy Cython mark price converted from the given pyo3 Rust object.

        Parameters
        ----------
        pyo3_trade : nautilus_pyo3.MarkPriceUpdate
        The pyo3 Rust mark price to convert from.

        Returns
        -------
        MarkPriceUpdate
        """
    def to_pyo3(self) -> nautilus_pyo3.MarkPriceUpdate:
        """
        Return a pyo3 object from this legacy Cython instance.

        Returns
        -------
        nautilus_pyo3.MarkPriceUpdate
        """

class IndexPriceUpdate(Data):
    """
    Represents an index price update.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the index price.
    value : Price
    The index price.
    ts_event : uint64_t
    UNIX timestamp (nanoseconds) when the update occurred.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the data object was initialized.
    """
    def __init__(self, instrument_id: InstrumentId, value: Price, ts_event: int, ts_init: int) -> None: ...
    def __eq__(self, other: IndexPriceUpdate) -> bool: ...
    def __hash__(self) -> int: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...
    @property
    def instrument_id(self) -> InstrumentId:
        """
        Return the instrument ID.

        Returns
        -------
        InstrumentId
        """
    @property
    def value(self) -> Price:
        """
        The mark price.

        Returns
        -------
        Price
        """
    @property
    def ts_event(self) -> int:
        """
        UNIX timestamp (nanoseconds) when the data event occurred.

        Returns
        -------
        int
        """
    @property
    def ts_init(self) -> int:
        """
        UNIX timestamp (nanoseconds) when the object was initialized.

        Returns
        -------
        int
        """
    @staticmethod
    def from_dict(values: dict) -> IndexPriceUpdate:
        """
        Return an index price from the given dict values.

        Parameters
        ----------
        values : dict[str, object]
        The values for initialization.

        Returns
        -------
        IndexPriceUpdate
        """
    @staticmethod
    def to_dict(obj: IndexPriceUpdate):
        """
        Return a dictionary representation of this object.

        Returns
        -------
        dict[str, object]
        """
    @staticmethod
    def to_pyo3_list(index_prices: list[IndexPriceUpdate]) -> list[nautilus_pyo3.IndexPriceUpdate]:
        """
        Return pyo3 Rust index prices converted from the given legacy Cython objects.

        Parameters
        ----------
        mark_prices : list[IndexPriceUpdate]
        The legacy Cython Rust index prices to convert from.

        Returns
        -------
        list[nautilus_pyo3.IndexPriceUpdate]
        """
    @staticmethod
    def from_pyo3_list(pyo3_index_prices: list) -> list[IndexPriceUpdate]:
        """
        Return legacy Cython index prices converted from the given pyo3 Rust objects.

        Parameters
        ----------
        pyo3_index_prices : list[nautilus_pyo3.IndexPriceUpdate]
        The pyo3 Rust index prices to convert from.

        Returns
        -------
        list[IndexPriceUpdate]
        """
    @staticmethod
    def from_pyo3(pyo3_index_price: Any) -> IndexPriceUpdate:
        """
        Return a legacy Cython index price converted from the given pyo3 Rust object.

        Parameters
        ----------
        pyo3_trade : nautilus_pyo3.IndexPriceUpdate
        The pyo3 Rust index price to convert from.

        Returns
        -------
        IndexPriceUpdate
        """
    def to_pyo3(self) -> nautilus_pyo3.IndexPriceUpdate:
        """
        Return a pyo3 object from this legacy Cython instance.

        Returns
        -------
        nautilus_pyo3.IndexPriceUpdate
        """

class FundingRateUpdate(Data):
    """
    Represents a funding rate update for a perpetual swap instrument.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the funding rate.
    rate : Decimal
    The current funding rate.
    next_funding_ns : int, optional
    UNIX timestamp (nanoseconds) of the next funding payment (if available).
    ts_event : int
    UNIX timestamp (nanoseconds) when the update occurred.
    ts_init : int
    UNIX timestamp (nanoseconds) when the data object was initialized.
    """
    def __init__(self, instrument_id: InstrumentId, None: rate not, ts_event: int, ts_init: int, next_funding_ns: Any = None) -> None: ...
    def __eq__(self, other: FundingRateUpdate) -> bool: ...
    def __hash__(self) -> int: ...
    def __repr__(self) -> str: ...
    @property
    def instrument_id(self) -> InstrumentId:
        """The instrument ID for the funding rate."""
    @property
    def rate(self) -> Any:
        """The current funding rate."""
    @property
    def next_funding_ns(self) -> Any | None:
        """UNIX timestamp (nanoseconds) of the next funding payment (if available, otherwise zero)."""
    @property
    def ts_event(self) -> int:
        """
        UNIX timestamp (nanoseconds) when the data event occurred.

        Returns
        -------
        int
        """
    @property
    def ts_init(self) -> int:
        """
        UNIX timestamp (nanoseconds) when the object was initialized.

        Returns
        -------
        int
        """
    @staticmethod
    def from_dict(values: dict) -> FundingRateUpdate:
        """
        Return a funding rate update from the given dict values.

        Parameters
        ----------
        values : dict[str, object]
        The values for initialization.

        Returns
        -------
        FundingRateUpdate
        """
    @staticmethod
    def to_dict(obj: FundingRateUpdate) -> dict[str, Any]:
        """
        Return a dictionary representation of this object.

        Returns
        -------
        dict[str, object]
        """
    @staticmethod
    def from_pyo3_list(pyo3_funding_rates: list) -> list[FundingRateUpdate]:
        """
        Return legacy Cython funding rate updates converted from the given pyo3 Rust objects.

        Parameters
        ----------
        pyo3_funding_rates : list[nautilus_pyo3.FundingRateUpdate]
        The pyo3 Rust funding rate updates to convert from.

        Returns
        -------
        list[FundingRateUpdate]
        """
    @staticmethod
    def from_pyo3(pyo3_funding_rate: Any) -> FundingRateUpdate:
        """
        Return a legacy Cython funding rate update converted from the given pyo3 Rust object.

        Parameters
        ----------
        pyo3_funding_rate : nautilus_pyo3.FundingRateUpdate
        The pyo3 Rust funding rate update to convert from.

        Returns
        -------
        FundingRateUpdate
        """

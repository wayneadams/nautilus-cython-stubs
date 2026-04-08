# -------------------------------------------------------------------------------------------------
#  Auto-generated stub for nautilus_trader.persistence.wranglers
#  Do not edit manually — regenerate with: python scripts/generate_stubs.py
# -------------------------------------------------------------------------------------------------

from __future__ import annotations

import pandas as pd
from typing import Any

from nautilus_trader.model.enums import AggressorSide
from nautilus_trader.model.enums import BookAction
from nautilus_trader.model.enums import OrderSide
from nautilus_trader.model.data import Bar
from nautilus_trader.model.data import BarType
from nautilus_trader.model.data import OrderBookDelta
from nautilus_trader.model.data import QuoteTick
from nautilus_trader.model.data import TradeTick
from nautilus_trader.model.instruments.base import Instrument

BAR_PRICES: ...
BAR_COLUMNS: ...

class OrderBookDeltaDataWrangler:
    """
    Provides a means of building lists of Nautilus `OrderBookDelta` objects.

    Parameters
    ----------
    instrument : Instrument
    The instrument for the data wrangler.
    """
    def __init__(self, instrument: Instrument) -> None: ...
    @property
    def instrument(self) -> Instrument: ...
    def process(self, data: pd.DataFrame, ts_init_delta: int = 0, is_raw: bool = False):
        """
        Process the given order book dataset into Nautilus `OrderBookDelta` objects.

        Parameters
        ----------
        data : pd.DataFrame
        The data to process.
        ts_init_delta : int
        The difference in nanoseconds between the data timestamps and the
        `ts_init` value. Can be used to represent/simulate latency between
        the data source and the Nautilus system.
        is_raw : bool, default False
        If the data is scaled to Nautilus fixed-point values.

        Raises
        ------
        ValueError
        If `data` is empty.
        """

class QuoteTickDataWrangler:
    """
    Provides a means of building lists of Nautilus `QuoteTick` objects.

    Parameters
    ----------
    instrument : Instrument
    The instrument for the data wrangler.
    """
    def __init__(self, instrument: Instrument) -> None: ...
    @property
    def instrument(self) -> Instrument: ...
    def process(self, data: pd.DataFrame, default_volume: float = ..., ts_init_delta: int = 0):
        """
        Process the given tick dataset into Nautilus `QuoteTick` objects.

        Expects columns ['bid_price', 'ask_price'] with 'timestamp' index.
        Note: The 'bid_size' and 'ask_size' columns are optional, will then use
        the `default_volume`.

        Parameters
        ----------
        data : pd.DataFrame
        The tick data to process.
        default_volume : float
        The default volume for each tick (if not provided).
        ts_init_delta : int
        The difference in nanoseconds between the data timestamps and the
        `ts_init` value. Can be used to represent/simulate latency between
        the data source and the Nautilus system. Cannot be negative.

        Returns
        -------
        list[QuoteTick]
        """
    def process_bar_data(self, bid_data: pd.DataFrame, ask_data: pd.DataFrame, default_volume: float = ..., ts_init_delta: int = 0, offset_interval_ms: int = 100, bint timestamp_is_close: bool = True, random_seed: int | None = None, bint is_raw: bool = False, bint sort_data: bool = True):
        """
        Process the given bar datasets into Nautilus `QuoteTick` objects.

        Expects columns ['open', 'high', 'low', 'close', 'volume'] with 'timestamp' index.
        Note: The 'volume' column is optional, will then use the `default_volume`.

        Parameters
        ----------
        bid_data : pd.DataFrame
        The bid bar data.
        ask_data : pd.DataFrame
        The ask bar data.
        default_volume : float
        The volume per tick if not available from the data.
        ts_init_delta : int
        The difference in nanoseconds between the data timestamps and the
        `ts_init` value. Can be used to represent/simulate latency between
        the data source and the Nautilus system.
        offset_interval_ms : int, default 100
        The number of milliseconds to offset each tick for the bar timestamps.
        If `timestamp_is_close` then will use negative offsets,
        otherwise will use positive offsets (see also `timestamp_is_close`).
        random_seed : int, optional
        The random seed for shuffling order of high and low ticks from bar
        data. If random_seed is ``None`` then won't shuffle.
        is_raw : bool, default False
        If the data is scaled to Nautilus fixed-point values.
        timestamp_is_close : bool, default True
        If bar timestamps are at the close.
        If True, then open, high, low timestamps are offset before the close timestamp.
        If False, then high, low, close timestamps are offset after the open timestamp.
        sort_data : bool, default True
        If the data should be sorted by timestamp.
        """

class TradeTickDataWrangler:
    """
    Provides a means of building lists of Nautilus `TradeTick` objects.

    Parameters
    ----------
    instrument : Instrument
    The instrument for the data wrangler.
    """
    def __init__(self, instrument: Instrument) -> None: ...
    @property
    def instrument(self) -> Instrument: ...
    def process(self, data: pd.DataFrame, ts_init_delta: int = 0, is_raw: bool = False):
        """
        Process the given trade tick dataset into Nautilus `TradeTick` objects.

        Parameters
        ----------
        data : pd.DataFrame
        The data to process.
        ts_init_delta : int
        The difference in nanoseconds between the data timestamps and the
        `ts_init` value. Can be used to represent/simulate latency between
        the data source and the Nautilus system.
        is_raw : bool, default False
        If the data is scaled to Nautilus fixed-point values.

        Returns
        -------
        list[TradeTick]

        Raises
        ------
        ValueError
        If `data` is empty.
        """
    def process_bar_data(self, data: pd.DataFrame, ts_init_delta: int = 0, offset_interval_ms: int = 100, bint timestamp_is_close: bool = True, random_seed: int | None = None, bint is_raw: bool = False, bint sort_data: bool = True):
        """
        Process the given bar datasets into Nautilus `TradeTick` objects.

        Expects columns ['open', 'high', 'low', 'close', 'volume'] with 'timestamp' index.
        Note: The 'volume' column is optional, will then use the `default_volume`.

        Parameters
        ----------
        data : pd.DataFrame
        The trade bar data.
        ts_init_delta : int
        The difference in nanoseconds between the data timestamps and the
        `ts_init` value. Can be used to represent/simulate latency between
        the data source and the Nautilus system.
        offset_interval_ms : int, default 100
        The number of milliseconds to offset each tick for the bar timestamps.
        If `timestamp_is_close` then will use negative offsets,
        otherwise will use positive offsets (see also `timestamp_is_close`).
        random_seed : int, optional
        The random seed for shuffling order of high and low ticks from bar
        data. If random_seed is ``None`` then won't shuffle.
        is_raw : bool, default False
        If the data is scaled to Nautilus fixed-point.
        timestamp_is_close : bool, default True
        If bar timestamps are at the close.
        If True, then open, high, low timestamps are offset before the close timestamp.
        If False, then high, low, close timestamps are offset after the open timestamp.
        sort_data : bool, default True
        If the data should be sorted by timestamp.

        Returns
        -------
        list[TradeTick]

        Raises
        ------
        ValueError
        If `data` is empty.
        """

class BarDataWrangler:
    """
    Provides a means of building lists of Nautilus `Bar` objects.

    Parameters
    ----------
    bar_type : BarType
    The bar type for the wrangler.
    instrument : Instrument
    The instrument for the wrangler.
    """
    def __init__(self, bar_type: BarType, instrument: Instrument) -> None: ...
    @property
    def bar_type(self) -> BarType: ...
    @property
    def instrument(self) -> Instrument: ...
    def process(self, data: pd.DataFrame, default_volume: float = ..., ts_init_delta: int = 0):
        """
        Process the given bar dataset into Nautilus `Bar` objects.

        Expects columns ['open', 'high', 'low', 'close', 'volume'] with 'timestamp' index.
        Note: The 'volume' column is optional, if one does not exist then will use the `default_volume`.

        Parameters
        ----------
        data : pd.DataFrame
        The data to process.
        default_volume : float
        The default volume for each bar (if not provided).
        ts_init_delta : int
        The difference in nanoseconds between the data timestamps and the
        `ts_init` value. Can be used to represent/simulate latency between
        the data source and the Nautilus system.

        Returns
        -------
        list[Bar]

        Raises
        ------
        ValueError
        If `data` is empty.
        """

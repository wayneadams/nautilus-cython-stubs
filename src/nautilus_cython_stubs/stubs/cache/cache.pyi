# -------------------------------------------------------------------------------------------------
#  Auto-generated stub for nautilus_trader.cache.cache
#  Do not edit manually — regenerate with: python scripts/generate_stubs.py
# -------------------------------------------------------------------------------------------------

from __future__ import annotations

from nautilus_trader.cache.config import CacheConfig
from typing import Any
from datetime import datetime, timedelta

from nautilus_trader.accounting.accounts.base import Account
from nautilus_trader.cache.base import CacheFacade
from nautilus_trader.cache.facade import CacheDatabaseFacade
from nautilus_trader.common.actor import Actor
from nautilus_trader.common.component import Logger
from nautilus_trader.model.enums import OmsType
from nautilus_trader.model.enums import OrderSide
from nautilus_trader.model.enums import PositionSide
from nautilus_trader.model.book import OrderBook
from nautilus_trader.model.data import Bar
from nautilus_trader.model.data import BarType
from nautilus_trader.model.data import FundingRateUpdate
from nautilus_trader.model.data import IndexPriceUpdate
from nautilus_trader.model.data import MarkPriceUpdate
from nautilus_trader.model.data import QuoteTick
from nautilus_trader.model.data import TradeTick
from nautilus_trader.model.identifiers import AccountId
from nautilus_trader.model.identifiers import ClientId
from nautilus_trader.model.identifiers import ClientOrderId
from nautilus_trader.model.identifiers import InstrumentId
from nautilus_trader.model.identifiers import PositionId
from nautilus_trader.model.identifiers import StrategyId
from nautilus_trader.model.identifiers import Venue
from nautilus_trader.model.identifiers import VenueOrderId
from nautilus_trader.model.instruments.base import Instrument
from nautilus_trader.model.instruments.synthetic import SyntheticInstrument
from nautilus_trader.model.objects import Currency
from nautilus_trader.model.objects import Money
from nautilus_trader.model.orders.base import Order
from nautilus_trader.model.orders.list import OrderList
from nautilus_trader.model.position import Position
from nautilus_trader.trading.strategy import Strategy

class Cache(CacheFacade):
    """
    Provides a common object cache for market and execution related data.

    Parameters
    ----------
    database : CacheDatabaseFacade, optional
    The database adapter for the cache. If ``None`` then will bypass persistence.
    config : CacheConfig, optional
    The cache configuration.

    Raises
    ------
    TypeError
    If `config` is not of type `CacheConfig`.
    """
    def __init__(self, CacheDatabaseFacade database: CacheDatabaseFacade | None = None, config: CacheConfig | None = None) -> None: ...
    @property
    def has_backing(self) -> bool:
        """If the cache has a database backing."""
    @property
    def persist_account_events(self) -> bool:
        """If account state events are written to the backing database."""
    @property
    def tick_capacity(self) -> int:
        """The caches tick capacity."""
    @property
    def bar_capacity(self) -> int:
        """The caches bar capacity."""
    def set_specific_venue(self, venue: Venue) -> None:
        """
        Set a specific venue for the cache to use for account lookups.

        Primarily for Interactive Brokers, a multi-venue brokerage where account
        updates are not tied to a single venue.

        Parameters
        ----------
        venue : Venue
        The specific venue to set.
        """
    def cache_all(self) -> None:
        """
        Clears and loads the currencies, instruments, synthetics, accounts, orders, and positions.
        from the cache database.
        """
    def cache_general(self) -> None:
        """
        Clear the current general cache and load the general objects from the
        cache database.
        """
    def cache_currencies(self) -> None:
        """
        Clear the current currencies cache and load currencies from the cache
        database.
        """
    def cache_instruments(self) -> None:
        """
        Clear the current instruments cache and load instruments from the cache
        database.
        """
    def cache_synthetics(self) -> None:
        """
        Clear the current synthetic instruments cache and load synthetic instruments from the cache
        database.
        """
    def cache_accounts(self) -> None:
        """
        Clear the current accounts cache and load accounts from the cache
        database.
        """
    def cache_orders(self) -> None:
        """Clear the current orders cache and load orders from the cache database."""
    def cache_order_lists(self) -> None:
        """Clear the current order lists cache and load order lists using cached orders."""
    def cache_positions(self) -> None:
        """
        Clear the current positions cache and load positions from the cache
        database.
        """
    def build_index(self) -> None:
        """Build the cache index from objects currently held in memory."""
    def check_integrity(self) -> bool:
        """
        Check integrity of data within the cache.

        All data should be loaded from the database prior to this call. If an
        error is found then a log error message will also be produced.

        Returns
        -------
        bool
        True if checks pass, else False.
        """
    def check_residuals(self) -> bool:
        """
        Check for any residual open state and log warnings if any are found.

        'Open state' is considered to be open orders and open positions.

        Returns
        -------
        bool
        True if residuals exist, else False.
        """
    def purge_closed_orders(self, ts_now: int, buffer_secs: int = ..., purge_from_database: bool = ...) -> None:
        """
        Purge all closed orders from the cache.

        Parameters
        ----------
        ts_now : uint64_t
        The current UNIX timestamp (nanoseconds).
        buffer_secs : uint64_t, default 0
        The purge buffer (seconds) from when the order was closed.
        Only orders that have been closed for at least this amount of time will be purged.
        A value of 0 means purge all closed orders regardless of when they were closed.
        purge_from_database : bool, default False
        If purging operations will also delete from the backing database, in addition to the cache.
        """
    def purge_closed_positions(self, ts_now: int, buffer_secs: int = ..., purge_from_database: bool = ...) -> None:
        """
        Purge all closed positions from the cache.

        Parameters
        ----------
        ts_now : uint64_t
        The current UNIX timestamp (nanoseconds).
        buffer_secs : uint64_t, default 0
        The purge buffer (seconds) from when the position was closed.
        Only positions that have been closed for at least this amount of time will be purged.
        A value of 0 means purge all closed positions regardless of when they were closed.
        purge_from_database : bool, default False
        If purging operations will also delete from the backing database, in addition to the cache.
        """
    def purge_order(self, client_order_id: ClientOrderId, purge_from_database: bool = ...) -> None:
        """
        Purge the order for the given client order ID from the cache (if found).

        For safety, an order is prevented from being purged if it's open.

        Parameters
        ----------
        client_order_id : ClientOrderId
        The client order ID to purge.
        purge_from_database : bool, default False
        If purging operations will also delete from the backing database, in addition to the cache.
        """
    def purge_position(self, position_id: PositionId, purge_from_database: bool = ...) -> None:
        """
        Purge the position for the given position ID from the cache (if found).

        For safety, a position is prevented from being purged if it's open.

        Parameters
        ----------
        position_id : PositionId
        The position ID to purge.
        purge_from_database : bool, default False
        If purging operations will also delete from the backing database, in addition to the cache.
        """
    def purge_account_events(self, ts_now: int, lookback_secs: int = ..., purge_from_database: bool = ...) -> None:
        """
        Purge all account state events which are outside the lookback window.

        Parameters
        ----------
        ts_now : uint64_t
        The current UNIX timestamp (nanoseconds).
        lookback_secs : uint64_t, default 0
        The purge lookback window (seconds) from when the account state event occurred.
        Only events which are outside the lookback window will be purged.
        A value of 0 means purge all account state events.
        purge_from_database : bool, default False
        If purging operations will also delete from the backing database, in addition to the cache.
        """
    def clear_index(self) -> None: ...
    def reset(self) -> None:
        """
        Reset the cache.

        All stateful fields are reset to their initial value.
        """
    def dispose(self) -> None:
        """Dispose of the cache which will close any underlying database adapter."""
    def flush_db(self) -> None:
        """
        Flush the caches database which permanently removes all persisted data.

        Warnings
        --------
        Permanent data loss.
        """
    def calculate_unrealized_pnl(self, position: Position) -> Money: ...
    def get_mark_xrate(self, from_currency: Currency, to_currency: Currency) -> Any:
        """
        Return the exchange rate based on mark price.

        Will return ``None`` if an exchange rate has not been set.

        Parameters
        ----------
        from_currency : Currency
        The currency to convert from.
        to_currency : Currency
        The currency to convert to.

        Returns
        -------
        float or ``None``
        """
    def set_mark_xrate(self, from_currency: Currency, to_currency: Currency, xrate: float) -> None:
        """
        Set the exchange rate based on mark price.

        Will also set the inverse xrate automatically.

        Parameters
        ----------
        from_currency : Currency
        The base currency for the exchange rate to set.
        to_currency : Currency
        The quote currency for the exchange rate to set.
        xrate : double
        The exchange rate based on mark price.

        Raises
        ------
        ValueError
        If `xrate` is zero.
        """
    def clear_mark_xrate(self, from_currency: Currency, to_currency: Currency) -> None:
        """
        Clear the exchange rate based on mark price.

        Parameters
        ----------
        from_currency : Currency
        The base currency for the exchange rate to clear.
        to_currency : Currency
        The quote currency for the exchange rate to clear.
        """
    def clear_mark_xrates(self) -> None:
        """Clear the exchange rates based on mark price."""
    def load_instrument(self, instrument_id: InstrumentId) -> Instrument:
        """
        Load the instrument associated with the given instrument ID (if found).

        Parameters
        ----------
        instrument_id : InstrumentId
        The instrument ID to load.

        Returns
        -------
        Instrument or ``None``
        """
    def load_synthetic(self, instrument_id: InstrumentId) -> SyntheticInstrument:
        """
        Load the synthetic instrument associated with the given `instrument_id` (if found).

        Parameters
        ----------
        instrument_id : InstrumentId
        The synthetic instrument ID to load.

        Returns
        -------
        SyntheticInstrument or ``None``

        Raises
        ------
        ValueError
        If `instrument_id` is not a synthetic instrument ID.
        """
    def load_account(self, account_id: AccountId) -> Account:
        """
        Load the account associated with the given account_id (if found).

        Parameters
        ----------
        account_id : AccountId
        The account ID to load.

        Returns
        -------
        Account or ``None``
        """
    def load_order(self, order_id: ClientOrderId) -> Order:
        """
        Load the order associated with the given ID (if found).

        Parameters
        ----------
        client_order_id : ClientOrderId
        The client order ID to load.

        Returns
        -------
        Order or ``None``
        """
    def load_position(self, position_id: PositionId) -> Position:
        """
        Load the position associated with the given ID (if found).

        Parameters
        ----------
        position_id : PositionId
        The position ID to load.

        Returns
        -------
        Position or ``None``
        """
    def load_actor(self, actor: Actor) -> None:
        """
        Load the state dictionary into the given actor.

        Parameters
        ----------
        actor : Actor
        The actor to load.
        """
    def load_strategy(self, strategy: Strategy) -> None:
        """
        Load the state dictionary into the given strategy.

        Parameters
        ----------
        strategy : Strategy
        The strategy to load.
        """
    def add_order_book(self, order_book: OrderBook) -> None:
        """
        Add the given order book to the cache.

        Parameters
        ----------
        order_book : OrderBook
        The order book to add.
        """
    def add_own_order_book(self, own_order_book: Any) -> None:
        """
        Add the given own order book to the cache.

        Parameters
        ----------
        own_order_book : nautilus_pyo3.OwnOrderBook
        The own order book to add.
        """
    def add_quote_tick(self, tick: QuoteTick) -> None:
        """
        Add the given quote tick to the cache.

        Parameters
        ----------
        tick : QuoteTick
        The tick to add.
        """
    def add_trade_tick(self, tick: TradeTick) -> None:
        """
        Add the given trade tick to the cache.

        Parameters
        ----------
        tick : TradeTick
        The tick to add.
        """
    def add_mark_price(self, mark_price: MarkPriceUpdate) -> None:
        """
        Add the given mark price update to the cache.

        Parameters
        ----------
        mark_price : MarkPriceUpdate
        The mark price update to add.
        """
    def add_index_price(self, index_price: IndexPriceUpdate) -> None:
        """
        Add the given index price update to the cache.

        Parameters
        ----------
        index_price : IndexPriceUpdate
        The index price update to add.
        """
    def add_funding_rate(self, funding_rate: FundingRateUpdate) -> None:
        """
        Add the given funding rate update to the cache.

        Parameters
        ----------
        funding_rate : FundingRateUpdate
        The funding rate update to add.
        """
    def add_bar(self, bar: Bar) -> None:
        """
        Add the given bar to the cache.

        Parameters
        ----------
        bar : Bar
        The bar to add.
        """
    def add_quote_ticks(self, ticks: list) -> None:
        """
        Add the given quotes to the cache.

        Parameters
        ----------
        ticks : list[QuoteTick]
        The ticks to add.
        """
    def add_trade_ticks(self, ticks: list) -> None:
        """
        Add the given trades to the cache.

        Parameters
        ----------
        ticks : list[TradeTick]
        The ticks to add.
        """
    def add_bars(self, bars: list) -> None:
        """
        Add the given bars to the cache.

        Parameters
        ----------
        bars : list[Bar]
        The bars to add.
        """
    def add_currency(self, currency: Currency) -> None:
        """
        Add the given currency to the cache.

        Parameters
        ----------
        currency : Currency
        The currency to add.
        """
    def add_instrument(self, instrument: Instrument) -> None:
        """
        Add the given instrument to the cache.

        Will also add the instrument's currencies (base, quote, settlement) to the cache.

        Parameters
        ----------
        instrument : Instrument
        The instrument to add.
        """
    def add_synthetic(self, synthetic: SyntheticInstrument) -> None:
        """
        Add the given synthetic instrument to the cache.

        Parameters
        ----------
        synthetic : SyntheticInstrument
        The synthetic instrument to add.
        """
    def add_account(self, account: Account) -> None:
        """
        Add the given account to the cache.

        Parameters
        ----------
        account : Account
        The account to add.

        Raises
        ------
        ValueError
        If `account_id` is already contained in the cache.
        """
    def add_venue_order_id(self, client_order_id: ClientOrderId, venue_order_id: VenueOrderId, overwrite: bool = ...) -> None:
        """
        Index the given client order ID with the given venue order ID.

        Parameters
        ----------
        client_order_id : ClientOrderId
        The client order ID to index.
        venue_order_id : VenueOrderId
        The venue order ID to index.
        overwrite : bool, default False
        If the venue order ID will 'overwrite' any existing indexing and replace
        it in the cache. This is currently used for updated orders where the venue
        order ID may change.

        Raises
        ------
        ValueError
        If `overwrite` is False and the `client_order_id` is already indexed with a different `venue_order_id`.
        """
    def add_order(self, order: Order, position_id: PositionId = ..., client_id: ClientId = ..., overwrite: bool = ...) -> None:
        """
        Add the given order to the cache indexed with the given position
        ID.

        Parameters
        ----------
        order : Order
        The order to add.
        position_id : PositionId, optional
        The position ID to index for the order.
        client_id : ClientId, optional
        The execution client ID for order routing.
        overwrite : bool, default False
        If the added order should 'overwrite' any existing order and replace
        it in the cache. This is currently used for emulated orders which are
        being released and transformed into another type.

        Raises
        ------
        ValueError
        If `order.client_order_id` is already contained in the cache.
        """
    def add_order_list(self, order_list: OrderList) -> None:
        """
        Add the given order list to the cache.

        Parameters
        ----------
        order_list : OrderList
        The order_list to add.

        Raises
        ------
        ValueError
        If `order_list.id` is already contained in the cache.
        """
    def add_position_id(self, position_id: PositionId, venue: Venue, client_order_id: ClientOrderId, strategy_id: StrategyId) -> None:
        """
        Index the given position ID with the other given IDs.

        Parameters
        ----------
        position_id : PositionId
        The position ID to index.
        venue : Venue
        The venue ID to index with the position ID.
        client_order_id : ClientOrderId
        The client order ID to index with the position ID.
        strategy_id : StrategyId
        The strategy ID to index with the position ID.
        """
    def add_position(self, position: Position, oms_type: OmsType) -> None:
        """
        Add the given position to the cache.

        Parameters
        ----------
        position : Position
        The position to add.
        oms_type : OmsType
        The order management system type for the position.

        Raises
        ------
        ValueError
        If `oms_type` is ``HEDGING`` and a virtual `position.id` is already contained in the cache.
        """
    def snapshot_position(self, position: Position) -> None:
        """
        Snapshot the given position in its current state.

        The position ID will be appended with a UUID v4 string.

        Parameters
        ----------
        position : Position
        The position to snapshot.
        """
    def snapshot_position_state(self, position: Position, ts_snapshot: int, unrealized_pnl: Money = ..., open_only: bool = ...) -> None:
        """
        Snapshot the state dictionary for the given `position`.

        This method will persist to the backing cache database.

        Parameters
        ----------
        position : Position
        The position to snapshot the state for.
        ts_snapshot : uint64_t
        UNIX timestamp (nanoseconds) when the snapshot was taken.
        unrealized_pnl : Money, optional
        The current unrealized PnL for the position.
        open_only : bool, default True
        If only open positions should be snapshot, this flag helps to avoid race conditions
        where a position is snapshot when no longer open.
        """
    def snapshot_order_state(self, order: Order) -> None:
        """
        Snapshot the state dictionary for the given `order`.

        This method will persist to the backing cache database.

        Parameters
        ----------
        order : Order
        The order to snapshot the state for.
        """
    def update_account(self, account: Account) -> None:
        """
        Update the given account in the cache.

        Parameters
        ----------
        account : The account to update (from last event).
        """
    def update_order(self, order: Order) -> None:
        """
        Update the given order in the cache.

        Parameters
        ----------
        order : Order
        The order to update (from last event).
        """
    def update_order_pending_cancel_local(self, order: Order) -> None:
        """
        Update the given `order` as pending cancel locally.

        Parameters
        ----------
        order : Order
        The order to update.
        """
    def update_own_order_book(self, order: Order) -> None:
        """
        Update the own order book for the given order.

        Orders without prices (MARKET, etc.) are skipped as they cannot be
        represented in own books.

        Parameters
        ----------
        order : Order
        The order to update.
        """
    def update_position(self, position: Position) -> None:
        """
        Update the given position in the cache.

        Parameters
        ----------
        position : Position
        The position to update (from last event).
        """
    def update_actor(self, actor: Actor) -> None:
        """
        Update the given actor state in the cache.

        Parameters
        ----------
        actor : Actor
        The actor to update.
        """
    def update_strategy(self, strategy: Strategy) -> None:
        """
        Update the given strategy state in the cache.

        Parameters
        ----------
        strategy : Strategy
        The strategy to update.
        """
    def delete_actor(self, actor: Actor) -> None:
        """
        Delete the given actor from the cache.

        Parameters
        ----------
        actor : Actor
        The actor to deregister.

        Raises
        ------
        ValueError
        If `actor` is not contained in the actors index.
        """
    def delete_strategy(self, strategy: Strategy) -> None:
        """
        Delete the given strategy from the cache.

        Parameters
        ----------
        strategy : Strategy
        The strategy to deregister.

        Raises
        ------
        ValueError
        If `strategy` is not contained in the strategies index.
        """
    def heartbeat(self, timestamp: datetime) -> None:
        """
        Add a heartbeat at the given `timestamp`.

        Parameters
        ----------
        timestamp : datetime
        The timestamp for the heartbeat.
        """
    def force_remove_from_own_order_book(self, client_order_id: ClientOrderId) -> None:
        """
        Force removal of an order from own order books and clean up all indexes.

        This method is used when order.apply() fails and we need to ensure terminal
        orders are properly cleaned up from own books and all relevant indexes.
        Replicates the index cleanup that update_order performs for closed orders.

        Parameters
        ----------
        client_order_id : ClientOrderId
        The client order ID to remove.
        """
    def audit_own_order_books(self) -> None:
        """
        Audit all own order books against open and inflight order indexes.

        Ensures closed orders are removed from own order books. This includes both
        orders tracked in _index_orders_open (ACCEPTED, TRIGGERED, PENDING_*, PARTIALLY_FILLED)
        and _index_orders_inflight (INITIALIZED, SUBMITTED) to prevent false positives
        during venue latency windows.

        Logs all failures as errors.
        """
    def bar_types(self, instrument_id: InstrumentId = ..., price_type: Any = ..., aggregation_source: Any = ...) -> list:
        """
        Return all bar types with the given query filters.

        If a filter parameter is ``None``, then no filtering occurs for that parameter.

        Parameters
        ----------
        instrument_id : InstrumentId, optional
        The instrument ID query filter.
        price_type : PriceType, optional
        The price type query filter.
        aggregation_source : AggregationSource, optional
        The aggregation source query filter.

        Returns
        -------
        list[BarType]
        """

# -------------------------------------------------------------------------------------------------
#  Auto-generated stub for nautilus_trader.data.engine
#  Do not edit manually — regenerate with: python scripts/generate_stubs.py
# -------------------------------------------------------------------------------------------------

from __future__ import annotations

from nautilus_trader.persistence.catalog import ParquetDataCatalog
from typing import Any
from nautilus_trader.data.config import DataEngineConfig
from typing import Any
from datetime import datetime

from nautilus_trader.cache.cache import Cache
from nautilus_trader.common.component import Component
from nautilus_trader.common.component import TimeEvent
from nautilus_trader.common.data_topics import TopicCache
from nautilus_trader.core.data import Data
from nautilus_trader.model.enums import BookType
from nautilus_trader.core.uuid import UUID4
from nautilus_trader.data.aggregation import BarAggregator
from nautilus_trader.data.aggregation import SpreadQuoteAggregator
from nautilus_trader.data.client import DataClient
from nautilus_trader.data.client import MarketDataClient
from nautilus_trader.data.messages import DataCommand
from nautilus_trader.data.messages import DataResponse
from nautilus_trader.data.messages import RequestBars
from nautilus_trader.data.messages import RequestData
from nautilus_trader.data.messages import RequestFundingRates
from nautilus_trader.data.messages import RequestInstrument
from nautilus_trader.data.messages import RequestInstruments
from nautilus_trader.data.messages import RequestJoin
from nautilus_trader.data.messages import RequestOrderBookDeltas
from nautilus_trader.data.messages import RequestOrderBookDepth
from nautilus_trader.data.messages import RequestOrderBookSnapshot
from nautilus_trader.data.messages import RequestQuoteTicks
from nautilus_trader.data.messages import RequestTradeTicks
from nautilus_trader.data.messages import SubscribeBars
from nautilus_trader.data.messages import SubscribeData
from nautilus_trader.data.messages import SubscribeFundingRates
from nautilus_trader.data.messages import SubscribeIndexPrices
from nautilus_trader.data.messages import SubscribeInstrument
from nautilus_trader.data.messages import SubscribeInstrumentClose
from nautilus_trader.data.messages import SubscribeInstruments
from nautilus_trader.data.messages import SubscribeInstrumentStatus
from nautilus_trader.data.messages import SubscribeMarkPrices
from nautilus_trader.data.messages import SubscribeOrderBook
from nautilus_trader.data.messages import SubscribeQuoteTicks
from nautilus_trader.data.messages import SubscribeTradeTicks
from nautilus_trader.data.messages import UnsubscribeBars
from nautilus_trader.data.messages import UnsubscribeData
from nautilus_trader.data.messages import UnsubscribeFundingRates
from nautilus_trader.data.messages import UnsubscribeIndexPrices
from nautilus_trader.data.messages import UnsubscribeInstrument
from nautilus_trader.data.messages import UnsubscribeInstrumentClose
from nautilus_trader.data.messages import UnsubscribeInstruments
from nautilus_trader.data.messages import UnsubscribeInstrumentStatus
from nautilus_trader.data.messages import UnsubscribeMarkPrices
from nautilus_trader.data.messages import UnsubscribeOrderBook
from nautilus_trader.data.messages import UnsubscribeQuoteTicks
from nautilus_trader.data.messages import UnsubscribeTradeTicks
from nautilus_trader.model.data import Bar
from nautilus_trader.model.data import BarType
from nautilus_trader.model.data import CustomData
from nautilus_trader.model.data import FundingRateUpdate
from nautilus_trader.model.data import IndexPriceUpdate
from nautilus_trader.model.data import InstrumentClose
from nautilus_trader.model.data import InstrumentStatus
from nautilus_trader.model.data import MarkPriceUpdate
from nautilus_trader.model.data import OrderBookDelta
from nautilus_trader.model.data import OrderBookDeltas
from nautilus_trader.model.data import OrderBookDepth10
from nautilus_trader.model.data import QuoteTick
from nautilus_trader.model.data import TradeTick
from nautilus_trader.model.identifiers import ClientId
from nautilus_trader.model.identifiers import InstrumentId
from nautilus_trader.model.identifiers import Venue
from nautilus_trader.model.instruments.base import Instrument
from nautilus_trader.model.instruments.synthetic import SyntheticInstrument
from nautilus_trader.common.component import Clock
from nautilus_trader.common.component import MessageBus
from nautilus_trader.data.engine import SnapshotInfo

class DataEngine(Component):
    """
    Provides a high-performance data engine for managing many `DataClient`
    instances, for the asynchronous ingest of data.

    Parameters
    ----------
    msgbus : MessageBus
    The message bus for the engine.
    cache : Cache
    The cache for the engine.
    clock : Clock
    The clock for the engine.
    config : DataEngineConfig, optional
    The configuration for the instance.
    """
    def __init__(self, msgbus: MessageBus, cache: Cache, clock: Clock, config: DataEngineConfig | None = None) -> None: ...
    @property
    def debug(self) -> bool:
        """If debug mode is active (will provide extra debug logging)."""
    @property
    def command_count(self) -> int:
        """The total count of data commands received by the engine."""
    @property
    def request_count(self) -> int:
        """The total count of data requests received by the engine."""
    @property
    def response_count(self) -> int:
        """The total count of data responses received by the engine."""
    @property
    def data_count(self) -> int:
        """The total count of data stream objects received by the engine."""
    @property
    def registered_clients(self) -> list[ClientId]:
        """
        Return the execution clients registered with the engine.

        Returns
        -------
        list[ClientId]
        """
    @property
    def default_client(self) -> ClientId | None:
        """
        Return the default data client registered with the engine.

        Returns
        -------
        ClientId or ``None``
        """
    @property
    def routing_map(self) -> dict[Venue, DataClient]:
        """
        Return the default data client registered with the engine.

        Returns
        -------
        ClientId or ``None``
        """
    def check_connected(self) -> bool:
        """
        Check all of the engines clients are connected.

        Returns
        -------
        bool
        True if all clients connected, else False.
        """
    def check_disconnected(self) -> bool:
        """
        Check all of the engines clients are disconnected.

        Returns
        -------
        bool
        True if all clients disconnected, else False.
        """
    def get_external_client_ids(self) -> set[ClientId]:
        """
        Returns the configured external client order IDs.

        Returns
        -------
        set[ClientId]
        """
    def register_client(self, client: DataClient) -> None:
        """
        Register the given data client with the data engine.

        Parameters
        ----------
        client : DataClient
        The client to register.

        Raises
        ------
        ValueError
        If `client` is already registered.
        """
    def register_default_client(self, client: DataClient) -> None:
        """
        Register the given client as the default routing client (when a specific
        venue routing cannot be found).

        Any existing default routing client will be overwritten.

        Parameters
        ----------
        client : DataClient
        The client to register.
        """
    def register_venue_routing(self, client: DataClient, venue: Venue) -> None:
        """
        Register the given client to route messages to the given venue.

        Any existing client in the routing map for the given venue will be
        overwritten.

        Parameters
        ----------
        venue : Venue
        The venue to route messages to.
        client : DataClient
        The client for the venue routing.
        """
    def deregister_client(self, client: DataClient) -> None:
        """
        Deregister the given data client from the data engine.

        Parameters
        ----------
        client : DataClient
        The data client to deregister.
        """
    def subscribed_custom_data(self) -> list:
        """
        Return the custom data types subscribed to.

        Returns
        -------
        list[DataType]
        """
    def subscribed_instruments(self) -> list:
        """
        Return the instruments subscribed to.

        Returns
        -------
        list[InstrumentId]
        """
    def subscribed_order_book_deltas(self) -> list:
        """
        Return the order book delta instruments subscribed to.

        Returns
        -------
        list[InstrumentId]
        """
    def subscribed_order_book_depth(self) -> list:
        """
        Return the order book depth instruments subscribed to.

        Returns
        -------
        list[InstrumentId]
        """
    def subscribed_quote_ticks(self) -> list:
        """
        Return the quote tick instruments subscribed to.

        Returns
        -------
        list[InstrumentId]
        """
    def subscribed_trade_ticks(self) -> list:
        """
        Return the trade tick instruments subscribed to.

        Returns
        -------
        list[InstrumentId]
        """
    def subscribed_mark_prices(self) -> list:
        """
        Return the mark price update instruments subscribed to.

        Returns
        -------
        list[InstrumentId]
        """
    def subscribed_index_prices(self) -> list:
        """
        Return the index price update instruments subscribed to.

        Returns
        -------
        list[InstrumentId]
        """
    def subscribed_funding_rates(self) -> list:
        """
        Return the funding rate update instruments subscribed to.

        Returns
        -------
        list[InstrumentId]
        """
    def subscribed_bars(self) -> list:
        """
        Return the bar types subscribed to.

        Returns
        -------
        list[BarType]
        """
    def subscribed_instrument_status(self) -> list:
        """
        Return the status update instruments subscribed to.

        Returns
        -------
        list[InstrumentId]
        """
    def subscribed_instrument_close(self) -> list:
        """
        Return the close price instruments subscribed to.

        Returns
        -------
        list[InstrumentId]
        """
    def subscribed_synthetic_quotes(self) -> list:
        """
        Return the synthetic instrument quotes subscribed to.

        Returns
        -------
        list[InstrumentId]
        """
    def subscribed_synthetic_trades(self) -> list:
        """
        Return the synthetic instrument trades subscribed to.

        Returns
        -------
        list[InstrumentId]
        """
    def stop_clients(self) -> None:
        """Stop the registered clients."""
    def execute(self, command: DataCommand) -> None:
        """
        Execute the given data command.

        Parameters
        ----------
        command : DataCommand
        The command to execute.
        """
    def process(self, data: Data, historical: bool = ...) -> None:
        """
        Process the given data.

        Parameters
        ----------
        data : Data
        The data to process.
        """
    def process_historical(self, data: Data) -> None:
        """
        Process historical data.

        Parameters
        ----------
        data : Data
        The historical data to process.
        """
    def request(self, request: RequestData) -> None:
        """
        Handle the given request.

        Parameters
        ----------
        request : RequestData
        The request to handle.
        """
    def response(self, response: DataResponse) -> None:
        """
        Handle the given response.

        Parameters
        ----------
        response : DataResponse
        The response to handle.
        """
    def connect(self) -> None:
        """Connect the engine by calling connect on all registered clients."""
    def disconnect(self) -> None:
        """Disconnect the engine by calling disconnect on all registered clients."""
    def register_catalog(self, catalog: ParquetDataCatalog, name: str = ...) -> None:
        """
        Register the given data catalog with the engine.

        Parameters
        ----------
        catalog : ParquetDataCatalog
        The data catalog to register.
        name : str, default 'catalog_0'
        The name of the catalog to register.
        """

class SnapshotInfo:
    ...

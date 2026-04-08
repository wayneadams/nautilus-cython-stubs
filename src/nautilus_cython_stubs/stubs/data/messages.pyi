# -------------------------------------------------------------------------------------------------
#  Auto-generated stub for nautilus_trader.data.messages
#  Do not edit manually — regenerate with: python scripts/generate_stubs.py
# -------------------------------------------------------------------------------------------------

from __future__ import annotations

from typing import Any
from typing import Callable
from typing import Any, Callable
from datetime import datetime

from nautilus_trader.core.message import Command
from nautilus_trader.core.message import Request
from nautilus_trader.core.message import Response
from nautilus_trader.model.enums import BookType
from nautilus_trader.model.data import BarType
from nautilus_trader.model.data import DataType
from nautilus_trader.model.identifiers import ClientId
from nautilus_trader.model.identifiers import InstrumentId
from nautilus_trader.model.identifiers import Venue
from nautilus_trader.core.uuid import UUID4

class DataCommand(Command):
    """
    The base class for all data commands.

    Parameters
    ----------
    data_type : type
    The data type for the command.
    client_id : ClientId or ``None``
    The data client ID for the command.
    venue : Venue or ``None``
    The venue for the command.
    command_id : UUID4
    The command ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object], optional
    Additional parameters for the command.

    Raises
    ------
    ValueError
    If both `client_id` and `venue` are both ``None`` (not enough routing info).

    Warnings
    --------
    This class should not be used directly, but through a concrete subclass.
    """
    def __init__(self, data_type: DataType, ClientId client_id: ClientId | None, Venue venue: Venue | None, command_id: UUID4, ts_init: int, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...
    @property
    def client_id(self) -> ClientId | None:
        """The data client ID for the command."""
    @property
    def venue(self) -> Venue | None:
        """The venue for the command."""
    @property
    def data_type(self) -> DataType:
        """The command data type."""
    @property
    def params(self) -> dict[str, Any] | None:
        """Additional specific parameters for the command."""

class SubscribeData(DataCommand):
    """
    Represents a command to subscribe to data.

    Parameters
    ----------
    data_type : type
    The data type for the subscription.
    instrument_id : InstrumentId
    The instrument ID for the subscription.
    client_id : ClientId or ``None``
    The data client ID for the command.
    venue : Venue or ``None``
    The venue for the command.
    command_id : UUID4
    The command ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object], optional
    Additional parameters for the subscription.

    Raises
    ------
    ValueError
    If both `client_id` and `venue` are both ``None`` (not enough routing info).
    """
    def __init__(self, data_type: DataType, InstrumentId instrument_id: InstrumentId | None, ClientId client_id: ClientId | None, Venue venue: Venue | None, command_id: UUID4, ts_init: int, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    @property
    def instrument_id(self) -> InstrumentId | None:
        """The instrument ID for the subscription."""
    def to_request(self, datetime start: datetime | None, datetime end: datetime | None, callback: Callable[[Any], None] | None) -> RequestData:
        """
        Convert this subscribe message to a request message.

        Parameters
        ----------
        start : datetime
        The start datetime (UTC) of request time range (inclusive).
        end : datetime
        The end datetime (UTC) of request time range.
        The inclusiveness depends on individual data client implementation.
        callback : Callable[[Any], None]
        The delegate to call with the data.

        Returns
        -------
        RequestQuoteTicks
        The converted request message.
        """

class SubscribeInstruments(SubscribeData):
    """
    Represents a command to subscribe to all instruments of a venue.

    Parameters
    ----------
    client_id : ClientId or ``None``
    The data client ID for the command.
    venue : Venue or ``None``
    The venue for the command.
    command_id : UUID4
    The command ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object], optional
    Additional parameters for the subscription.

    Raises
    ------
    ValueError
    If both `client_id` and `venue` are both ``None`` (not enough routing info).
    """
    def __init__(self, ClientId client_id: ClientId | None, Venue venue: Venue | None, command_id: UUID4, ts_init: int, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...
    def to_request(self, datetime start: datetime | None, datetime end: datetime | None, callback: Callable[[Any], None] | None) -> RequestInstruments:
        """
        Convert this subscribe message to a request message.

        Parameters
        ----------
        start : datetime
        The start datetime (UTC) of request time range (inclusive).
        end : datetime
        The end datetime (UTC) of request time range.
        The inclusiveness depends on individual data client implementation.
        callback : Callable[[Any], None]
        The delegate to call with the data.

        Returns
        -------
        RequestInstruments
        The converted request message.
        """

class SubscribeInstrument(SubscribeData):
    """
    Represents a command to subscribe to an instrument.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the subscription.
    client_id : ClientId or ``None``
    The data client ID for the command.
    venue : Venue or ``None``
    The venue for the command.
    command_id : UUID4
    The command ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object], optional
    Additional parameters for the subscription.

    Raises
    ------
    ValueError
    If both `client_id` and `venue` are both ``None`` (not enough routing info).
    """
    def __init__(self, instrument_id: InstrumentId, ClientId client_id: ClientId | None, Venue venue: Venue | None, command_id: UUID4, ts_init: int, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...

class SubscribeOrderBook(SubscribeData):
    """
    Represents a command to subscribe to order book deltas for an instrument.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the subscription.
    data_type : DataType, {``OrderBookDeltas``, ``OrderBookDepth10``}
    The data type for book updates.
    book_type : BookType
    The order book type.
    client_id : ClientId or ``None``
    The data client ID for the command.
    venue : Venue or ``None``
    The venue for the command.
    command_id : UUID4
    The command ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    depth : int, optional, default 0
    The maximum depth for the subscription.
    managed: bool, optional, default True
    If an order book should be managed by the data engine based on the subscribed feed.
    interval_ms : int, default 0 (no interval snapshots)
    The interval (milliseconds) between snapshots.
    params : dict[str, object], optional
    Additional parameters for the subscription.

    Raises
    ------
    ValueError
    If both `client_id` and `venue` are both ``None`` (not enough routing info).
    ValueError
    If `interval_ms` is negative (< 0).
    """
    def __init__(self, instrument_id: InstrumentId, book_data_type: type, book_type: BookType, ClientId client_id: ClientId | None, Venue venue: Venue | None, command_id: UUID4, ts_init: int, depth: int = 0, managed: bool = True, interval_ms: int = 0, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...
    @property
    def book_type(self) -> BookType:
        """The order book type."""
    @property
    def depth(self) -> int:
        """The maximum depth for the subscription."""
    @property
    def managed(self) -> bool:
        """If an order book should be managed by the data engine based on the subscribed feed."""
    @property
    def interval_ms(self) -> int:
        """The order book snapshot interval in milliseconds (must be positive for snapshots)."""
    def to_request(self, datetime start: datetime | None, datetime end: datetime | None, callback: Callable[[Any], None] | None) -> RequestOrderBookDepth | RequestOrderBookDeltas:
        """
        Convert this subscribe message to a request message.

        Parameters
        ----------
        start : datetime
        The start datetime (UTC) of request time range (inclusive).
        end : datetime
        The end datetime (UTC) of request time range.
        The inclusiveness depends on individual data client implementation.
        callback : Callable[[Any], None]
        The delegate to call with the data.

        Returns
        -------
        RequestOrderBookDepth | RequestOrderBookDeltas
        The converted request message.

        Raises
        ------
        ValueError
        If the data type is neither OrderBookDepth10 nor OrderBookDelta.
        """

class SubscribeQuoteTicks(SubscribeData):
    """
    Represents a command to subscribe to quote ticks.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the subscription.
    client_id : ClientId or ``None``
    The data client ID for the command.
    venue : Venue or ``None``
    The venue for the command.
    command_id : UUID4
    The command ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object], optional
    Additional parameters for the subscription.

    Raises
    ------
    ValueError
    If both `client_id` and `venue` are both ``None`` (not enough routing info).
    """
    def __init__(self, instrument_id: InstrumentId, ClientId client_id: ClientId | None, Venue venue: Venue | None, command_id: UUID4, ts_init: int, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...
    def to_request(self, datetime start: datetime | None, datetime end: datetime | None, callback: Callable[[Any], None] | None) -> RequestQuoteTicks:
        """
        Convert this subscribe message to a request message.

        Parameters
        ----------
        start : datetime
        The start datetime (UTC) of request time range (inclusive).
        end : datetime
        The end datetime (UTC) of request time range.
        The inclusiveness depends on individual data client implementation.
        callback : Callable[[Any], None]
        The delegate to call with the data.

        Returns
        -------
        RequestQuoteTicks
        The converted request message.
        """

class SubscribeTradeTicks(SubscribeData):
    """
    Represents a command to subscribe to trade ticks.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the subscription.
    client_id : ClientId or ``None``
    The data client ID for the command.
    venue : Venue or ``None``
    The venue for the command.
    command_id : UUID4
    The command ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object], optional
    Additional parameters for the subscription.

    Raises
    ------
    ValueError
    If both `client_id` and `venue` are both ``None`` (not enough routing info).
    """
    def __init__(self, instrument_id: InstrumentId, ClientId client_id: ClientId | None, Venue venue: Venue | None, command_id: UUID4, ts_init: int, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...
    def to_request(self, datetime start: datetime | None, datetime end: datetime | None, callback: Callable[[Any], None] | None) -> RequestTradeTicks:
        """
        Convert this subscribe message to a request message.

        Parameters
        ----------
        start : datetime
        The start datetime (UTC) of request time range (inclusive).
        end : datetime
        The end datetime (UTC) of request time range.
        The inclusiveness depends on individual data client implementation.
        callback : Callable[[Any], None]
        The delegate to call with the data.

        Returns
        -------
        RequestTradeTicks
        The converted request message.
        """

class SubscribeMarkPrices(SubscribeData):
    """
    Represents a command to subscribe to mark prices.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the subscription.
    client_id : ClientId or ``None``
    The data client ID for the command.
    venue : Venue or ``None``
    The venue for the command.
    command_id : UUID4
    The command ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object], optional
    Additional parameters for the subscription.

    Raises
    ------
    ValueError
    If both `client_id` and `venue` are both ``None`` (not enough routing info).
    """
    def __init__(self, instrument_id: InstrumentId, ClientId client_id: ClientId | None, Venue venue: Venue | None, command_id: UUID4, ts_init: int, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...

class SubscribeIndexPrices(SubscribeData):
    """
    Represents a command to subscribe to index prices.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the subscription.
    client_id : ClientId or ``None``
    The data client ID for the command.
    venue : Venue or ``None``
    The venue for the command.
    command_id : UUID4
    The command ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object], optional
    Additional parameters for the subscription.

    Raises
    ------
    ValueError
    If both `client_id` and `venue` are both ``None`` (not enough routing info).
    """
    def __init__(self, instrument_id: InstrumentId, ClientId client_id: ClientId | None, Venue venue: Venue | None, command_id: UUID4, ts_init: int, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...

class SubscribeFundingRates(SubscribeData):
    """
    Represents a command to subscribe to funding rates.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the subscription.
    client_id : ClientId or ``None``
    The data client ID for the command.
    venue : Venue or ``None``
    The venue for the command.
    command_id : UUID4
    The command ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object], optional
    Additional parameters for the subscription.

    Raises
    ------
    ValueError
    If both `client_id` and `venue` are both ``None`` (not enough routing info).
    """
    def __init__(self, instrument_id: InstrumentId, ClientId client_id: ClientId | None, Venue venue: Venue | None, command_id: UUID4, ts_init: int, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...

class SubscribeBars(SubscribeData):
    """
    Represents a command to subscribe to bars for an instrument.

    Parameters
    ----------
    bar_type : BarType
    The bar type for the subscription.
    client_id : ClientId or ``None``
    The data client ID for the command.
    venue : Venue or ``None``
    The venue for the command.
    command_id : UUID4
    The command ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object], optional
    Additional parameters for the subscription.

    Raises
    ------
    ValueError
    If both `client_id` and `venue` are both ``None`` (not enough routing info).
    """
    def __init__(self, bar_type: BarType, ClientId client_id: ClientId | None, Venue venue: Venue | None, command_id: UUID4, ts_init: int, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...
    @property
    def bar_type(self) -> BarType:
        """The bar type for the subscription."""
    def to_request(self, datetime start: datetime | None, datetime end: datetime | None, callback: Callable[[Any], None] | None) -> RequestBars:
        """
        Convert this subscribe message to a request message.

        Parameters
        ----------
        start : datetime
        The start datetime (UTC) of request time range (inclusive).
        end : datetime
        The end datetime (UTC) of request time range.
        The inclusiveness depends on individual data client implementation.
        callback : Callable[[Any], None]
        The delegate to call with the data.

        Returns
        -------
        RequestBars
        The converted request message.
        """

class SubscribeInstrumentStatus(SubscribeData):
    """
    Represents a command to subscribe to the status of an instrument.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the subscription.
    client_id : ClientId or ``None``
    The data client ID for the command.
    venue : Venue or ``None``
    The venue for the command.
    command_id : UUID4
    The command ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object], optional
    Additional parameters for the subscription.

    Raises
    ------
    ValueError
    If both `client_id` and `venue` are both ``None`` (not enough routing info).
    """
    def __init__(self, instrument_id: InstrumentId, ClientId client_id: ClientId | None, Venue venue: Venue | None, command_id: UUID4, ts_init: int, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...

class SubscribeInstrumentClose(SubscribeData):
    """
    Represents a command to subscribe to the close of an instrument.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the subscription.
    client_id : ClientId or ``None``
    The data client ID for the command.
    venue : Venue or ``None``
    The venue for the command.
    command_id : UUID4
    The command ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object], optional
    Additional parameters for the subscription.

    Raises
    ------
    ValueError
    If both `client_id` and `venue` are both ``None`` (not enough routing info).
    """
    def __init__(self, instrument_id: InstrumentId, ClientId client_id: ClientId | None, Venue venue: Venue | None, command_id: UUID4, ts_init: int, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...

class UnsubscribeData(DataCommand):
    """
    Represents a command to unsubscribe to data.

    Parameters
    ----------
    data_type : type
    The data type for the subscription.
    instrument_id : InstrumentId
    The instrument ID for the subscription.
    client_id : ClientId or ``None``
    The data client ID for the command.
    venue : Venue or ``None``
    The venue for the command.
    command_id : UUID4
    The command ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object], optional
    Additional parameters for the subscription.

    Raises
    ------
    ValueError
    If both `client_id` and `venue` are both ``None`` (not enough routing info).
    """
    def __init__(self, data_type: DataType, InstrumentId instrument_id: InstrumentId | None, ClientId client_id: ClientId | None, Venue venue: Venue | None, command_id: UUID4, ts_init: int, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    @property
    def instrument_id(self) -> InstrumentId | None:
        """The instrument ID for the subscription."""

class UnsubscribeInstruments(UnsubscribeData):
    """
    Represents a command to unsubscribe to all instruments.

    Parameters
    ----------
    client_id : ClientId or ``None``
    The data client ID for the command.
    venue : Venue or ``None``
    The venue for the command.
    command_id : UUID4
    The command ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object], optional
    Additional parameters for the subscription.

    Raises
    ------
    ValueError
    If both `client_id` and `venue` are both ``None`` (not enough routing info).
    """
    def __init__(self, ClientId client_id: ClientId | None, Venue venue: Venue | None, command_id: UUID4, ts_init: int, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...

class UnsubscribeInstrument(UnsubscribeData):
    """
    Represents a command to unsubscribe to an instrument.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the subscription.
    client_id : ClientId or ``None``
    The data client ID for the command.
    venue : Venue or ``None``
    The venue for the command.
    command_id : UUID4
    The command ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object], optional
    Additional parameters for the subscription.

    Raises
    ------
    ValueError
    If both `client_id` and `venue` are both ``None`` (not enough routing info).
    """
    def __init__(self, instrument_id: InstrumentId, ClientId client_id: ClientId | None, Venue venue: Venue | None, command_id: UUID4, ts_init: int, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...

class UnsubscribeOrderBook(UnsubscribeData):
    """
    Represents a command to unsubscribe from order book updates for an instrument.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the subscription.
    book_data_type : type, {``OrderBookDelta``, ``OrderBookDepth10``}
    The data type for book updates.
    client_id : ClientId or ``None``
    The data client ID for the command.
    venue : Venue or ``None``
    The venue for the command.
    command_id : UUID4
    The command ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object], optional
    Additional parameters for the subscription.

    Raises
    ------
    ValueError
    If both `client_id` and `venue` are both ``None`` (not enough routing info).
    """
    def __init__(self, instrument_id: InstrumentId, book_data_type: type, ClientId client_id: ClientId | None, Venue venue: Venue | None, command_id: UUID4, ts_init: int, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...

class UnsubscribeQuoteTicks(UnsubscribeData):
    """
    Represents a command to unsubscribe from quote ticks for an instrument.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the subscription.
    client_id : ClientId or ``None``
    The data client ID for the command.
    venue : Venue or ``None``
    The venue for the command.
    command_id : UUID4
    The command ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object], optional
    Additional parameters for the subscription.

    Raises
    ------
    ValueError
    If both `client_id` and `venue` are both ``None`` (not enough routing info).
    """
    def __init__(self, instrument_id: InstrumentId, ClientId client_id: ClientId | None, Venue venue: Venue | None, command_id: UUID4, ts_init: int, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...

class UnsubscribeTradeTicks(UnsubscribeData):
    """
    Represents a command to unsubscribe from trade ticks for an instrument.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the subscription.
    client_id : ClientId or ``None``
    The data client ID for the command.
    venue : Venue or ``None``
    The venue for the command.
    command_id : UUID4
    The command ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object], optional
    Additional parameters for the subscription.

    Raises
    ------
    ValueError
    If both `client_id` and `venue` are both ``None`` (not enough routing info).
    """
    def __init__(self, instrument_id: InstrumentId, ClientId client_id: ClientId | None, Venue venue: Venue | None, command_id: UUID4, ts_init: int, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...

class UnsubscribeMarkPrices(UnsubscribeData):
    """
    Represents a command to unsubscribe from mark prices for an instrument.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the subscription.
    client_id : ClientId or ``None``
    The data client ID for the command.
    venue : Venue or ``None``
    The venue for the command.
    command_id : UUID4
    The command ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object], optional
    Additional parameters for the subscription.

    Raises
    ------
    ValueError
    If both `client_id` and `venue` are both ``None`` (not enough routing info).
    """
    def __init__(self, instrument_id: InstrumentId, ClientId client_id: ClientId | None, Venue venue: Venue | None, command_id: UUID4, ts_init: int, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...

class UnsubscribeIndexPrices(UnsubscribeData):
    """
    Represents a command to unsubscribe from index prices for an instrument.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the subscription.
    client_id : ClientId or ``None``
    The data client ID for the command.
    venue : Venue or ``None``
    The venue for the command.
    command_id : UUID4
    The command ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object], optional
    Additional parameters for the subscription.

    Raises
    ------
    ValueError
    If both `client_id` and `venue` are both ``None`` (not enough routing info).
    """
    def __init__(self, instrument_id: InstrumentId, ClientId client_id: ClientId | None, Venue venue: Venue | None, command_id: UUID4, ts_init: int, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...

class UnsubscribeFundingRates(UnsubscribeData):
    """
    Represents a command to unsubscribe from funding rates for an instrument.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the subscription.
    client_id : ClientId or ``None``
    The data client ID for the command.
    venue : Venue or ``None``
    The venue for the command.
    command_id : UUID4
    The command ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object], optional
    Additional parameters for the subscription.

    Raises
    ------
    ValueError
    If both `client_id` and `venue` are both ``None`` (not enough routing info).
    """
    def __init__(self, instrument_id: InstrumentId, ClientId client_id: ClientId | None, Venue venue: Venue | None, command_id: UUID4, ts_init: int, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...

class UnsubscribeBars(UnsubscribeData):
    """
    Represents a command to unsubscribe from bars for an instrument.

    Parameters
    ----------
    bar_type : BarType
    The bar type for the subscription.
    client_id : ClientId or ``None``
    The data client ID for the command.
    venue : Venue or ``None``
    The venue for the command.
    command_id : UUID4
    The command ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object], optional
    Additional parameters for the subscription.

    Raises
    ------
    ValueError
    If both `client_id` and `venue` are both ``None`` (not enough routing info).
    """
    def __init__(self, bar_type: BarType, ClientId client_id: ClientId | None, Venue venue: Venue | None, command_id: UUID4, ts_init: int, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...
    @property
    def bar_type(self) -> BarType:
        """The bar type for the subscription."""

class UnsubscribeInstrumentStatus(UnsubscribeData):
    """
    Represents a command to unsubscribe from instrument status.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the subscription.
    client_id : ClientId or ``None``
    The data client ID for the command.
    venue : Venue or ``None``
    The venue for the command.
    command_id : UUID4
    The command ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object], optional
    Additional parameters for the subscription.

    Raises
    ------
    ValueError
    If both `client_id` and `venue` are both ``None`` (not enough routing info).
    """
    def __init__(self, instrument_id: InstrumentId, ClientId client_id: ClientId | None, Venue venue: Venue | None, command_id: UUID4, ts_init: int, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...

class UnsubscribeInstrumentClose(UnsubscribeData):
    """
    Represents a command to unsubscribe from instrument close for an instrument.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the subscription.
    client_id : ClientId or ``None``
    The data client ID for the command.
    venue : Venue or ``None``
    The venue for the command.
    command_id : UUID4
    The command ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object], optional
    Additional parameters for the subscription.

    Raises
    ------
    ValueError
    If both `client_id` and `venue` are both ``None`` (not enough routing info).
    """
    def __init__(self, instrument_id: InstrumentId, ClientId client_id: ClientId | None, Venue venue: Venue | None, command_id: UUID4, ts_init: int, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...

class RequestData(Request):
    """
    Represents a request for data.

    Parameters
    ----------
    data_type : type
    The data type for the request.
    instrument_id : InstrumentId
    The instrument ID for the request.
    start : datetime
    The start datetime (UTC) of request time range (inclusive).
    end : datetime
    The end datetime (UTC) of request time range.
    The inclusiveness depends on individual data client implementation.
    limit : int
    The limit on the amount of data to return for the request.
    client_id : ClientId or ``None``
    The data client ID for the request.
    venue : Venue or ``None``
    The venue for the request.
    callback : Callable[[Any], None]
    The delegate to call with the data.
    request_id : UUID4
    The request ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object]
    Additional parameters for the request.

    Raises
    ------
    ValueError
    If both `client_id` and `venue` are both ``None`` (not enough routing info).
    """
    def __init__(self, data_type: DataType, InstrumentId instrument_id: InstrumentId | None, datetime start: datetime | None, datetime end: datetime | None, limit: int, ClientId client_id: ClientId | None, Venue venue: Venue | None, callback: Callable[[Any], None] | None, request_id: UUID4, ts_init: int, dict[str, object] params: dict | None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...
    @property
    def data_type(self) -> DataType:
        """The request data type."""
    @property
    def instrument_id(self) -> InstrumentId:
        """The instrument ID for the request."""
    @property
    def start(self) -> datetime:
        """The start datetime (UTC) of request time range (inclusive)."""
    @property
    def end(self) -> datetime:
        """The end datetime (UTC) of request time range."""
    @property
    def limit(self) -> int:
        """The limit on the amount of data to return for the request."""
    @property
    def client_id(self) -> ClientId | None:
        """The data client ID for the request."""
    @property
    def venue(self) -> Venue | None:
        """The venue for the request."""
    @property
    def params(self) -> dict[str, Any] | None:
        """Additional specific parameters for the command."""
    def with_dates(self, start: datetime, end: datetime, ts_init: int, callback: Callable[[Any], None] | None = None): ...

class RequestInstrument(RequestData):
    """
    Represents a request for an instrument.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the request.
    start : datetime
    The start datetime (UTC) of request time range (inclusive).
    end : datetime
    The end datetime (UTC) of request time range.
    The inclusiveness depends on individual data client implementation.
    client_id : ClientId or ``None``
    The data client ID for the request.
    venue : Venue or ``None``
    The venue for the request.
    callback : Callable[[Any], None]
    The delegate to call with the data.
    request_id : UUID4
    The request ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object]
    Additional parameters for the request.

    Raises
    ------
    ValueError
    If both `client_id` and `venue` are both ``None`` (not enough routing info).
    """
    def __init__(self, instrument_id: InstrumentId, datetime start: datetime | None, datetime end: datetime | None, ClientId client_id: ClientId | None, Venue venue: Venue | None, callback: Callable[[Any], None] | None, request_id: UUID4, ts_init: int, dict[str, object] params: dict | None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...

class RequestInstruments(RequestData):
    """
    Represents a request for instruments.

    Parameters
    ----------
    start : datetime
    The start datetime (UTC) of request time range (inclusive).
    end : datetime
    The end datetime (UTC) of request time range.
    The inclusiveness depends on individual data client implementation.
    client_id : ClientId or ``None``
    The data client ID for the request.
    venue : Venue or ``None``
    The venue for the request.
    callback : Callable[[Any], None]
    The delegate to call with the data.
    request_id : UUID4
    The request ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object]
    Additional parameters for the request.

    Raises
    ------
    ValueError
    If both `client_id` and `venue` are both ``None`` (not enough routing info).
    """
    def __init__(self, datetime start: datetime | None, datetime end: datetime | None, ClientId client_id: ClientId | None, Venue venue: Venue | None, callback: Callable[[Any], None] | None, request_id: UUID4, ts_init: int, dict[str, object] params: dict | None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...
    def with_dates(self, start: datetime, end: datetime, ts_init: int, callback: Callable[[Any], None] | None = None): ...

class RequestOrderBookSnapshot(RequestData):
    """
    Represents a request for an order book snapshot.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the request.
    limit : int
    The limit on the depth of the order book snapshot (default is None).
    client_id : ClientId or ``None``
    The data client ID for the request.
    venue : Venue or ``None``
    The venue for the request.
    callback : Callable[[Any], None]
    The delegate to call with the data.
    request_id : UUID4
    The request ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object]
    Additional parameters for the request.

    Raises
    ------
    ValueError
    If both `client_id` and `venue` are both ``None`` (not enough routing info).
    """
    def __init__(self, instrument_id: InstrumentId, limit: int, ClientId client_id: ClientId | None, Venue venue: Venue | None, callback: Callable[[Any], None] | None, request_id: UUID4, ts_init: int, dict[str, object] params: dict | None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...

class RequestOrderBookDepth(RequestData):
    """
    Represents a request for historical `OrderBookDepth10` data.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the request.
    start : datetime
    The start datetime (UTC) of request time range (inclusive).
    end : datetime
    The end datetime (UTC) of request time range.
    The inclusiveness depends on individual data client implementation.
    limit : int
    The limit on the amount of depth snapshots received.
    depth : int
    The maximum depth for the order book depth data (default is 10).
    client_id : ClientId or ``None``
    The data client ID for the request.
    venue : Venue or ``None``
    The venue for the request.
    callback : Callable[[Any], None]
    The delegate to call with the data.
    request_id : UUID4
    The request ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object]
    Additional parameters for the request.

    Raises
    ------
    ValueError
    If both `client_id` and `venue` are both ``None`` (not enough routing info).
    """
    def __init__(self, instrument_id: InstrumentId, datetime start: datetime | None, datetime end: datetime | None, limit: int, depth: int, ClientId client_id: ClientId | None, Venue venue: Venue | None, callback: Callable[[Any], None] | None, request_id: UUID4, ts_init: int, dict[str, object] params: dict | None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...
    @property
    def depth(self) -> int:
        """The maximum depth for the order book depths."""
    def with_dates(self, start: datetime, end: datetime, ts_init: int, callback: Callable[[Any], None] | None = None): ...

class RequestOrderBookDeltas(RequestData):
    """
    Represents a request for historical `OrderBookDeltas` data.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the request.
    start : datetime
    The start datetime (UTC) of request time range (inclusive).
    end : datetime
    The end datetime (UTC) of request time range.
    The inclusiveness depends on individual data client implementation.
    limit : int
    The limit on the amount of deltas received.
    client_id : ClientId or ``None``
    The data client ID for the request.
    venue : Venue or ``None``
    The venue for the request.
    callback : Callable[[Any], None]
    The delegate to call with the data.
    request_id : UUID4
    The request ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object]
    Additional parameters for the request.

    Raises
    ------
    ValueError
    If both `client_id` and `venue` are both ``None`` (not enough routing info).
    """
    def __init__(self, instrument_id: InstrumentId, datetime start: datetime | None, datetime end: datetime | None, limit: int, ClientId client_id: ClientId | None, Venue venue: Venue | None, callback: Callable[[Any], None] | None, request_id: UUID4, ts_init: int, dict[str, object] params: dict | None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...
    def with_dates(self, start: datetime, end: datetime, ts_init: int, callback: Callable[[Any], None] | None = None): ...

class RequestQuoteTicks(RequestData):
    """
    Represents a request for quote ticks.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the request.
    start : datetime
    The start datetime (UTC) of request time range (inclusive).
    end : datetime
    The end datetime (UTC) of request time range.
    The inclusiveness depends on individual data client implementation.
    limit : int
    The limit on the amount of quote ticks received.
    client_id : ClientId or ``None``
    The data client ID for the request.
    venue : Venue or ``None``
    The venue for the request.
    callback : Callable[[Any], None]
    The delegate to call with the data.
    request_id : UUID4
    The request ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object]
    Additional parameters for the request.

    Raises
    ------
    ValueError
    If both `client_id` and `venue` are both ``None`` (not enough routing info).
    """
    def __init__(self, instrument_id: InstrumentId, datetime start: datetime | None, datetime end: datetime | None, limit: int, ClientId client_id: ClientId | None, Venue venue: Venue | None, callback: Callable[[Any], None] | None, request_id: UUID4, ts_init: int, dict[str, object] params: dict | None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...
    def with_dates(self, start: datetime, end: datetime, ts_init: int, callback: Callable[[Any], None] | None = None): ...

class RequestTradeTicks(RequestData):
    """
    Represents a request for trade ticks.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the request.
    start : datetime
    The start datetime (UTC) of request time range (inclusive).
    end : datetime
    The end datetime (UTC) of request time range.
    The inclusiveness depends on individual data client implementation.
    limit : int
    The limit on the amount of trade ticks received.
    client_id : ClientId or ``None``
    The data client ID for the request.
    venue : Venue or ``None``
    The venue for the request.
    callback : Callable[[Any], None]
    The delegate to call with the data.
    request_id : UUID4
    The request ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object]
    Additional parameters for the request.

    Raises
    ------
    ValueError
    If both `client_id` and `venue` are both ``None`` (not enough routing info).
    """
    def __init__(self, instrument_id: InstrumentId, datetime start: datetime | None, datetime end: datetime | None, limit: int, ClientId client_id: ClientId | None, Venue venue: Venue | None, callback: Callable[[Any], None] | None, request_id: UUID4, ts_init: int, dict[str, object] params: dict | None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...
    def with_dates(self, start: datetime, end: datetime, ts_init: int, callback: Callable[[Any], None] | None = None): ...

class RequestFundingRates(RequestData):
    """
    Represents a request for funding rates.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the request.
    start : datetime
    The start datetime (UTC) of request time range (inclusive).
    end : datetime
    The end datetime (UTC) of request time range.
    The inclusiveness depends on individual data client implementation.
    limit : int
    The limit on the amount of trade ticks received.
    client_id : ClientId or ``None``
    The data client ID for the request.
    venue : Venue or ``None``
    The venue for the request.
    callback : Callable[[Any], None]
    The delegate to call with the data.
    request_id : UUID4
    The request ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object]
    Additional parameters for the request.

    Raises
    ------
    ValueError
    If both `client_id` and `venue` are both ``None`` (not enough routing info).
    """
    def __init__(self, instrument_id: InstrumentId, datetime start: datetime | None, datetime end: datetime | None, limit: int, ClientId client_id: ClientId | None, Venue venue: Venue | None, callback: Callable[[Any], None] | None, request_id: UUID4, ts_init: int, dict[str, object] params: dict | None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...
    def with_dates(self, start: datetime, end: datetime, ts_init: int, callback: Callable[[Any], None] | None = None): ...

class RequestBars(RequestData):
    """
    Represents a request for bars.

    Parameters
    ----------
    bar_type : BarType
    The bar type for the request.
    start : datetime
    The start datetime (UTC) of request time range (inclusive).
    end : datetime
    The end datetime (UTC) of request time range.
    The inclusiveness depends on individual data client implementation.
    limit : int
    The limit on the amount of bars received.
    client_id : ClientId or ``None``
    The data client ID for the request.
    venue : Venue or ``None``
    The venue for the request.
    callback : Callable[[Any], None]
    The delegate to call with the data.
    request_id : UUID4
    The request ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object]
    Additional parameters for the request.

    Raises
    ------
    ValueError
    If both `client_id` and `venue` are both ``None`` (not enough routing info).
    """
    def __init__(self, bar_type: BarType, datetime start: datetime | None, datetime end: datetime | None, limit: int, ClientId client_id: ClientId | None, Venue venue: Venue | None, callback: Callable[[Any], None] | None, request_id: UUID4, ts_init: int, dict[str, object] params: dict | None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...
    @property
    def bar_type(self) -> BarType:
        """The bar type for the request."""
    def with_dates(self, start: datetime, end: datetime, ts_init: int, callback: Callable[[Any], None] | None = None): ...

class RequestJoin(RequestData):
    """
    Represents a request to join multiple data requests.

    Parameters
    ----------
    request_ids : tuple[UUID4]
    The tuple of sub-request IDs to join.
    start : datetime
    The start datetime (UTC) of request time range (inclusive).
    end : datetime
    The end datetime (UTC) of request time range.
    The inclusiveness depends on individual data client implementation.
    callback : Callable[[Any], None]
    The delegate to call with the data.
    request_id : UUID4
    The request ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object]
    Additional parameters for the request.

    Raises
    ------
    ValueError
    If both `client_id` and `venue` are both ``None`` (not enough routing info).
    """
    def __init__(self, request_ids: tuple, datetime start: datetime | None, datetime end: datetime | None, callback: Callable[[Any], None] | None, request_id: UUID4, ts_init: int, dict[str, object] params: dict | None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...
    @property
    def request_ids(self) -> tuple:
        """The tuple of sub-request IDs."""
    def with_dates(self, start: datetime, end: datetime, ts_init: int, callback: Callable[[Any], None] | None = None): ...

class DataResponse(Response):
    """
    Represents a response with data.

    Parameters
    ----------
    client_id : ClientId or ``None``
    The data client ID of the response.
    venue : Venue or ``None``
    The venue for the response.
    data_type : type
    The data type of the response.
    data : object
    The data of the response.
    correlation_id : UUID4
    The correlation ID.
    response_id : UUID4
    The response ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    start : datetime
    The start datetime (UTC) of response time range (inclusive).
    end : datetime
    The end datetime (UTC) of response time range (inclusive).
    params : dict[str, object], optional
    Additional parameters for the response.

    Raises
    ------
    ValueError
    If both `client_id` and `venue` are both ``None`` (not enough routing info).
    """
    def __init__(self, ClientId client_id: ClientId | None, Venue venue: Venue | None, data_type: DataType, None: data not, correlation_id: UUID4, response_id: UUID4, ts_init: int, start: datetime, end: datetime, dict[str, object] params: dict | None = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...
    @property
    def client_id(self) -> ClientId | None:
        """The data client ID for the response."""
    @property
    def venue(self) -> Venue | None:
        """The venue for the response."""
    @property
    def data_type(self) -> DataType:
        """The response data type."""
    @property
    def data(self) -> Any:
        """The response data."""
    @property
    def start(self) -> datetime:
        """The start datetime (UTC) of response time range (inclusive)."""
    @property
    def end(self) -> datetime:
        """The end datetime (UTC) of response time range."""
    @property
    def params(self) -> dict[str, Any] | None:
        """Additional specific parameters for the response."""

# -------------------------------------------------------------------------------------------------
#  Auto-generated stub for nautilus_trader.execution.messages
#  Do not edit manually — regenerate with: python scripts/generate_stubs.py
# -------------------------------------------------------------------------------------------------

from __future__ import annotations

from datetime import datetime

from nautilus_trader.core.message import Command
from nautilus_trader.common.component import LogLevel
from nautilus_trader.model.enums import OrderSide
from nautilus_trader.model.identifiers import AccountId
from nautilus_trader.model.identifiers import ClientId
from nautilus_trader.model.identifiers import ClientOrderId
from nautilus_trader.model.identifiers import ExecAlgorithmId
from nautilus_trader.model.identifiers import InstrumentId
from nautilus_trader.model.identifiers import PositionId
from nautilus_trader.model.identifiers import StrategyId
from nautilus_trader.model.identifiers import TraderId
from nautilus_trader.model.identifiers import Venue
from nautilus_trader.model.identifiers import VenueOrderId
from nautilus_trader.model.objects import Price
from nautilus_trader.model.objects import Quantity
from nautilus_trader.model.orders.base import Order
from nautilus_trader.model.orders.list import OrderList
from nautilus_trader.core.uuid import UUID4

class ExecutionReportCommand(Command):
    """
    The base class for all execution report commands.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the command.
    start : datetime, optional
    The start datetime (UTC) of request time range (inclusive).
    end : datetime, optional
    The end datetime (UTC) of request time range.
    The inclusiveness depends on individual data client implementation.
    command_id : UUID4
    The commands ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object], optional
    Additional parameters for the command.

    Warnings
    --------
    This class should not be used directly, but through a concrete subclass.
    """
    def __init__(self, InstrumentId instrument_id: InstrumentId | None, datetime start: datetime | None, datetime end: datetime | None, command_id: UUID4, ts_init: int, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    @property
    def instrument_id(self) -> InstrumentId:
        """The instrument ID associated with the command."""
    @property
    def start(self) -> datetime | None:
        """The start datetime (UTC) of request time range (inclusive). :returns `datetime` or ``None``"""
    @property
    def end(self) -> datetime | None:
        """The end datetime (UTC) of request time range. :returns `datetime` or ``None``"""
    @property
    def params(self) -> dict[str, Any] | None:
        """Additional specific parameters for the command."""

class GenerateOrderStatusReport(ExecutionReportCommand):
    """
    Command to generate an order status report.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the command.
    client_order_id : ClientOrderId
    The client order ID to update.
    venue_order_id : VenueOrderId or ``None``
    The venue order ID (assigned by the venue) to query.
    command_id : UUID4
    The commands ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object], optional
    Additional parameters for the command.
    """
    def __init__(self, InstrumentId instrument_id: InstrumentId | None, ClientOrderId client_order_id: ClientOrderId | None, VenueOrderId venue_order_id: VenueOrderId | None, command_id: UUID4, ts_init: int, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    def __repr__(self) -> str: ...
    @property
    def client_order_id(self) -> ClientOrderId:
        """The client order ID associated with the command."""
    @property
    def venue_order_id(self) -> VenueOrderId | None:
        """The venue order ID associated with the command."""
    @staticmethod
    def from_dict(values: dict) -> GenerateOrderStatusReport:
        """
        Return a generate order status report command from the given dict values.

        Parameters
        ----------
        values : dict[str, object]
        The values for initialization.

        Returns
        -------
        GenerateOrderStatusReport
        """
    @staticmethod
    def to_dict(obj: GenerateOrderStatusReport):
        """
        Return a dictionary representation of this object.

        Returns
        -------
        dict[str, object]
        """

class GenerateOrderStatusReports(ExecutionReportCommand):
    """
    Command to generate order status reports.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the command.
    start : datetime
    The start datetime (UTC) of request time range (inclusive).
    end : datetime
    The end datetime (UTC) of request time range.
    The inclusiveness depends on individual data client implementation.
    open_only : bool
    If True then only open orders will be requested.
    command_id : UUID4
    The commands ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object], optional
    Additional parameters for the command.
    log_receipt_level : LogLevel, default 'INFO'
    The log level for logging received reports. Must be either `LogLevel.DEBUG` or `LogLevel.INFO`.
    """
    def __init__(self, InstrumentId instrument_id: InstrumentId | None, datetime start: datetime | None, datetime end: datetime | None, open_only: bool, command_id: UUID4, ts_init: int, dict[str, object] params: dict | None = None, log_receipt_level: LogLevel = ..., correlation_id: UUID4 = None) -> None: ...
    def __repr__(self) -> str: ...
    @property
    def open_only(self) -> bool:
        """If the request is only for open orders."""
    @property
    def log_receipt_level(self) -> LogLevel:
        """The log level for logging received reports."""
    @staticmethod
    def from_dict(values: dict) -> GenerateOrderStatusReports:
        """
        Return a generate order status reports command from the given dict values.

        Parameters
        ----------
        values : dict[str, object]
        The values for initialization.

        Returns
        -------
        GenerateOrderStatusReports
        """
    @staticmethod
    def to_dict(obj: GenerateOrderStatusReports):
        """
        Return a dictionary representation of this object.

        Returns
        -------
        dict[str, object]
        """

class GenerateFillReports(ExecutionReportCommand):
    """
    Command to generate fill reports.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the command.
    venue_order_id : VenueOrderId or ``None``
    The venue order ID (assigned by the venue) to query.
    start : datetime
    The start datetime (UTC) of request time range (inclusive).
    end : datetime
    The end datetime (UTC) of request time range.
    The inclusiveness depends on individual data client implementation.
    command_id : UUID4
    The commands ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object], optional
    Additional parameters for the command.
    """
    def __init__(self, InstrumentId instrument_id: InstrumentId | None, VenueOrderId venue_order_id: VenueOrderId | None, datetime start: datetime | None, datetime end: datetime | None, command_id: UUID4, ts_init: int, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    def __repr__(self) -> str: ...
    @property
    def venue_order_id(self) -> VenueOrderId | None:
        """The venue order ID associated with the command."""
    @staticmethod
    def from_dict(values: dict) -> GenerateFillReports:
        """
        Return a generate fill reports command from the given dict values.

        Parameters
        ----------
        values : dict[str, object]
        The values for initialization.

        Returns
        -------
        GenerateFillReports
        """
    @staticmethod
    def to_dict(obj: GenerateFillReports):
        """
        Return a dictionary representation of this object.

        Returns
        -------
        dict[str, object]
        """

class GeneratePositionStatusReports(ExecutionReportCommand):
    """
    Command to generate position status reports.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the command.
    start : datetime
    The start datetime (UTC) of request time range (inclusive).
    end : datetime
    The end datetime (UTC) of request time range.
    The inclusiveness depends on individual data client implementation.
    command_id : UUID4
    The commands ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object], optional
    Additional parameters for the command.
    log_receipt_level : LogLevel, default 'INFO'
    The log level for logging received reports. Must be either `LogLevel.DEBUG` or `LogLevel.INFO`.
    """
    def __init__(self, InstrumentId instrument_id: InstrumentId | None, datetime start: datetime | None, datetime end: datetime | None, command_id: UUID4, ts_init: int, dict[str, object] params: dict | None = None, log_receipt_level: LogLevel = ..., correlation_id: UUID4 = None) -> None: ...
    def __repr__(self) -> str: ...
    @property
    def log_receipt_level(self) -> LogLevel:
        """The log level for logging received reports."""
    @staticmethod
    def from_dict(values: dict) -> GeneratePositionStatusReports:
        """
        Return a generate position status reports command from the given dict values.

        Parameters
        ----------
        values : dict[str, object]
        The values for initialization.

        Returns
        -------
        GeneratePositionStatusReports
        """
    @staticmethod
    def to_dict(obj: GeneratePositionStatusReports):
        """
        Return a dictionary representation of this object.

        Returns
        -------
        dict[str, object]
        """

class GenerateExecutionMassStatus(ExecutionReportCommand):
    """
    Command to generate an execution mass status report.

    Parameters
    ----------
    trader_id : TraderId
    The trader ID for the command.
    client_id : ClientId
    The client ID for the command.
    command_id : UUID4
    The command ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    venue : Venue, optional
    The venue for the command.
    params : dict[str, object], optional
    Additional parameters for the command.
    """
    def __init__(self, trader_id: TraderId, client_id: ClientId, command_id: UUID4, ts_init: int, Venue venue: Venue | None = None, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    def __repr__(self) -> str: ...
    @property
    def trader_id(self) -> TraderId:
        """The trader ID associated with the command."""
    @property
    def client_id(self) -> ClientId:
        """The client ID associated with the command."""
    @property
    def venue(self) -> Venue | None:
        """The venue associated with the command."""
    @staticmethod
    def from_dict(values: dict) -> GenerateExecutionMassStatus:
        """
        Return a generate execution mass status command from the given dict values.

        Parameters
        ----------
        values : dict[str, object]
        The values for initialization.

        Returns
        -------
        GenerateExecutionMassStatus
        """
    @staticmethod
    def to_dict(obj: GenerateExecutionMassStatus):
        """
        Return a dictionary representation of this object.

        Returns
        -------
        dict[str, object]
        """

class TradingCommand(Command):
    """
    The base class for all trading related commands.

    Parameters
    ----------
    client_id : ClientId or ``None``
    The execution client ID for the command.
    trader_id : TraderId
    The trader ID for the command.
    strategy_id : StrategyId
    The strategy ID for the command.
    instrument_id : InstrumentId
    The instrument ID for the command.
    command_id : UUID4
    The commands ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    params : dict[str, object], optional
    Additional parameters for the command.

    Warnings
    --------
    This class should not be used directly, but through a concrete subclass.
    """
    def __init__(self, ClientId client_id: ClientId | None, trader_id: TraderId, strategy_id: StrategyId, instrument_id: InstrumentId, command_id: UUID4, ts_init: int, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    @property
    def client_id(self) -> ClientId | None:
        """The execution client ID for the command."""
    @property
    def trader_id(self) -> TraderId:
        """The trader ID associated with the command."""
    @property
    def strategy_id(self) -> StrategyId:
        """The strategy ID associated with the command."""
    @property
    def instrument_id(self) -> InstrumentId:
        """The instrument ID associated with the command."""
    @property
    def params(self) -> dict[str, Any] | None:
        """Additional specific parameters for the command."""

class SubmitOrder(TradingCommand):
    """
    Represents a command to submit the given order.

    Parameters
    ----------
    trader_id : TraderId
    The trader ID for the command.
    strategy_id : StrategyId
    The strategy ID for the command.
    order : Order
    The order to submit.
    command_id : UUID4
    The commands ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    position_id : PositionId, optional
    The position ID for the command.
    client_id : ClientId, optional
    The execution client ID for the command.
    params : dict[str, object], optional
    Additional parameters for the command.

    References
    ----------
    https://www.onixs.biz/fix-dictionary/5.0.SP2/msgType_D_68.html
    """
    def __init__(self, trader_id: TraderId, strategy_id: StrategyId, order: Order, command_id: UUID4, ts_init: int, PositionId position_id: PositionId | None = None, client_id: ClientId = None, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...
    @property
    def order(self) -> Order:
        """The order to submit."""
    @property
    def exec_algorithm_id(self) -> ExecAlgorithmId | None:
        """The execution algorithm ID for the order."""
    @property
    def position_id(self) -> PositionId | None:
        """The position ID to associate with the order."""
    @staticmethod
    def from_dict(values: dict) -> SubmitOrder:
        """
        Return a submit order command from the given dict values.

        Parameters
        ----------
        values : dict[str, object]
        The values for initialization.

        Returns
        -------
        SubmitOrder
        """
    @staticmethod
    def to_dict(obj: SubmitOrder):
        """
        Return a dictionary representation of this object.

        Returns
        -------
        dict[str, object]
        """

class SubmitOrderList(TradingCommand):
    """
    Represents a command to submit an order list consisting of an order batch/bulk
    of related parent-child contingent orders.

    This command can correspond to a `NewOrderList <E> message` for the FIX
    protocol.

    Parameters
    ----------
    trader_id : TraderId
    The trader ID for the command.
    strategy_id : StrategyId
    The strategy ID for the command.
    order_list : OrderList
    The order list to submit.
    command_id : UUID4
    The command ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    position_id : PositionId, optional
    The position ID for the command.
    client_id : ClientId, optional
    The execution client ID for the command.
    params : dict[str, object], optional
    Additional parameters for the command.

    References
    ----------
    https://www.onixs.biz/fix-dictionary/5.0.SP2/msgType_E_69.html
    """
    def __init__(self, trader_id: TraderId, strategy_id: StrategyId, order_list: OrderList, command_id: UUID4, ts_init: int, PositionId position_id: PositionId | None = None, client_id: ClientId = None, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...
    @property
    def order_list(self) -> OrderList:
        """The order list to submit."""
    @property
    def exec_algorithm_id(self) -> ExecAlgorithmId | None:
        """The execution algorithm ID for the order list."""
    @property
    def position_id(self) -> PositionId | None:
        """The position ID to associate with the orders."""
    @property
    def has_emulated_order(self) -> bool:
        """If the contained order_list holds at least one emulated order."""
    @staticmethod
    def from_dict(values: dict) -> SubmitOrderList:
        """
        Return a submit order list command from the given dict values.

        Parameters
        ----------
        values : dict[str, object]
        The values for initialization.

        Returns
        -------
        SubmitOrderList
        """
    @staticmethod
    def to_dict(obj: SubmitOrderList):
        """
        Return a dictionary representation of this object.

        Returns
        -------
        dict[str, object]
        """

class ModifyOrder(TradingCommand):
    """
    Represents a command to modify the properties of an existing order.

    Parameters
    ----------
    trader_id : TraderId
    The trader ID for the command.
    strategy_id : StrategyId
    The strategy ID for the command.
    instrument_id : InstrumentId
    The instrument ID for the command.
    client_order_id : ClientOrderId
    The client order ID to update.
    venue_order_id : VenueOrderId or ``None``
    The venue order ID (assigned by the venue) to update.
    quantity : Quantity or ``None``
    The quantity for the order update.
    price : Price or ``None``
    The price for the order update.
    trigger_price : Price or ``None``
    The trigger price for the order update.
    command_id : UUID4
    The command ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    client_id : ClientId, optional
    The execution client ID for the command.
    params : dict[str, object], optional
    Additional parameters for the command.

    References
    ----------
    https://www.onixs.biz/fix-dictionary/5.0.SP2/msgType_G_71.html
    """
    def __init__(self, trader_id: TraderId, strategy_id: StrategyId, instrument_id: InstrumentId, client_order_id: ClientOrderId, VenueOrderId venue_order_id: VenueOrderId | None, Quantity quantity: Quantity | None, Price price: Price | None, Price trigger_price: Price | None, command_id: UUID4, ts_init: int, client_id: ClientId = None, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...
    @property
    def client_order_id(self) -> ClientOrderId:
        """The client order ID associated with the command."""
    @property
    def venue_order_id(self) -> VenueOrderId | None:
        """The venue order ID associated with the command."""
    @property
    def quantity(self) -> Quantity | None:
        """The updated quantity for the command."""
    @property
    def price(self) -> Price | None:
        """The updated price for the command."""
    @property
    def trigger_price(self) -> Price | None:
        """The updated trigger price for the command."""
    @staticmethod
    def from_dict(values: dict) -> ModifyOrder:
        """
        Return a modify order command from the given dict values.

        Parameters
        ----------
        values : dict[str, object]
        The values for initialization.

        Returns
        -------
        ModifyOrder
        """
    @staticmethod
    def to_dict(obj: ModifyOrder):
        """
        Return a dictionary representation of this object.

        Returns
        -------
        dict[str, object]
        """

class CancelOrder(TradingCommand):
    """
    Represents a command to cancel an order.

    Parameters
    ----------
    trader_id : TraderId
    The trader ID for the command.
    strategy_id : StrategyId
    The strategy ID for the command.
    instrument_id : InstrumentId
    The instrument ID for the command.
    client_order_id : ClientOrderId
    The client order ID to cancel.
    venue_order_id : VenueOrderId or ``None``
    The venue order ID (assigned by the venue) to cancel.
    command_id : UUID4
    The command ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    client_id : ClientId, optional
    The execution client ID for the command.
    params : dict[str, object], optional
    Additional parameters for the command.

    References
    ----------
    https://www.onixs.biz/fix-dictionary/5.0.SP2/msgType_F_70.html
    """
    def __init__(self, trader_id: TraderId, strategy_id: StrategyId, instrument_id: InstrumentId, client_order_id: ClientOrderId, VenueOrderId venue_order_id: VenueOrderId | None, command_id: UUID4, ts_init: int, client_id: ClientId = None, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...
    @property
    def client_order_id(self) -> ClientOrderId:
        """The client order ID associated with the command."""
    @property
    def venue_order_id(self) -> VenueOrderId | None:
        """The venue order ID associated with the command."""
    @staticmethod
    def from_dict(values: dict) -> CancelOrder:
        """
        Return a cancel order command from the given dict values.

        Parameters
        ----------
        values : dict[str, object]
        The values for initialization.

        Returns
        -------
        CancelOrder
        """
    @staticmethod
    def to_dict(obj: CancelOrder):
        """
        Return a dictionary representation of this object.

        Returns
        -------
        dict[str, object]
        """

class CancelAllOrders(TradingCommand):
    """
    Represents a command to cancel all orders for an instrument.

    Parameters
    ----------
    trader_id : TraderId
    The trader ID for the command.
    strategy_id : StrategyId
    The strategy ID for the command.
    instrument_id : InstrumentId
    The instrument ID for the command.
    order_side : OrderSide
    The order side for the command.
    command_id : UUID4
    The command ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    client_id : ClientId, optional
    The execution client ID for the command.
    params : dict[str, object], optional
    Additional parameters for the command.
    """
    def __init__(self, trader_id: TraderId, strategy_id: StrategyId, instrument_id: InstrumentId, order_side: OrderSide, command_id: UUID4, ts_init: int, client_id: ClientId = None, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...
    @property
    def order_side(self) -> OrderSide:
        """The order side for the command."""
    @staticmethod
    def from_dict(values: dict) -> CancelAllOrders:
        """
        Return a cancel order command from the given dict values.

        Parameters
        ----------
        values : dict[str, object]
        The values for initialization.

        Returns
        -------
        CancelAllOrders
        """
    @staticmethod
    def to_dict(obj: CancelAllOrders):
        """
        Return a dictionary representation of this object.

        Returns
        -------
        dict[str, object]
        """

class BatchCancelOrders(TradingCommand):
    """
    Represents a command to batch cancel orders working on a venue for an instrument.

    Parameters
    ----------
    trader_id : TraderId
    The trader ID for the command.
    strategy_id : StrategyId
    The strategy ID for the command.
    instrument_id : InstrumentId
    The instrument ID for the command.
    cancels : list[CancelOrder]
    The inner list of cancel order commands.
    command_id : UUID4
    The command ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    client_id : ClientId, optional
    The execution client ID for the command.
    params : dict[str, object], optional
    Additional parameters for the command.

    Raises
    ------
    ValueError
    If `cancels` is empty.
    ValueError
    If `cancels` contains a type other than `CancelOrder`.
    """
    def __init__(self, trader_id: TraderId, strategy_id: StrategyId, instrument_id: InstrumentId, cancels: list, command_id: UUID4, ts_init: int, client_id: ClientId = None, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...
    @property
    def cancels(self) -> list: ...
    @staticmethod
    def from_dict(values: dict) -> BatchCancelOrders:
        """
        Return a batch cancel order command from the given dict values.

        Parameters
        ----------
        values : dict[str, object]
        The values for initialization.

        Returns
        -------
        BatchCancelOrders
        """
    @staticmethod
    def to_dict(obj: BatchCancelOrders):
        """
        Return a dictionary representation of this object.

        Returns
        -------
        dict[str, object]
        """

class QueryOrder(TradingCommand):
    """
    Represents a command to query an order.

    Parameters
    ----------
    trader_id : TraderId
    The trader ID for the command.
    strategy_id : StrategyId
    The strategy ID for the command.
    instrument_id : InstrumentId
    The instrument ID for the command.
    client_order_id : ClientOrderId
    The client order ID for the order to query.
    venue_order_id : VenueOrderId or ``None``
    The venue order ID (assigned by the venue) to query.
    command_id : UUID4
    The command ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    client_id : ClientId, optional
    The execution client ID for the command.
    params : dict[str, object], optional
    Additional parameters for the command.
    """
    def __init__(self, trader_id: TraderId, strategy_id: StrategyId, instrument_id: InstrumentId, client_order_id: ClientOrderId, VenueOrderId venue_order_id: VenueOrderId | None, command_id: UUID4, ts_init: int, client_id: ClientId = None, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...
    @property
    def client_order_id(self) -> ClientOrderId:
        """The client order ID for the order to query."""
    @property
    def venue_order_id(self) -> VenueOrderId | None:
        """The venue order ID for the order to query."""
    @staticmethod
    def from_dict(values: dict) -> QueryOrder:
        """
        Return a query order command from the given dict values.

        Parameters
        ----------
        values : dict[str, object]
        The values for initialization.

        Returns
        -------
        QueryOrder
        """
    @staticmethod
    def to_dict(obj: QueryOrder):
        """
        Return a dictionary representation of this object.

        Returns
        -------
        dict[str, object]
        """

class QueryAccount(Command):
    """
    Represents a command to query an account.

    Parameters
    ----------
    trader_id : TraderId
    The trader ID for the command.
    account_id : AccountId
    The account ID to query.
    command_id : UUID4
    The command ID.
    ts_init : uint64_t
    UNIX timestamp (nanoseconds) when the object was initialized.
    client_id : ClientId, optional
    The execution client ID for the command.
    params : dict[str, object], optional
    Additional parameters for the command.
    """
    def __init__(self, trader_id: TraderId, account_id: AccountId, command_id: UUID4, ts_init: int, client_id: ClientId = None, dict[str, object] params: dict | None = None, correlation_id: UUID4 = None) -> None: ...
    def __repr__(self) -> str: ...
    @property
    def client_id(self) -> ClientId | None:
        """The execution client ID for the command."""
    @property
    def trader_id(self) -> TraderId:
        """The trader ID associated with the command."""
    @property
    def account_id(self) -> AccountId:
        """The account ID to query."""
    @property
    def params(self) -> dict:
        """Additional parameters for the command."""
    @staticmethod
    def from_dict(values: dict) -> QueryAccount:
        """
        Return a query account command from the given dict values.

        Parameters
        ----------
        values : dict[str, object]
        The values for initialization.

        Returns
        -------
        QueryAccount
        """
    @staticmethod
    def to_dict(obj: QueryAccount):
        """
        Return a dictionary representation of this object.

        Returns
        -------
        dict[str, object]
        """

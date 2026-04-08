# -------------------------------------------------------------------------------------------------
#  Auto-generated stub for nautilus_trader.model.orders.base
#  Do not edit manually — regenerate with: python scripts/generate_stubs.py
# -------------------------------------------------------------------------------------------------

from __future__ import annotations

from nautilus_trader.core import nautilus_pyo3

from nautilus_trader.core.fsm import FiniteStateMachine
from nautilus_trader.model.enums import ContingencyType
from nautilus_trader.model.enums import LiquiditySide
from nautilus_trader.model.enums import OrderSide
from nautilus_trader.model.enums import OrderStatus
from nautilus_trader.model.enums import OrderType
from nautilus_trader.model.enums import PositionSide
from nautilus_trader.model.enums import TimeInForce
from nautilus_trader.model.enums import TriggerType
from nautilus_trader.core.uuid import UUID4
from nautilus_trader.model.events.order import OrderAccepted
from nautilus_trader.model.events.order import OrderCanceled
from nautilus_trader.model.events.order import OrderDenied
from nautilus_trader.model.events.order import OrderEvent
from nautilus_trader.model.events.order import OrderExpired
from nautilus_trader.model.events.order import OrderFilled
from nautilus_trader.model.events.order import OrderInitialized
from nautilus_trader.model.events.order import OrderRejected
from nautilus_trader.model.events.order import OrderSubmitted
from nautilus_trader.model.events.order import OrderTriggered
from nautilus_trader.model.events.order import OrderUpdated
from nautilus_trader.model.identifiers import AccountId
from nautilus_trader.model.identifiers import ClientOrderId
from nautilus_trader.model.identifiers import ExecAlgorithmId
from nautilus_trader.model.identifiers import InstrumentId
from nautilus_trader.model.identifiers import OrderListId
from nautilus_trader.model.identifiers import PositionId
from nautilus_trader.model.identifiers import StrategyId
from nautilus_trader.model.identifiers import TradeId
from nautilus_trader.model.identifiers import TraderId
from nautilus_trader.model.identifiers import VenueOrderId
from nautilus_trader.model.objects import Price
from nautilus_trader.model.objects import Quantity

STOP_ORDER_TYPES: set[OrderType]
LIMIT_ORDER_TYPES: set[OrderType]
CANCELLABLE_ORDER_STATUSES: set[OrderStatus]
LOCAL_ACTIVE_ORDER_STATUSES: set[OrderStatus]

class Order:
    """
    The base class for all orders.

    Parameters
    ----------
    init : OrderInitialized
    The order initialized event.

    Warnings
    --------
    This class should not be used directly, but through a concrete subclass.
    """
    def __init__(self, init: OrderInitialized) -> None: ...
    def __eq__(self, other: Order) -> bool: ...
    def __hash__(self) -> int: ...
    def __repr__(self) -> str: ...
    @property
    def trader_id(self) -> TraderId:
        """The trader ID associated with the position."""
    @property
    def strategy_id(self) -> StrategyId:
        """The strategy ID associated with the order."""
    @property
    def instrument_id(self) -> InstrumentId:
        """The order instrument ID."""
    @property
    def client_order_id(self) -> ClientOrderId:
        """The client order ID."""
    @property
    def venue_order_id(self) -> VenueOrderId | None:
        """The venue assigned order ID."""
    @property
    def position_id(self) -> PositionId | None:
        """The position ID associated with the order."""
    @property
    def account_id(self) -> AccountId | None:
        """The account ID associated with the order."""
    @property
    def last_trade_id(self) -> TradeId | None:
        """The orders last trade match ID."""
    @property
    def side(self) -> OrderSide:
        """The order side."""
    @property
    def order_type(self) -> OrderType:
        """The order type."""
    @property
    def time_in_force(self) -> TimeInForce:
        """The order time in force."""
    @property
    def liquidity_side(self) -> LiquiditySide:
        """The order liquidity side."""
    @property
    def is_post_only(self) -> bool:
        """If the order will only provide liquidity (make a market)."""
    @property
    def is_reduce_only(self) -> bool:
        """If the order carries the 'reduce-only' execution instruction."""
    @property
    def is_quote_quantity(self) -> bool:
        """If the order quantity is denominated in the quote currency."""
    @property
    def quantity(self) -> Quantity:
        """The order quantity."""
    @property
    def filled_qty(self) -> Quantity:
        """The order total filled quantity."""
    @property
    def leaves_qty(self) -> Quantity:
        """The order total leaves quantity."""
    @property
    def overfill_qty(self) -> Quantity:
        """The order total overfill quantity (filled beyond original quantity)."""
    @property
    def avg_px(self) -> float:
        """The order average fill price."""
    @property
    def slippage(self) -> float:
        """The order total price slippage."""
    @property
    def emulation_trigger(self) -> TriggerType:
        """The order emulation trigger type."""
    @property
    def trigger_instrument_id(self) -> InstrumentId | None:
        """The order emulation trigger instrument ID (will be `instrument_id` if ``None``)."""
    @property
    def contingency_type(self) -> ContingencyType:
        """The orders contingency type."""
    @property
    def order_list_id(self) -> OrderListId | None:
        """The order list ID associated with the order."""
    @property
    def linked_order_ids(self) -> list | None:
        """The orders linked client order ID(s)."""
    @property
    def parent_order_id(self) -> ClientOrderId | None:
        """The parent client order ID."""
    @property
    def exec_algorithm_id(self) -> ExecAlgorithmId | None:
        """The execution algorithm ID for the order."""
    @property
    def exec_algorithm_params(self) -> dict | None:
        """The execution algorithm parameters for the order."""
    @property
    def exec_spawn_id(self) -> ClientOrderId | None:
        """The execution algorithm spawning client order ID."""
    @property
    def tags(self) -> list[str] | None:
        """The order custom user tags."""
    @property
    def init_id(self) -> UUID4:
        """The event ID of the `OrderInitialized` event."""
    @property
    def ts_init(self) -> int:
        """UNIX timestamp (nanoseconds) when the order was initialized."""
    @property
    def ts_submitted(self) -> int:
        """UNIX timestamp (nanoseconds) when the order was submitted (zero unless submitted)."""
    @property
    def ts_accepted(self) -> int:
        """UNIX timestamp (nanoseconds) when the order was accepted or first filled (zero unless accepted or filled)."""
    @property
    def ts_closed(self) -> int:
        """UNIX timestamp (nanoseconds) when the order closed / lifecycle completed (zero unless closed)."""
    @property
    def ts_last(self) -> int:
        """UNIX timestamp (nanoseconds) when the last order event occurred."""
    @property
    def symbol(self):
        """
        Return the orders ticker symbol.

        Returns
        -------
        Symbol
        """
    @property
    def venue(self):
        """
        Return the orders trading venue.

        Returns
        -------
        Venue
        """
    @property
    def status(self):
        """
        Return the orders current status.

        Returns
        -------
        OrderStatus
        """
    @property
    def init_event(self):
        """
        Return the initialization event for the order.

        Returns
        -------
        OrderInitialized
        """
    @property
    def last_event(self):
        """
        Return the last event applied to the order.

        Returns
        -------
        OrderEvent
        """
    @property
    def events(self):
        """
        Return the order events.

        Returns
        -------
        list[OrderEvent]
        """
    @property
    def venue_order_ids(self):
        """
        Return the venue order IDs.

        Returns
        -------
        list[VenueOrderId]
        """
    @property
    def trade_ids(self):
        """
        Return the trade match IDs.

        Returns
        -------
        list[TradeId]
        """
    @property
    def event_count(self):
        """
        Return the count of events applied to the order.

        Returns
        -------
        int
        """
    @property
    def has_price(self):
        """
        Return whether the order has a `price` property.

        Returns
        -------
        bool
        """
    @property
    def has_trigger_price(self):
        """
        Return whether the order has a `trigger_price` property.

        Returns
        -------
        bool
        """
    @property
    def has_activation_price(self):
        """
        Return whether the order has a `activation_price` property.

        Returns
        -------
        bool
        """
    @property
    def is_buy(self):
        """
        Return whether the order side is ``BUY``.

        Returns
        -------
        bool
        """
    @property
    def is_sell(self):
        """
        Return whether the order side is ``SELL``.

        Returns
        -------
        bool
        """
    @property
    def is_passive(self):
        """
        Return whether the order is passive (`order_type` **not** ``MARKET``).

        Returns
        -------
        bool
        """
    @property
    def is_aggressive(self):
        """
        Return whether the order is aggressive (`order_type` is ``MARKET``).

        Returns
        -------
        bool
        """
    @property
    def is_emulated(self):
        """
        Return whether the order is emulated and held in the local system.

        Returns
        -------
        bool
        """
    @property
    def is_active_local(self):
        """
        Return whether the order is active and held in the local system.

        An order is considered active local when its status is any of:
        - ``INITIALIZED``
        - ``EMULATED``
        - ``RELEASED``

        Returns
        -------
        bool
        """
    @property
    def is_primary(self):
        """
        Return whether the order is the primary for an execution algorithm sequence.

        Returns
        -------
        bool
        """
    @property
    def is_spawned(self):
        """
        Return whether the order was spawned as part of an execution algorithm sequence.

        Returns
        -------
        bool
        """
    @property
    def is_contingency(self):
        """
        Return whether the order has a contingency (`contingency_type` is not ``NO_CONTINGENCY``).

        Returns
        -------
        bool
        """
    @property
    def is_parent_order(self):
        """
        Return whether the order has **at least** one child order.

        Returns
        -------
        bool
        """
    @property
    def is_child_order(self):
        """
        Return whether the order has a parent order.

        Returns
        -------
        bool
        """
    @property
    def is_inflight(self):
        """
        Return whether the order is in-flight (order request sent to the trading venue).

        An order is considered in-flight when its status is any of:
        - ``SUBMITTED``
        - ``PENDING_UPDATE``
        - ``PENDING_CANCEL``

        Returns
        -------
        bool

        Warnings
        --------
        An emulated order is never considered in-flight.
        """
    @property
    def is_open(self):
        """
        Return whether the order is open at the trading venue.

        An order is considered open when its status is any of:
        - ``ACCEPTED``
        - ``TRIGGERED``
        - ``PENDING_UPDATE``
        - ``PENDING_CANCEL``
        - ``PARTIALLY_FILLED``

        Returns
        -------
        bool

        Warnings
        --------
        An emulated order is never considered open.
        """
    @property
    def is_canceled(self):
        """
        Return whether current `status` is ``CANCELED``.

        Returns
        -------
        bool
        """
    @property
    def is_closed(self):
        """
        Return whether the order is closed (lifecycle completed).

        An order is considered closed when its status can no longer change.
        The possible statuses of closed orders include;

        - ``DENIED``
        - ``REJECTED``
        - ``CANCELED``
        - ``EXPIRED``
        - ``FILLED``

        Returns
        -------
        bool
        """
    @property
    def is_pending_update(self):
        """
        Return whether the current `status` is ``PENDING_UPDATE``.

        Returns
        -------
        bool
        """
    @property
    def is_pending_cancel(self):
        """
        Return whether the current `status` is ``PENDING_CANCEL``.

        Returns
        -------
        bool
        """
    @staticmethod
    def opposite_side(side: OrderSide) -> OrderSide:
        """
        Return the opposite order side from the given side.

        Parameters
        ----------
        side : OrderSide {``BUY``, ``SELL``}
        The original order side.

        Returns
        -------
        OrderSide

        Raises
        ------
        ValueError
        If `side` is invalid.
        """
    @staticmethod
    def closing_side(position_side: PositionSide) -> OrderSide:
        """
        Return the order side needed to close a position with the given side.

        Parameters
        ----------
        position_side : PositionSide {``LONG``, ``SHORT``}
        The side of the position to close.

        Returns
        -------
        OrderSide

        Raises
        ------
        ValueError
        If `position_side` is ``FLAT`` or invalid.
        """
    def info(self) -> str:
        """
        Return a summary description of the order.

        Returns
        -------
        str
        """
    def status_string(self) -> str:
        """
        Return the orders current status as a string.

        Returns
        -------
        str
        """
    def side_string(self) -> str:
        """
        Return the orders side as a string.

        Returns
        -------
        str
        """
    def type_string(self) -> str:
        """
        Return the orders type as a string.

        Returns
        -------
        str
        """
    def tif_string(self) -> str:
        """
        Return the orders time in force as a string.

        Returns
        -------
        str
        """
    def to_dict(self) -> dict:
        """
        Return a dictionary representation of this object.

        Returns
        -------
        dict[str, object]
        """
    def set_quote_quantity(self, value: bool) -> None: ...
    def would_reduce_only(self, position_side: PositionSide, position_qty: Quantity) -> bool:
        """
        Whether the current order would only reduce the given position if applied
        in full.

        Parameters
        ----------
        position_side : PositionSide {``FLAT``, ``LONG``, ``SHORT``}
        The side of the position to check against.
        position_qty : Quantity
        The quantity of the position to check against.

        Returns
        -------
        bool
        """
    def commissions(self) -> list:
        """
        Return the total commissions generated by the order.

        Returns
        -------
        list[Money]
        """
    def apply(self, event: OrderEvent) -> None:
        """
        Apply the given order event to the order.

        Parameters
        ----------
        event : OrderEvent
        The order event to apply.

        Raises
        ------
        ValueError
        If `self.client_order_id` is not equal to `event.client_order_id`.
        ValueError
        If `self.venue_order_id` and `event.venue_order_id` are both not ``None``, and are not equal.
        InvalidStateTrigger
        If `event` is not a valid trigger from the current `order.status`.
        KeyError
        If `event` is `OrderFilled` and `event.trade_id` already applied to the order.
        """
    def to_own_book_order(self) -> nautilus_pyo3.OwnBookOrder:
        """
        Returns an own/user order representation of this order.

        Returns
        -------
        nautilus_pyo3.OwnBookOrder
        """
    def is_duplicate_fill(self, fill: OrderFilled) -> bool:
        """
        Return whether a fill with matching trade_id, side, qty, and price already exists.

        Parameters
        ----------
        fill : OrderFilled
        The fill event to check.

        Returns
        -------
        bool
        """

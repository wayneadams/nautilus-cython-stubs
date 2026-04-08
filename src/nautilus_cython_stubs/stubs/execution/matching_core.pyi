# -------------------------------------------------------------------------------------------------
#  Auto-generated stub for nautilus_trader.execution.matching_core
#  Do not edit manually — regenerate with: python scripts/generate_stubs.py
# -------------------------------------------------------------------------------------------------

from __future__ import annotations

from typing import Callable
from typing import Any, Callable

from nautilus_trader.model.enums import LiquiditySide
from nautilus_trader.model.enums import OrderSide
from nautilus_trader.model.identifiers import ClientOrderId
from nautilus_trader.model.identifiers import InstrumentId
from nautilus_trader.model.objects import Price
from nautilus_trader.model.orders.base import Order

class MatchingCore:
    """
    Provides a generic order matching core.

    Parameters
    ----------
    instrument_id : InstrumentId
    The instrument ID for the matching core.
    price_increment : Price
    The minimum price increment (tick size) for the matching core.
    trigger_stop_order : Callable[[Order], None]
    The callable when a stop order is triggered.
    fill_market_order : Callable[[Order], None]
    The callable when a market order is filled.
    fill_limit_order : Callable[[Order], None]
    The callable when a limit order is filled.
    """
    def __init__(self, instrument_id: InstrumentId, price_increment: Price, trigger_stop_order not None: Callable, fill_market_order not None: Callable, fill_limit_order not None: Callable) -> None: ...
    @property
    def bid_raw(self) -> int: ...
    @property
    def ask_raw(self) -> int: ...
    @property
    def last_raw(self) -> int: ...
    @property
    def is_bid_initialized(self) -> bool: ...
    @property
    def is_ask_initialized(self) -> bool: ...
    @property
    def is_last_initialized(self) -> bool: ...
    @property
    def instrument_id(self) -> InstrumentId:
        """
        Return the instrument ID for the matching core.

        Returns
        -------
        InstrumentId
        """
    @property
    def price_precision(self) -> int:
        """
        Return the instruments price precision for the matching core.

        Returns
        -------
        int
        """
    @property
    def price_increment(self) -> Price:
        """
        Return the instruments minimum price increment (tick size) for the matching core.

        Returns
        -------
        Price
        """
    @property
    def bid(self) -> Price | None:
        """
        Return the current bid price for the matching core.

        Returns
        -------
        Price or ``None``
        """
    @property
    def ask(self) -> Price | None:
        """
        Return the current ask price for the matching core.

        Returns
        -------
        Price or ``None``
        """
    @property
    def last(self) -> Price | None:
        """
        Return the current last price for the matching core.

        Returns
        -------
        Price or ``None``
        """
    def get_order(self, client_order_id: ClientOrderId) -> Order: ...
    def order_exists(self, client_order_id: ClientOrderId) -> bool: ...
    def get_orders(self) -> list: ...
    def get_orders_bid(self) -> list: ...
    def get_orders_ask(self) -> list: ...
    def reset(self) -> None: ...
    def add_order(self, order: Order) -> None: ...
    def delete_order(self, order: Order) -> None: ...
    def iterate(self, timestamp_ns: int) -> None: ...
    def match_order(self, order: Order, initial: bool = ...) -> None:
        """
        Match the given order.

        Parameters
        ----------
        order : Order
        The order to match.
        initial : bool, default False
        If this is an initial match.

        Raises
        ------
        TypeError
        If the `order.order_type` is an invalid type for the core (e.g. `MARKET`).
        """
    def match_limit_order(self, order: Order) -> None: ...
    def match_stop_market_order(self, order: Order) -> None: ...
    def match_stop_limit_order(self, order: Order, initial: bool) -> None: ...
    def match_market_if_touched_order(self, order: Order) -> None: ...
    def match_limit_if_touched_order(self, order: Order, initial: bool) -> None: ...
    def match_trailing_stop_market_order(self, order: Order) -> None: ...
    def match_trailing_stop_limit_order(self, order: Order, initial: bool) -> None: ...
    def is_limit_marketable(self, side: OrderSide, price: Price) -> bool: ...
    def set_fill_limit_inside_spread(self, value: bool) -> None: ...
    def is_limit_fillable(self, side: OrderSide, price: Price) -> bool: ...
    def is_stop_triggered(self, side: OrderSide, trigger_price: Price) -> bool: ...
    def is_touch_triggered(self, side: OrderSide, trigger_price: Price) -> bool: ...

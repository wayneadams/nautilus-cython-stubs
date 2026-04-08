# -------------------------------------------------------------------------------------------------
#  Auto-generated stub for nautilus_trader.model.orders.list
#  Do not edit manually — regenerate with: python scripts/generate_stubs.py
# -------------------------------------------------------------------------------------------------

from __future__ import annotations


from nautilus_trader.model.identifiers import InstrumentId
from nautilus_trader.model.identifiers import OrderListId
from nautilus_trader.model.identifiers import StrategyId
from nautilus_trader.model.orders.base import Order

class OrderList:
    """
    Represents a list of bulk or related contingent orders.

    All orders must be for the same instrument ID.

    Parameters
    ----------
    order_list_id : OrderListId
    The order list ID.
    orders : list[Order]
    The contained orders list.

    Raises
    ------
    ValueError
    If `orders` is empty.
    ValueError
    If `orders` contains a type other than `Order`.
    ValueError
    If orders contain different instrument IDs (must all be the same instrument).
    """
    def __init__(self, order_list_id: OrderListId, orders: list) -> None: ...
    def __eq__(self, other: OrderList) -> bool: ...
    def __hash__(self) -> int: ...
    def __len__(self) -> int: ...
    def __repr__(self) -> str: ...
    @property
    def id(self) -> OrderListId:
        """The order list ID."""
    @property
    def instrument_id(self) -> InstrumentId:
        """The instrument ID associated with the list."""
    @property
    def strategy_id(self) -> StrategyId:
        """The strategy ID associated with the list."""
    @property
    def orders(self) -> list:
        """The contained orders list."""
    @property
    def first(self) -> Order:
        """The first order in the list (typically the parent)."""
    @property
    def ts_init(self) -> int:
        """UNIX timestamp (nanoseconds) when the object was initialized."""
    def is_bracket(self) -> bool:
        """
        Return whether this order list represents a bracket order.

        A bracket order has exactly 3 orders: an entry order (OTO contingency)
        with exactly 2 child orders (OUO contingency, not OCO) that are
        reduce-only TP/SL orders.

        Returns
        -------
        bool
        """

# -------------------------------------------------------------------------------------------------
#  Auto-generated stub for nautilus_trader.model.position
#  Do not edit manually — regenerate with: python scripts/generate_stubs.py
# -------------------------------------------------------------------------------------------------

from __future__ import annotations


from nautilus_trader.model.enums import InstrumentClass
from nautilus_trader.model.enums import OrderSide
from nautilus_trader.model.enums import PositionSide
from nautilus_trader.model.events.order import OrderFilled
from nautilus_trader.model.events.position import PositionAdjusted
from nautilus_trader.model.identifiers import AccountId
from nautilus_trader.model.identifiers import ClientOrderId
from nautilus_trader.model.identifiers import InstrumentId
from nautilus_trader.model.identifiers import PositionId
from nautilus_trader.model.identifiers import StrategyId
from nautilus_trader.model.identifiers import TradeId
from nautilus_trader.model.identifiers import TraderId
from nautilus_trader.model.objects import Currency
from nautilus_trader.model.objects import Money
from nautilus_trader.model.objects import Price
from nautilus_trader.model.objects import Quantity
from nautilus_trader.model.instruments.base import Instrument

class Position:
    """
    Represents a position in a market.

    The position ID may be assigned at the trading venue, or can be system
    generated depending on a strategies OMS (Order Management System) settings.

    Parameters
    ----------
    instrument : Instrument
    The trading instrument for the position.
    fill : OrderFilled
    The order fill event which opened the position.

    Raises
    ------
    ValueError
    If `instrument.id` is not equal to `fill.instrument_id`.
    ValueError
    If `fill.position_id` is ``None``.
    """
    def __init__(self, instrument: Instrument, fill: OrderFilled) -> None: ...
    def __eq__(self, other: Position) -> bool: ...
    def __hash__(self) -> int: ...
    def __repr__(self) -> str: ...
    @property
    def trader_id(self) -> TraderId:
        """The trader ID associated with the position."""
    @property
    def strategy_id(self) -> StrategyId:
        """The strategy ID associated with the position."""
    @property
    def instrument_id(self) -> InstrumentId:
        """The position instrument ID."""
    @property
    def id(self) -> PositionId:
        """The position ID."""
    @property
    def account_id(self) -> AccountId:
        """The account ID associated with the position."""
    @property
    def opening_order_id(self) -> ClientOrderId:
        """The client order ID for the order which opened the position."""
    @property
    def closing_order_id(self) -> ClientOrderId | None:
        """The client order ID for the order which closed the position."""
    @property
    def entry(self) -> OrderSide:
        """The position entry order side."""
    @property
    def side(self) -> PositionSide:
        """The current position side."""
    @property
    def signed_qty(self) -> float:
        """The current signed quantity (positive for position side ``LONG``, negative for ``SHORT``)."""
    @property
    def quantity(self) -> Quantity:
        """The current open quantity."""
    @property
    def peak_qty(self) -> Quantity:
        """The peak directional quantity reached by the position."""
    @property
    def price_precision(self) -> int:
        """The price precision for the position."""
    @property
    def size_precision(self) -> int:
        """The size precision for the position."""
    @property
    def multiplier(self) -> Quantity:
        """The multiplier for the positions instrument."""
    @property
    def is_inverse(self) -> bool:
        """If the quantity is expressed in quote currency."""
    @property
    def is_spot_currency(self) -> bool:
        """If the instrument is a spot currency pair."""
    @property
    def instrument_class(self) -> InstrumentClass:
        """The position instrument class."""
    @property
    def quote_currency(self) -> Currency:
        """The position quote currency."""
    @property
    def base_currency(self) -> Currency | None:
        """The position base currency (if applicable)."""
    @property
    def settlement_currency(self) -> Currency:
        """The position settlement currency (for PnL)."""
    @property
    def ts_init(self) -> int:
        """UNIX timestamp (nanoseconds) when the object was initialized."""
    @property
    def ts_opened(self) -> int:
        """UNIX timestamp (nanoseconds) when the position was opened."""
    @property
    def ts_last(self) -> int:
        """UNIX timestamp (nanoseconds) when the last event occurred."""
    @property
    def ts_closed(self) -> int:
        """UNIX timestamp (nanoseconds) when the position was closed (zero unless closed)."""
    @property
    def duration_ns(self) -> int:
        """The total open duration in nanoseconds (zero unless closed)."""
    @property
    def avg_px_open(self) -> float:
        """The average open price."""
    @property
    def avg_px_close(self) -> float:
        """The average close price."""
    @property
    def realized_return(self) -> float:
        """The current realized return for the position."""
    @property
    def realized_pnl(self) -> Money | None:
        """The current realized PnL for the position (including commissions)."""
    @property
    def symbol(self):
        """
        Return the positions ticker symbol.

        Returns
        -------
        Symbol
        """
    @property
    def venue(self):
        """
        Return the positions trading venue.

        Returns
        -------
        Venue
        """
    @property
    def client_order_ids(self):
        """
        Return the client order IDs associated with the position.

        Returns
        -------
        list[ClientOrderId]

        Notes
        -----
        Guaranteed not to contain duplicate IDs.
        """
    @property
    def venue_order_ids(self):
        """
        Return the venue order IDs associated with the position.

        Returns
        -------
        list[VenueOrderId]

        Notes
        -----
        Guaranteed not to contain duplicate IDs.
        """
    @property
    def trade_ids(self):
        """
        Return the trade match IDs associated with the position.

        Returns
        -------
        list[TradeId]
        """
    @property
    def events(self):
        """
        Return the order fill events for the position.

        Returns
        -------
        list[Event]
        """
    @property
    def adjustments(self):
        """
        Return the position adjustment events.

        Returns
        -------
        list[PositionAdjusted]
        """
    @property
    def last_event(self):
        """
        Return the last order fill event (if any after purging).

        Returns
        -------
        OrderFilled or ``None``
        """
    @property
    def last_trade_id(self):
        """
        Return the last trade match ID for the position (if any after purging).

        Returns
        -------
        TradeId or ``None``
        """
    @property
    def event_count(self):
        """
        Return the count of order fill events applied to the position.

        Returns
        -------
        int
        """
    @property
    def is_open(self):
        """
        Return whether the position side is **not** ``FLAT``.

        Returns
        -------
        bool
        """
    @property
    def is_closed(self):
        """
        Return whether the position side is ``FLAT``.

        Returns
        -------
        bool
        """
    @property
    def is_long(self):
        """
        Return whether the position side is ``LONG``.

        Returns
        -------
        bool
        """
    @property
    def is_short(self):
        """
        Return whether the position side is ``SHORT``.

        Returns
        -------
        bool
        """
    @staticmethod
    def side_from_order_side(side: OrderSide):
        """
        Return the position side resulting from the given order side (from ``FLAT``).

        Parameters
        ----------
        side : OrderSide {``BUY``, ``SELL``}
        The order side

        Returns
        -------
        PositionSide
        """
    def info(self) -> str:
        """
        Return a summary description of the position.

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
    def closing_order_side(self) -> OrderSide:
        """
        Return the closing order side for the position.

        If the position is ``FLAT`` then will return ``NO_ORDER_SIDE``.

        Returns
        -------
        OrderSide
        """
    def is_opposite_side(self, side: OrderSide) -> bool:
        """
        Return a value indicating whether the given order side is opposite to
        the current position side.

        Parameters
        ----------
        side : OrderSide {``BUY``, ``SELL``}

        Returns
        -------
        bool
        True if side is opposite, else False.
        """
    def apply(self, fill: OrderFilled) -> None:
        """
        Applies the given order fill event to the position.

        If the position is FLAT prior to applying `fill`, the position state is reset
        (clearing existing events, commissions, etc.) before processing the new fill.

        Parameters
        ----------
        fill : OrderFilled
        The order fill event to apply.

        Raises
        ------
        KeyError
        If `fill.trade_id` already applied to the position.
        """
    def apply_adjustment(self, adjustment: PositionAdjusted) -> None:
        """
        Applies a position adjustment event.

        This method handles adjustments to position quantity or realized PnL that occur
        outside of normal order fills, such as:
        - Commission adjustments in base currency (crypto spot markets)
        - Funding payments (perpetual futures)

        The adjustment event is stored in the position's adjustment history for full audit trail.

        Parameters
        ----------
        adjustment : PositionAdjusted
        The position adjustment event to apply.
        """
    def notional_value(self, price: Price, target_currency: Currency = ..., conversion_price: Price = ...) -> Money:
        """
        Return the current notional value of the position, using a reference
        price for the calculation (e.g., bid, ask, mid, last, or mark).

        - For a standard (non-inverse) instrument, the notional is returned in the quote currency.
        - For an inverse instrument, the notional is returned in the base currency, with
        the calculation scaled by 1 / price.

        If `target_currency` and `conversion_price` are provided, the notional
        value will be converted to the target currency.

        Parameters
        ----------
        price : Price
        The reference price for the calculation. This could be the last, mid, bid, ask,
        a mark-to-market price, or any other suitably representative value.
        target_currency : Currency, optional
        The target currency for conversion.
        conversion_price : Price, optional
        The price to use for currency conversion.

        Returns
        -------
        Money
        Denominated in quote currency for standard instruments, or base currency if inverse.
        """
    def cross_notional_value(self, price: Price, quote_price: Price, base_price: Price, target_currency: Currency) -> Money:
        """
        Return the current notional value of the position in a cross/target currency.

        The `quote_price` is the Quote/Target conversion price, and `base_price`
        is the Base/Target conversion price.

        Parameters
        ----------
        price : Price
        The reference price for the calculation.
        quote_price : Price
        The Quote/Target conversion price.
        base_price : Price
        The Base/Target conversion price.
        target_currency : Currency
        The target currency for conversion.

        Returns
        -------
        Money
        """
    def calculate_pnl(self, avg_px_open: float, avg_px_close: float, quantity: Quantity) -> Money:
        """
        Return a calculated PnL in the instrument's settlement currency.

        Parameters
        ----------
        avg_px_open : double
        The average open price.
        avg_px_close : double
        The average close price.
        quantity : Quantity
        The quantity for the calculation.

        Returns
        -------
        Money
        Denominated in settlement currency.
        """
    def unrealized_pnl(self, price: Price) -> Money:
        """
        Return the unrealized PnL for the position, using a reference
        price for the calculation (e.g., bid, ask, mid, last, or mark).

        Parameters
        ----------
        price : Price
        The reference price for the calculation. This could be the last, mid, bid, ask,
        a mark-to-market price, or any other suitably representative value.

        Returns
        -------
        Money
        Denominated in settlement currency.
        """
    def total_pnl(self, price: Price) -> Money:
        """
        Return the total PnL for the position, using a reference
        price for the calculation (e.g., bid, ask, mid, last, or mark).

        Parameters
        ----------
        price : Price
        The reference price for the calculation. This could be the last, mid, bid, ask,
        a mark-to-market price, or any other suitably representative value.

        Returns
        -------
        Money
        Denominated in settlement currency.
        """
    def commissions(self) -> list:
        """
        Return the total commissions generated by the position.

        Returns
        -------
        list[Money]
        """
    def purge_events_for_order(self, client_order_id: ClientOrderId) -> None:
        """
        Purge all order events for the given client order ID.

        After purging, the position is rebuilt from remaining fills. If no fills
        remain, the position is reset to an empty shell with all history cleared
        (including timestamps), making it eligible for immediate cache cleanup.

        Parameters
        ----------
        client_order_id : ClientOrderId
        The client order ID for the events to purge.
        """

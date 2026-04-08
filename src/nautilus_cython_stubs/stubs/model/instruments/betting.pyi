# -------------------------------------------------------------------------------------------------
#  Auto-generated stub for nautilus_trader.model.instruments.betting
#  Do not edit manually — regenerate with: python scripts/generate_stubs.py
# -------------------------------------------------------------------------------------------------

from __future__ import annotations

from decimal import Decimal
from datetime import datetime

from nautilus_trader.model.enums import OrderSide
from nautilus_trader.model.instruments.base import Instrument
from nautilus_trader.model.objects import Money
from nautilus_trader.model.objects import Price
from nautilus_trader.model.objects import Quantity

def null_handicap() -> float: ...
def order_side_to_bet_side(order_side: OrderSide) -> Any: ...

class BettingInstrument(Instrument):
    """Represents an instrument in a betting market."""
    def __init__(self, venue_name: str, event_type_id: int, event_type_name: str, competition_id: int, competition_name: str, event_id: int, event_name: str, event_country_code: str, event_open_date: datetime, betting_type: str, market_id: str, market_name: str, market_start_time: datetime, market_type: str, selection_id: int, selection_name: str, currency: str, selection_handicap: float, price_precision: int8_t, size_precision: int8_t, ts_event: int, ts_init: int, Quantity max_quantity: Quantity | None = None, Quantity min_quantity: Quantity | None = None, Money max_notional: Money | None = None, Money min_notional: Money | None = None, Price max_price: Price | None = None, Price min_price: Price | None = None, margin_init: Decimal | None = None, margin_maint: Decimal | None = None, maker_fee: Decimal | None = None, taker_fee: Decimal | None = None, tick_scheme_name: str = None, info: dict = None) -> None: ...
    @property
    def event_type_id(self) -> int: ...
    @property
    def event_type_name(self) -> str: ...
    @property
    def competition_id(self) -> int: ...
    @property
    def competition_name(self) -> str: ...
    @property
    def event_id(self) -> int: ...
    @property
    def event_name(self) -> str: ...
    @property
    def event_country_code(self) -> str: ...
    @property
    def event_open_date(self) -> datetime: ...
    @property
    def betting_type(self) -> str: ...
    @property
    def market_id(self) -> str: ...
    @property
    def market_name(self) -> str: ...
    @property
    def market_start_time(self) -> datetime: ...
    @property
    def market_type(self) -> str: ...
    @property
    def selection_id(self) -> int: ...
    @property
    def selection_name(self) -> str: ...
    @property
    def selection_handicap(self) -> float: ...
    @staticmethod
    def from_dict(values: dict) -> BettingInstrument:
        """
        Return an instrument from the given initialization values.

        Parameters
        ----------
        values : dict[str, object]
        The values to initialize the instrument with.

        Returns
        -------
        BettingInstrument
        """
    @staticmethod
    def to_dict(obj: BettingInstrument) -> dict[str, Any]:
        """
        Return a dictionary representation of this object.

        Returns
        -------
        dict[str, object]
        """

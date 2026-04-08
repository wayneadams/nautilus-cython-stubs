# -------------------------------------------------------------------------------------------------
#  Auto-generated stub for nautilus_trader.adapters.betfair.orderbook
#  Do not edit manually — regenerate with: python scripts/generate_stubs.py
# -------------------------------------------------------------------------------------------------

from __future__ import annotations


from nautilus_trader.model.book import OrderBook
from nautilus_trader.model.identifiers import InstrumentId
from nautilus_trader.model.objects import Price
from nautilus_trader.model.objects import Quantity

def create_betfair_order_book(instrument_id: InstrumentId) -> OrderBook: ...
def betfair_float_to_price(value: float) -> Price: ...
def betfair_float_to_quantity(value: float) -> Quantity: ...

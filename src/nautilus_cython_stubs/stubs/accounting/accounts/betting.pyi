# -------------------------------------------------------------------------------------------------
#  Auto-generated stub for nautilus_trader.accounting.accounts.betting
#  Do not edit manually — regenerate with: python scripts/generate_stubs.py
# -------------------------------------------------------------------------------------------------

from __future__ import annotations


from nautilus_trader.accounting.accounts.cash import CashAccount
from nautilus_trader.model.enums import OrderSide
from nautilus_trader.model.instruments.base import Instrument
from nautilus_trader.model.objects import Money
from nautilus_trader.model.objects import Price
from nautilus_trader.model.objects import Quantity

def stake(quantity: Quantity, price: Price): ...
def liability(quantity: Quantity, price: Price, side: OrderSide): ...
def win_payoff(quantity: Quantity, price: Price, side: OrderSide): ...
def lose_payoff(quantity: Quantity, side: OrderSide): ...
def exposure(quantity: Quantity, price: Price, side: OrderSide): ...

class BettingAccount(CashAccount):
    """Provides a betting account."""
    def calculate_balance_locked(self, instrument: Instrument, side: OrderSide, quantity: Quantity, price: Price, use_quote_for_inverse: bool = ...) -> Money:
        """
        Calculate the locked balance.

        Parameters
        ----------
        instrument : Instrument
        The instrument for the calculation.
        side : OrderSide {``BUY``, ``SELL``}
        The order side.
        quantity : Quantity
        The order quantity.
        price : Price
        The order price.
        use_quote_for_inverse : bool
        Not applicable for betting accounts.

        Returns
        -------
        Money
        """

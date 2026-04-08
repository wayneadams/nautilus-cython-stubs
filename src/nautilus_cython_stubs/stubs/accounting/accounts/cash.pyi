# -------------------------------------------------------------------------------------------------
#  Auto-generated stub for nautilus_trader.accounting.accounts.cash
#  Do not edit manually — regenerate with: python scripts/generate_stubs.py
# -------------------------------------------------------------------------------------------------

from __future__ import annotations


from nautilus_trader.accounting.accounts.base import Account
from nautilus_trader.model.enums import OrderSide
from nautilus_trader.model.identifiers import InstrumentId
from nautilus_trader.model.instruments.base import Instrument
from nautilus_trader.model.objects import Money
from nautilus_trader.model.objects import Price
from nautilus_trader.model.objects import Quantity
from nautilus_trader.model.events.account import AccountState

class CashAccount(Account):
    """
    Provides a cash account.

    Parameters
    ----------
    event : AccountState
    The initial account state event.
    calculate_account_state : bool, optional
    If the account state should be calculated from order fills.
    allow_borrowing : bool, optional
    If borrowing is allowed (negative balances).

    Raises
    ------
    ValueError
    If `event.account_type` is not equal to ``CASH``.
    """
    def __init__(self, event: AccountState, calculate_account_state: bool = False, allow_borrowing: bool = False) -> None: ...
    @property
    def allow_borrowing(self) -> bool:
        """If borrowing is allowed (negative balances)."""
    @staticmethod
    def to_dict(obj: CashAccount): ...
    @staticmethod
    def from_dict(values: dict): ...
    def update_balance_locked(self, instrument_id: InstrumentId, locked: Money) -> None:
        """
        Update the balance locked for the given instrument ID and currency.

        Parameters
        ----------
        instrument_id : InstrumentId
        The instrument ID for the update.
        locked : Money
        The locked balance for the instrument.

        Raises
        ------
        ValueError
        If `locked` is negative (< 0).

        Warnings
        --------
        System method (not intended to be called by user code).
        """
    def clear_balance_locked(self, instrument_id: InstrumentId) -> None:
        """
        Clear all balances locked for the given instrument ID.

        Parameters
        ----------
        instrument_id : InstrumentId
        The instrument for which to clear all locked balances.
        """
    def calculate_balance_locked(self, instrument: Instrument, side: OrderSide, quantity: Quantity, price: Price, use_quote_for_inverse: bool = ...) -> Money:
        """
        Calculate the locked balance.

        Result will be in quote currency for standard instruments, or base
        currency for inverse instruments.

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
        If inverse instrument calculations use quote currency (instead of base).

        Returns
        -------
        Money
        """

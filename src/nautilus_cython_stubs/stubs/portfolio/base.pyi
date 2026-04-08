# -------------------------------------------------------------------------------------------------
#  Auto-generated stub for nautilus_trader.portfolio.base
#  Do not edit manually — regenerate with: python scripts/generate_stubs.py
# -------------------------------------------------------------------------------------------------

from __future__ import annotations


from nautilus_trader.accounting.accounts.base import Account
from nautilus_trader.model.identifiers import AccountId
from nautilus_trader.model.identifiers import InstrumentId
from nautilus_trader.model.identifiers import Venue
from nautilus_trader.model.objects import Currency
from nautilus_trader.model.objects import Money
from nautilus_trader.model.objects import Price

class PortfolioFacade:
    """Provides a read-only facade for a `Portfolio`."""
    @property
    def initialized(self) -> bool:
        """If the portfolio is initialized."""
    def account(self, venue: Venue = ..., account_id: AccountId = ...) -> Account:
        """Abstract method (implement in subclass)."""
    def balances_locked(self, venue: Venue = ..., account_id: AccountId = ...) -> dict:
        """Abstract method (implement in subclass)."""
    def margins_init(self, venue: Venue = ..., account_id: AccountId = ...) -> dict:
        """Abstract method (implement in subclass)."""
    def margins_maint(self, venue: Venue = ..., account_id: AccountId = ...) -> dict:
        """Abstract method (implement in subclass)."""
    def realized_pnls(self, venue: Venue = ..., account_id: AccountId = ..., target_currency: Currency = ...) -> dict:
        """Abstract method (implement in subclass)."""
    def unrealized_pnls(self, venue: Venue = ..., account_id: AccountId = ..., target_currency: Currency = ...) -> dict:
        """Abstract method (implement in subclass)."""
    def total_pnls(self, venue: Venue = ..., account_id: AccountId = ..., target_currency: Currency = ...) -> dict:
        """Abstract method (implement in subclass)."""
    def net_exposures(self, venue: Venue = ..., account_id: AccountId = ..., target_currency: Currency = ...) -> dict:
        """Abstract method (implement in subclass)."""
    def realized_pnl(self, instrument_id: InstrumentId, account_id: AccountId = ..., target_currency: Currency = ...) -> Money:
        """Abstract method (implement in subclass)."""
    def unrealized_pnl(self, instrument_id: InstrumentId, price: Price = ..., account_id: AccountId = ..., target_currency: Currency = ...) -> Money:
        """Abstract method (implement in subclass)."""
    def total_pnl(self, instrument_id: InstrumentId, price: Price = ..., account_id: AccountId = ..., target_currency: Currency = ...) -> Money:
        """Abstract method (implement in subclass)."""
    def net_exposure(self, instrument_id: InstrumentId, price: Price = ..., account_id: AccountId = ..., target_currency: Currency = ...) -> Money:
        """Abstract method (implement in subclass)."""
    def net_position(self, instrument_id: InstrumentId, account_id: AccountId = ...) -> Any:
        """Abstract method (implement in subclass)."""
    def is_net_long(self, instrument_id: InstrumentId, account_id: AccountId = ...) -> bool:
        """Abstract method (implement in subclass)."""
    def is_net_short(self, instrument_id: InstrumentId, account_id: AccountId = ...) -> bool:
        """Abstract method (implement in subclass)."""
    def is_flat(self, instrument_id: InstrumentId, account_id: AccountId = ...) -> bool:
        """Abstract method (implement in subclass)."""
    def is_completely_flat(self, account_id: AccountId = ...) -> bool:
        """Abstract method (implement in subclass)."""

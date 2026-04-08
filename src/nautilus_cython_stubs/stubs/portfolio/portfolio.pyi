# -------------------------------------------------------------------------------------------------
#  Auto-generated stub for nautilus_trader.portfolio.portfolio
#  Do not edit manually — regenerate with: python scripts/generate_stubs.py
# -------------------------------------------------------------------------------------------------

from __future__ import annotations

from decimal import Decimal
from nautilus_trader.portfolio.config import PortfolioConfig
from typing import Any

from nautilus_trader.accounting.accounts.base import Account
from nautilus_trader.accounting.manager import AccountsManager
from nautilus_trader.cache.cache import Cache
from nautilus_trader.common.component import Clock
from nautilus_trader.common.component import Logger
from nautilus_trader.common.component import MessageBus
from nautilus_trader.model.enums import PriceType
from nautilus_trader.model.data import Bar
from nautilus_trader.model.data import QuoteTick
from nautilus_trader.model.events.account import AccountState
from nautilus_trader.model.events.order import OrderEvent
from nautilus_trader.model.events.position import PositionEvent
from nautilus_trader.model.identifiers import AccountId
from nautilus_trader.model.identifiers import InstrumentId
from nautilus_trader.model.identifiers import PositionId
from nautilus_trader.model.identifiers import Venue
from nautilus_trader.model.instruments.base import Instrument
from nautilus_trader.model.objects import Currency
from nautilus_trader.model.objects import Money
from nautilus_trader.model.objects import Price
from nautilus_trader.model.position import Position
from nautilus_trader.portfolio.base import PortfolioFacade
from nautilus_trader.cache.base import CacheFacade

class Portfolio(PortfolioFacade):
    """
    Provides a trading portfolio.

    Currently there is a limitation of one account per ``ExecutionClient``
    instance.

    Parameters
    ----------
    msgbus : MessageBus
    The message bus for the engine.
    cache : CacheFacade
    The read-only cache for the portfolio.
    clock : Clock
    The clock for the portfolio.
    config : PortfolioConfig
    The configuration for the instance.

    Raises
    ------
    TypeError
    If `config` is not of type `PortfolioConfig`.
    """
    def __init__(self, msgbus: MessageBus, cache: CacheFacade, clock: Clock, config: PortfolioConfig | None = None) -> None: ...
    def set_use_mark_prices(self, value: bool) -> None:
        """
        Set the `use_mark_prices` setting with the given `value`.

        Parameters
        ----------
        value : bool
        The value to set.
        """
    def set_use_mark_xrates(self, value: bool) -> None:
        """
        Set the `use_mark_xrates` setting with the given `value`.

        Parameters
        ----------
        value : bool
        The value to set.
        """
    def initialize_orders(self) -> None:
        """
        Initialize the portfolios orders.

        Performs all account calculations for the current orders state.
        """
    def initialize_positions(self) -> None:
        """
        Initialize the portfolios positions.

        Performs all account calculations for the current position state.
        """
    def update_quote_tick(self, tick: QuoteTick) -> None:
        """
        Update the portfolio with the given quote tick.

        Clears the cached unrealized PnL for the associated instrument, and
        performs any initialization calculations which may have been pending
        an update.

        Parameters
        ----------
        quote_tick : QuoteTick
        The quote tick to update with.
        """
    def update_mark_price(self, mark_price: Any) -> None:
        """Update the portfolio with the given mark price."""
    def update_bar(self, bar: Bar) -> None:
        """
        Update the portfolio with the given bar.

        Clears the cached unrealized PnL for the associated instrument, and
        performs any initialization calculations which may have been pending
        an update.

        Parameters
        ----------
        bar : Bar
        The bar to update with.
        """
    def update_account(self, event: AccountState) -> None:
        """
        Apply the given account state.

        Parameters
        ----------
        event : AccountState
        The account state to apply.
        """
    def update_order(self, event: OrderEvent) -> None:
        """
        Update the portfolio with the given order.

        Parameters
        ----------
        event : OrderEvent
        The event to update with.
        """
    def update_position(self, event: PositionEvent) -> None:
        """
        Update the portfolio with the given position event.

        Parameters
        ----------
        event : PositionEvent
        The event to update with.
        """
    def on_order_event(self, event: OrderEvent) -> None:
        """
        Actions to be performed on receiving an order event.

        Parameters
        ----------
        event : OrderEvent
        The event received.
        """
    def on_position_event(self, event: PositionEvent) -> None:
        """
        Actions to be performed on receiving a position event.

        Parameters
        ----------
        event : PositionEvent
        The event received.
        """
    def reset(self) -> None:
        """
        Reset the portfolio.

        All stateful fields are reset to their initial value.
        """
    def dispose(self) -> None:
        """
        Dispose of the portfolio.

        All stateful fields are reset to their initial value.
        """

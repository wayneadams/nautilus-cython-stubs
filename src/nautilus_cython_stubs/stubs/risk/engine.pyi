# -------------------------------------------------------------------------------------------------
#  Auto-generated stub for nautilus_trader.risk.engine
#  Do not edit manually — regenerate with: python scripts/generate_stubs.py
# -------------------------------------------------------------------------------------------------

from __future__ import annotations

from decimal import Decimal
from nautilus_trader.risk.config import RiskEngineConfig

from nautilus_trader.cache.cache import Cache
from nautilus_trader.common.component import Component
from nautilus_trader.common.component import Throttler
from nautilus_trader.core.message import Command
from nautilus_trader.core.message import Event
from nautilus_trader.model.enums import TradingState
from nautilus_trader.execution.messages import ModifyOrder
from nautilus_trader.execution.messages import SubmitOrder
from nautilus_trader.execution.messages import SubmitOrderList
from nautilus_trader.execution.messages import TradingCommand
from nautilus_trader.model.identifiers import AccountId
from nautilus_trader.model.identifiers import InstrumentId
from nautilus_trader.model.instruments.base import Instrument
from nautilus_trader.model.objects import Price
from nautilus_trader.model.objects import Quantity
from nautilus_trader.model.orders.base import Order
from nautilus_trader.model.orders.list import OrderList
from nautilus_trader.portfolio.base import PortfolioFacade
from nautilus_trader.common.component import Clock
from nautilus_trader.common.component import MessageBus

class RiskEngine(Component):
    """
    Provides a high-performance risk engine.

    The `RiskEngine` is responsible for global strategy and portfolio risk
    within the platform. This includes both pre-trade risk checks and post-trade
    risk monitoring.

    Possible trading states:
    - ``ACTIVE`` (trading is enabled).
    - ``REDUCING`` (only new orders or updates which reduce an open position are allowed).
    - ``HALTED`` (all trading commands except cancels are denied).

    Parameters
    ----------
    portfolio : PortfolioFacade
    The portfolio for the engine.
    msgbus : MessageBus
    The message bus for the engine.
    cache : Cache
    The cache for the engine.
    clock : Clock
    The clock for the engine.
    config : RiskEngineConfig, optional
    The configuration for the instance.

    Raises
    ------
    TypeError
    If `config` is not of type `RiskEngineConfig`.
    """
    def __init__(self, portfolio: PortfolioFacade, msgbus: MessageBus, cache: Cache, clock: Clock, config: RiskEngineConfig | None = None) -> None: ...
    @property
    def trading_state(self) -> TradingState:
        """The current trading state for the engine."""
    @property
    def is_bypassed(self) -> bool:
        """If the risk engine is completely bypassed."""
    @property
    def debug(self) -> bool:
        """If debug mode is active (will provide extra debug logging)."""
    @property
    def command_count(self) -> int:
        """The total count of commands received by the engine."""
    @property
    def event_count(self) -> int:
        """The total count of events received by the engine."""
    def execute(self, command: Command) -> None:
        """
        Execute the given command.

        Parameters
        ----------
        command : Command
        The command to execute.
        """
    def process(self, event: Event) -> None:
        """
        Process the given event.

        Parameters
        ----------
        event : Event
        The event to process.
        """
    def set_trading_state(self, state: TradingState) -> None:
        """
        Set the trading state for the engine.

        Parameters
        ----------
        state : TradingState
        The state to set.
        """
    def set_max_notional_per_order(self, instrument_id: InstrumentId, new_value: Decimal) -> None:
        """
        Set the maximum notional value per order for the given instrument ID.

        Passing a new_value of ``None`` will disable the pre-trade risk max
        notional check.

        Parameters
        ----------
        instrument_id : InstrumentId
        The instrument ID for the max notional.
        new_value : integer, float, string or Decimal
        The max notional value to set.

        Raises
        ------
        decimal.InvalidOperation
        If `new_value` not a valid input for `decimal.Decimal`.
        ValueError
        If `new_value` is not ``None`` and not positive.
        """
    def max_order_submit_rate(self) -> tuple:
        """
        Return the current maximum order submit rate limit setting.

        Returns
        -------
        (int, timedelta)
        The limit per timedelta interval.
        """
    def max_order_modify_rate(self) -> tuple:
        """
        Return the current maximum order modify rate limit setting.

        Returns
        -------
        (int, timedelta)
        The limit per timedelta interval.
        """
    def max_notionals_per_order(self) -> dict:
        """
        Return the current maximum notionals per order settings.

        Returns
        -------
        dict[InstrumentId, Decimal]
        """
    def max_notional_per_order(self, instrument_id: InstrumentId) -> Any:
        """
        Return the current maximum notional per order for the given instrument ID.

        Returns
        -------
        Decimal or ``None``
        """

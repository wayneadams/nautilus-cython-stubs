# -------------------------------------------------------------------------------------------------
#  Auto-generated stub for nautilus_trader.execution.emulator
#  Do not edit manually — regenerate with: python scripts/generate_stubs.py
# -------------------------------------------------------------------------------------------------

from __future__ import annotations

from nautilus_trader.common.config import OrderEmulatorConfig

from nautilus_trader.common.actor import Actor
from nautilus_trader.execution.manager import OrderManager
from nautilus_trader.execution.matching_core import MatchingCore
from nautilus_trader.execution.messages import CancelAllOrders
from nautilus_trader.execution.messages import CancelOrder
from nautilus_trader.execution.messages import ModifyOrder
from nautilus_trader.execution.messages import SubmitOrder
from nautilus_trader.execution.messages import SubmitOrderList
from nautilus_trader.execution.messages import TradingCommand
from nautilus_trader.model.identifiers import InstrumentId
from nautilus_trader.model.identifiers import PositionId
from nautilus_trader.model.identifiers import StrategyId
from nautilus_trader.model.objects import Price
from nautilus_trader.model.objects import Quantity
from nautilus_trader.model.orders.base import Order
from nautilus_trader.cache.cache import Cache
from nautilus_trader.common.component import Clock
from nautilus_trader.common.component import MessageBus
from nautilus_trader.model.identifiers import ClientOrderId
from nautilus_trader.portfolio.base import PortfolioFacade

class OrderEmulator(Actor):
    """
    Provides order emulation for specified trigger types.

    Parameters
    ----------
    portfolio : PortfolioFacade
    The read-only portfolio for the order emulator.
    msgbus : MessageBus
    The message bus for the order emulator.
    cache : Cache
    The cache for the order emulator.
    clock : Clock
    The clock for the order emulator.
    config : OrderEmulatorConfig, optional
    The configuration for the order emulator.
    """
    def __init__(self, portfolio: PortfolioFacade, msgbus: MessageBus, cache: Cache, clock: Clock, config: OrderEmulatorConfig | None = None) -> None: ...
    @property
    def debug(self) -> bool:
        """If debug mode is active (will provide extra debug logging)."""
    @property
    def command_count(self) -> int:
        """The total count of commands received by the emulator."""
    @property
    def event_count(self) -> int:
        """The total count of events received by the emulator."""
    @property
    def subscribed_quotes(self) -> list[InstrumentId]:
        """
        Return the subscribed quote feeds for the emulator.

        Returns
        -------
        list[InstrumentId]
        """
    @property
    def subscribed_trades(self) -> list[InstrumentId]:
        """
        Return the subscribed trade feeds for the emulator.

        Returns
        -------
        list[InstrumentId]
        """
    def execute(self, command: TradingCommand) -> None:
        """
        Execute the given command.

        Parameters
        ----------
        command : TradingCommand
        The command to execute.
        """
    def create_matching_core(self, instrument_id: InstrumentId, price_increment: Price) -> MatchingCore:
        """
        Create an internal matching core for the given `instrument`.

        Parameters
        ----------
        instrument_id : InstrumentId
        The instrument ID for the matching core.
        price_increment : Price
        The minimum price increment (tick size) for the matching core.

        Returns
        -------
        MatchingCore

        Raises
        ------
        KeyError
        If a matching core for the given `instrument_id` already exists.
        """
    def get_submit_order_commands(self) -> dict[ClientOrderId, SubmitOrder]:
        """
        Return the emulators cached submit order commands.

        Returns
        -------
        dict[ClientOrderId, SubmitOrder]
        """
    def get_matching_core(self, instrument_id: InstrumentId) -> MatchingCore | None:
        """
        Return the emulators matching core for the given instrument ID.

        Returns
        -------
        MatchingCore or ``None``
        """

# -------------------------------------------------------------------------------------------------
#  Auto-generated stub for nautilus_trader.execution.engine
#  Do not edit manually — regenerate with: python scripts/generate_stubs.py
# -------------------------------------------------------------------------------------------------

from __future__ import annotations

from nautilus_trader.execution.config import ExecEngineConfig
from nautilus_trader.execution.reports import ExecutionMassStatus
from nautilus_trader.execution.reports import ExecutionReport

from nautilus_trader.cache.cache import Cache
from nautilus_trader.common.component import Component
from nautilus_trader.common.component import TimeEvent
from nautilus_trader.common.generators import PositionIdGenerator
from nautilus_trader.core.message import Command
from nautilus_trader.model.enums import OmsType
from nautilus_trader.model.enums import OrderSide
from nautilus_trader.execution.client import ExecutionClient
from nautilus_trader.execution.messages import BatchCancelOrders
from nautilus_trader.execution.messages import CancelAllOrders
from nautilus_trader.execution.messages import CancelOrder
from nautilus_trader.execution.messages import ModifyOrder
from nautilus_trader.execution.messages import QueryAccount
from nautilus_trader.execution.messages import QueryOrder
from nautilus_trader.execution.messages import SubmitOrder
from nautilus_trader.execution.messages import SubmitOrderList
from nautilus_trader.model.events.order import OrderEvent
from nautilus_trader.model.events.order import OrderFilled
from nautilus_trader.model.events.position import PositionEvent
from nautilus_trader.model.identifiers import ClientId
from nautilus_trader.model.identifiers import InstrumentId
from nautilus_trader.model.identifiers import PositionId
from nautilus_trader.model.identifiers import StrategyId
from nautilus_trader.model.identifiers import Venue
from nautilus_trader.model.instruments.base import Instrument
from nautilus_trader.model.objects import Price
from nautilus_trader.model.objects import Quantity
from nautilus_trader.model.orders.base import Order
from nautilus_trader.model.position import Position
from nautilus_trader.trading.strategy import Strategy
from nautilus_trader.common.component import Clock
from nautilus_trader.common.component import MessageBus

class ExecutionEngine(Component):
    """
    Provides a high-performance execution engine for the management of many
    `ExecutionClient` instances, and the asynchronous ingest and distribution of
    trading commands and events.

    Parameters
    ----------
    msgbus : MessageBus
    The message bus for the engine.
    cache : Cache
    The cache for the engine.
    clock : Clock
    The clock for the engine.
    config : ExecEngineConfig, optional
    The configuration for the instance.

    Raises
    ------
    TypeError
    If `config` is not of type `ExecEngineConfig`.
    """
    def __init__(self, msgbus: MessageBus, cache: Cache, clock: Clock, config: ExecEngineConfig | None = None) -> None: ...
    @property
    def snapshot_positions_timer_name(self) -> str: ...
    @property
    def debug(self) -> bool:
        """If debug mode is active (will provide extra debug logging)."""
    @property
    def allow_overfills(self) -> bool:
        """If order fills exceeding order quantity are allowed (logs warning instead of raising)."""
    @property
    def convert_quote_qty_to_base(self) -> bool:
        """If quote-denominated order quantities should be converted to base units before submission."""
    @property
    def manage_own_order_books(self) -> bool:
        """If the execution engine should maintain own order books based on commands and events."""
    @property
    def snapshot_orders(self) -> bool:
        """If order state snapshots should be persisted."""
    @property
    def snapshot_positions(self) -> bool:
        """If position state snapshots should be persisted."""
    @property
    def snapshot_positions_interval_secs(self) -> float:
        """The interval (seconds) at which additional position state snapshots are persisted."""
    @property
    def command_count(self) -> int:
        """The total count of commands received by the engine."""
    @property
    def event_count(self) -> int:
        """The total count of events received by the engine."""
    @property
    def reconciliation(self) -> bool:
        """
        Return whether the reconciliation process will be run on start.

        Returns
        -------
        bool
        """
    @property
    def registered_clients(self) -> list[ClientId]:
        """
        Return the execution clients registered with the engine.

        Returns
        -------
        list[ClientId]
        """
    @property
    def default_client(self) -> ClientId | None:
        """
        Return the default execution client registered with the engine.

        Returns
        -------
        ClientId or ``None``
        """
    def position_id_count(self, strategy_id: StrategyId) -> int:
        """
        The position ID count for the given strategy ID.

        Parameters
        ----------
        strategy_id : StrategyId
        The strategy ID for the position count.

        Returns
        -------
        int
        """
    def check_integrity(self) -> bool:
        """
        Check integrity of data within the cache and clients.

        Returns
        -------
        bool
        True if checks pass, else False.
        """
    def check_connected(self) -> bool:
        """
        Check all of the engines clients are connected.

        Returns
        -------
        bool
        True if all clients connected, else False.
        """
    def check_disconnected(self) -> bool:
        """
        Check all of the engines clients are disconnected.

        Returns
        -------
        bool
        True if all clients disconnected, else False.
        """
    def check_residuals(self) -> bool:
        """
        Check for any residual open state and log warnings if found.

        'Open state' is considered to be open orders and open positions.

        Returns
        -------
        bool
        True if residuals exist, else False.
        """
    def get_external_client_ids(self) -> set[ClientId]:
        """
        Returns the configured external client order IDs.

        Returns
        -------
        set[ClientId]
        """
    def get_external_order_claim(self, instrument_id: InstrumentId) -> StrategyId:
        """
        Get any external order claim for the given instrument ID.

        Parameters
        ----------
        instrument_id : InstrumentId
        The instrument ID for the claim.

        Returns
        -------
        StrategyId or ``None``
        """
    def get_external_order_claims_instruments(self) -> set[InstrumentId]:
        """
        Get all instrument IDs registered for external order claims.

        Returns
        -------
        set[InstrumentId]
        """
    def get_clients_for_orders(self, orders: list[Order]) -> set[ExecutionClient]:
        """
        Get all execution clients corresponding to the given orders.

        Parameters
        ----------
        orders : list[Order]
        The orders to locate associated execution clients for.

        Returns
        -------
        set[ExecutionClient]
        """
    def set_manage_own_order_books(self, value: bool) -> None:
        """
        Set the `manage_own_order_books` setting with the given `value`.

        Parameters
        ----------
        value : bool
        The value to set.
        """
    def set_convert_quote_qty_to_base(self, value: bool) -> None:
        """
        Set the `convert_quote_qty_to_base` flag with the given `value`.

        Parameters
        ----------
        value : bool
        The value to set.
        """
    def register_client(self, client: ExecutionClient) -> None:
        """
        Register the given execution client with the execution engine.

        If the `client.venue` is ``None`` and a default routing client has not
        been previously registered then will be registered as such.

        Parameters
        ----------
        client : ExecutionClient
        The execution client to register.

        Raises
        ------
        ValueError
        If `client` is already registered with the execution engine.
        """
    def register_default_client(self, client: ExecutionClient) -> None:
        """
        Register the given client as the default routing client (when a specific
        venue routing cannot be found).

        Any existing default routing client will be overwritten.

        Parameters
        ----------
        client : ExecutionClient
        The client to register.
        """
    def register_venue_routing(self, client: ExecutionClient, venue: Venue) -> None:
        """
        Register the given client to route orders to the given venue.

        Any existing client in the routing map for the given venue will be
        overwritten.

        Parameters
        ----------
        venue : Venue
        The venue to route orders to.
        client : ExecutionClient
        The client for the venue routing.
        """
    def register_oms_type(self, strategy: Strategy) -> None:
        """
        Register the given trading strategies OMS (Order Management System) type.

        Parameters
        ----------
        strategy : Strategy
        The strategy for the registration.
        """
    def register_external_order_claims(self, strategy: Strategy) -> None:
        """
        Register the given strategies external order claim instrument IDs (if any)

        Parameters
        ----------
        strategy : Strategy
        The strategy for the registration.

        Raises
        ------
        InvalidConfiguration
        If a strategy is already registered to claim external orders for an instrument ID.
        """
    def deregister_client(self, client: ExecutionClient) -> None:
        """
        Deregister the given execution client from the execution engine.

        Parameters
        ----------
        client : ExecutionClient
        The execution client to deregister.

        Raises
        ------
        ValueError
        If `client` is not registered with the execution engine.
        """
    def stop_clients(self) -> None:
        """Stop the registered clients."""
    def load_cache(self) -> None:
        """Load the cache up from the execution database."""
    def execute(self, command: Command) -> None:
        """
        Execute the given command.

        Parameters
        ----------
        command : Command
        The command to execute.
        """
    def process(self, event: OrderEvent) -> None:
        """
        Process the given order event.

        Parameters
        ----------
        event : OrderEvent
        The order event to process.
        """
    def flush_db(self) -> None:
        """
        Flush the execution database which permanently removes all persisted data.

        Warnings
        --------
        Permanent data loss.
        """
    def connect(self) -> None:
        """Connect the engine by calling connect on all registered clients."""
    def disconnect(self) -> None:
        """Disconnect the engine by calling disconnect on all registered clients."""
    def reconcile_execution_report(self, report: ExecutionReport) -> bool:
        """
        Check the given execution report.

        Parameters
        ----------
        report : ExecutionReport
        The execution report to check.

        Returns
        -------
        bool
        True if reconciliation successful, else False.
        """
    def reconcile_execution_mass_status(self, report: ExecutionMassStatus) -> None:
        """
        Reconcile the given execution mass status report.

        Parameters
        ----------
        report : ExecutionMassStatus
        The execution mass status report to reconcile.
        """

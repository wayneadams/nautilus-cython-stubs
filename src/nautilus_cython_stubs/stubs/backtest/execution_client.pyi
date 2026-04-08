# -------------------------------------------------------------------------------------------------
#  Auto-generated stub for nautilus_trader.backtest.execution_client
#  Do not edit manually — regenerate with: python scripts/generate_stubs.py
# -------------------------------------------------------------------------------------------------

from __future__ import annotations


from nautilus_trader.backtest.engine import SimulatedExchange
from nautilus_trader.execution.client import ExecutionClient
from nautilus_trader.cache.cache import Cache
from nautilus_trader.common.component import MessageBus
from nautilus_trader.common.component import TestClock

class BacktestExecClient(ExecutionClient):
    """
    Provides an execution client for the `BacktestEngine`.

    Parameters
    ----------
    exchange : SimulatedExchange
    The simulated exchange for the backtest.
    msgbus : MessageBus
    The message bus for the client.
    cache : Cache
    The cache for the client.
    clock : TestClock
    The clock for the client.
    routing : bool
    If multi-venue routing is enabled for the client.
    frozen_account : bool
    If the backtest run account is frozen.
    allow_cash_borrowing : bool
    If cash accounts should allow borrowing (negative balances).
    """
    def __init__(self, exchange: SimulatedExchange, msgbus: MessageBus, cache: Cache, clock: TestClock, routing: bool = False, frozen_account: bool = False, allow_cash_borrowing: bool = False) -> None: ...

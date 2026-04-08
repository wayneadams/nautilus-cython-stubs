# -------------------------------------------------------------------------------------------------
#  Auto-generated stub for nautilus_trader.backtest.data_client
#  Do not edit manually — regenerate with: python scripts/generate_stubs.py
# -------------------------------------------------------------------------------------------------

from __future__ import annotations

from nautilus_trader.common.config import NautilusConfig

from nautilus_trader.data.client import DataClient
from nautilus_trader.data.client import MarketDataClient
from nautilus_trader.model.identifiers import InstrumentId
from nautilus_trader.model.instruments.base import Instrument
from nautilus_trader.cache.cache import Cache
from nautilus_trader.common.component import Clock
from nautilus_trader.common.component import MessageBus
from nautilus_trader.model.identifiers import ClientId

class BacktestDataClient(DataClient):
    """
    Provides an implementation of `DataClient` for backtesting.

    Parameters
    ----------
    client_id : ClientId
    The data client ID.
    msgbus : MessageBus
    The message bus for the client.
    cache : Cache
    The cache for the client.
    clock : Clock
    The clock for the client.
    config : NautilusConfig, optional
    The configuration for the instance.
    """
    def __init__(self, client_id: ClientId, msgbus: MessageBus, cache: Cache, clock: Clock, config: NautilusConfig | None = None) -> None: ...

class BacktestMarketDataClient(MarketDataClient):
    """
    Provides an implementation of `MarketDataClient` for backtesting.

    Parameters
    ----------
    client_id : ClientId
    The data client ID.
    msgbus : MessageBus
    The message bus for the client.
    cache : Cache
    The cache for the client.
    clock : Clock
    The clock for the client.
    """
    def __init__(self, client_id: ClientId, msgbus: MessageBus, cache: Cache, clock: Clock) -> None: ...

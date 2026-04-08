# -------------------------------------------------------------------------------------------------
#  Auto-generated stub for nautilus_trader.backtest.modules
#  Do not edit manually — regenerate with: python scripts/generate_stubs.py
# -------------------------------------------------------------------------------------------------

from __future__ import annotations

from nautilus_trader.backtest.config import FXRolloverInterestConfig
from nautilus_trader.backtest.config import SimulationModuleConfig
from typing import Any
from datetime import datetime

from nautilus_trader.accounting.calculators import RolloverInterestCalculator
from nautilus_trader.backtest.engine import SimulatedExchange
from nautilus_trader.common.actor import Actor
from nautilus_trader.common.component import Logger
from nautilus_trader.core.data import Data

class SimulationModule(Actor):
    """
    The base class for all simulation modules.

    Warnings
    --------
    This class should not be used directly, but through a concrete subclass.
    """
    def __init__(self, config: SimulationModuleConfig) -> None: ...
    def __repr__(self) -> str: ...
    @property
    def exchange(self) -> SimulatedExchange: ...
    def register_venue(self, exchange: SimulatedExchange) -> None:
        """
        Register the given simulated exchange with the module.

        Parameters
        ----------
        exchange : SimulatedExchange
        The exchange to register.
        """
    def pre_process(self, data: Data) -> None:
        """Abstract method `pre_process` (implement in subclass)."""
    def process(self, ts_now: int) -> None:
        """Abstract method (implement in subclass)."""
    def log_diagnostics(self, logger: Logger) -> None:
        """Abstract method (implement in subclass)."""
    def reset(self) -> None:
        """Abstract method (implement in subclass)."""

class FXRolloverInterestModule(SimulationModule):
    """
    Provides an FX rollover interest simulation module.

    Parameters
    ----------
    config  : FXRolloverInterestConfig
    """
    def __init__(self, config: FXRolloverInterestConfig) -> None: ...

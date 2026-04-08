# -------------------------------------------------------------------------------------------------
#  Auto-generated stub for nautilus_trader.accounting.accounts.margin
#  Do not edit manually — regenerate with: python scripts/generate_stubs.py
# -------------------------------------------------------------------------------------------------

from __future__ import annotations

from decimal import Decimal

from nautilus_trader.accounting.accounts.base import Account
from nautilus_trader.accounting.margin_models import MarginModel
from nautilus_trader.model.enums import PositionSide
from nautilus_trader.model.identifiers import InstrumentId
from nautilus_trader.model.instruments.base import Instrument
from nautilus_trader.model.objects import MarginBalance
from nautilus_trader.model.objects import Money
from nautilus_trader.model.objects import Price
from nautilus_trader.model.objects import Quantity
from nautilus_trader.model.events.account import AccountState

class MarginAccount(Account):
    """
    Provides a margin account.

    Parameters
    ----------
    event : AccountState
    The initial account state event.
    calculate_account_state : bool, optional
    If the account state should be calculated from order fills.

    Raises
    ------
    ValueError
    If `event.account_type` is not equal to ``MARGIN``.
    """
    def __init__(self, event: AccountState, calculate_account_state: bool = False) -> None: ...
    @staticmethod
    def to_dict(obj: MarginAccount): ...
    @staticmethod
    def from_dict(values: dict): ...
    def margins(self) -> dict:
        """
        Return the initial (order) margins for the account.

        Returns
        -------
        dict[InstrumentId, Money]
        """
    def margins_init(self) -> dict:
        """
        Return the initial (order) margins for the account.

        Returns
        -------
        dict[InstrumentId, Money]
        """
    def margins_maint(self) -> dict:
        """
        Return the maintenance (position) margins for the account.

        Returns
        -------
        dict[InstrumentId, Money]
        """
    def leverages(self) -> dict:
        """
        Return the account leverages.

        Returns
        -------
        dict[InstrumentId, Decimal]
        """
    def leverage(self, instrument_id: InstrumentId) -> Any:
        """
        Return the leverage for the given instrument (if found).

        Parameters
        ----------
        instrument_id : InstrumentId
        The instrument ID for the leverage.

        Returns
        -------
        Decimal or ``None``
        """
    def margin_init(self, instrument_id: InstrumentId) -> Money:
        """
        Return the current initial (order) margin.

        Parameters
        ----------
        instrument_id : InstrumentId
        The instrument ID for the query.

        Returns
        -------
        Money or ``None``

        Warnings
        --------
        Returns ``None`` if there is no applicable information for the query,
        rather than `Money` of zero amount.
        """
    def margin_maint(self, instrument_id: InstrumentId) -> Money:
        """
        Return the current maintenance (position) margin.

        Parameters
        ----------
        instrument_id : InstrumentId
        The instrument ID for the query.

        Returns
        -------
        Money or ``None``

        Warnings
        --------
        Returns ``None`` if there is no applicable information for the query,
        rather than `Money` of zero amount.
        """
    def margin(self, instrument_id: InstrumentId) -> MarginBalance:
        """
        Return the current margin balance.

        Parameters
        ----------
        instrument_id : InstrumentId
        The instrument ID for the query.

        Returns
        -------
        MarginBalance or ``None``

        Warnings
        --------
        Returns ``None`` if there is no applicable information for the query,
        rather than `MarginBalance` with zero amounts.
        """
    def set_default_leverage(self, leverage: Decimal) -> None:
        """
        Set the default leverage for the account (if not specified by instrument).

        Parameters
        ----------
        leverage : Decimal
        The default leverage value

        Returns
        -------
        TypeError
        If leverage is not of type `Decimal`.
        ValueError
        If leverage is not >= 1.
        """
    def set_leverage(self, instrument_id: InstrumentId, leverage: Decimal) -> None:
        """
        Set the leverage for the given instrument.

        Parameters
        ----------
        instrument_id : InstrumentId
        The instrument for the leverage.
        leverage : Decimal
        The leverage value

        Returns
        -------
        TypeError
        If leverage is not of type `Decimal`.
        ValueError
        If leverage is not >= 1.
        """
    def set_margin_model(self, margin_model: MarginModel) -> None:
        """
        Set the margin calculation model for the account.

        Parameters
        ----------
        margin_model : MarginModel
        The margin model to use for calculations.
        """
    def update_margin_init(self, instrument_id: InstrumentId, margin_init: Money) -> None:
        """
        Update the initial (order) margin.

        Parameters
        ----------
        instrument_id : InstrumentId
        The instrument ID for the update.
        margin_init : Money
        The current initial (order) margin for the instrument.

        Raises
        ------
        ValueError
        If `margin_init` is negative (< 0).

        Warnings
        --------
        System method (not intended to be called by user code).
        """
    def update_margin_maint(self, instrument_id: InstrumentId, margin_maint: Money) -> None:
        """
        Update the maintenance (position) margin.

        Parameters
        ----------
        instrument_id : InstrumentId
        The instrument ID for the update.
        margin_maint : Money
        The current maintenance (position) margin for the instrument.

        Raises
        ------
        ValueError
        If `margin_maint` is negative (< 0).

        Warnings
        --------
        System method (not intended to be called by user code).
        """
    def update_margin(self, margin: MarginBalance) -> None:
        """
        Update the margin balance.

        Parameters
        ----------
        margin : MarginBalance

        Warnings
        --------
        System method (not intended to be called by user code).
        """
    def clear_margin_init(self, instrument_id: InstrumentId) -> None:
        """
        Clear the initial (order) margins for the given instrument ID.

        Parameters
        ----------
        instrument_id : InstrumentId
        The instrument for the initial margin to clear.

        Warnings
        --------
        System method (not intended to be called by user code).
        """
    def clear_margin_maint(self, instrument_id: InstrumentId) -> None:
        """
        Clear the maintenance (position) margins for the given instrument ID.

        Parameters
        ----------
        instrument_id : InstrumentId
        The instrument for the maintenance margin to clear.

        Warnings
        --------
        System method (not intended to be called by user code).
        """
    def clear_margin(self, instrument_id: InstrumentId) -> None:
        """
        Clear the maintenance (position) margins for the given instrument ID.

        Parameters
        ----------
        instrument_id : InstrumentId
        The instrument for the maintenance margin to clear.

        Warnings
        --------
        System method (not intended to be called by user code).
        """
    def calculate_margin_init(self, instrument: Instrument, quantity: Quantity, price: Price, use_quote_for_inverse: bool = ...) -> Money:
        """
        Calculate the initial (order) margin.

        Result will be in quote currency for standard instruments, or base
        currency for inverse instruments.

        Parameters
        ----------
        instrument : Instrument
        The instrument for the calculation.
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
    def calculate_margin_maint(self, instrument: Instrument, side: PositionSide, quantity: Quantity, price: Price, use_quote_for_inverse: bool = ...) -> Money:
        """
        Calculate the maintenance (position) margin.

        Result will be in quote currency for standard instruments, or base
        currency for inverse instruments.

        Parameters
        ----------
        instrument : Instrument
        The instrument for the calculation.
        side : PositionSide {``LONG``, ``SHORT``}
        The currency position side.
        quantity : Quantity
        The currency position quantity.
        price : Price
        The positions current price.
        use_quote_for_inverse : bool
        If inverse instrument calculations use quote currency (instead of base).

        Returns
        -------
        Money
        """

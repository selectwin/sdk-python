from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_company_fees_response_200_withdrawal_window import (
        GetCompanyFeesResponse200WithdrawalWindow,
    )


T = TypeVar("T", bound="GetCompanyFeesResponse200Withdrawal")


@_attrs_define
class GetCompanyFeesResponse200Withdrawal:
    """
    Attributes:
        enabled (bool):
        min_amount (int):
        fee (int):
        window (GetCompanyFeesResponse200WithdrawalWindow | Unset): The TED banking window for this account’s payout
            path. A payout over TED only runs on banking days, until the daily cutoff; one requested outside the window is
            accepted and scheduled for when it opens (`scheduledFor` on the withdrawal). A payout path without TED (a Pix
            leg, or sandbox) reads `open: true` with no cutoff.
    """

    enabled: bool
    min_amount: int
    fee: int
    window: GetCompanyFeesResponse200WithdrawalWindow | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        min_amount = self.min_amount

        fee = self.fee

        window: dict[str, Any] | Unset = UNSET
        if not isinstance(self.window, Unset):
            window = self.window.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "enabled": enabled,
                "minAmount": min_amount,
                "fee": fee,
            }
        )
        if window is not UNSET:
            field_dict["window"] = window

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_company_fees_response_200_withdrawal_window import (
            GetCompanyFeesResponse200WithdrawalWindow,
        )

        d = dict(src_dict)
        enabled = d.pop("enabled")

        min_amount = d.pop("minAmount")

        fee = d.pop("fee")

        _window = d.pop("window", UNSET)
        window: GetCompanyFeesResponse200WithdrawalWindow | Unset
        if isinstance(_window, Unset):
            window = UNSET
        else:
            window = GetCompanyFeesResponse200WithdrawalWindow.from_dict(_window)

        get_company_fees_response_200_withdrawal = cls(
            enabled=enabled,
            min_amount=min_amount,
            fee=fee,
            window=window,
        )

        return get_company_fees_response_200_withdrawal

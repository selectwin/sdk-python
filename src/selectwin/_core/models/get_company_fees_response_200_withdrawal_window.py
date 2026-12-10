from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.get_company_fees_response_200_withdrawal_window_closed_because_type_0 import (
    GetCompanyFeesResponse200WithdrawalWindowClosedBecauseType0,
)

T = TypeVar("T", bound="GetCompanyFeesResponse200WithdrawalWindow")


@_attrs_define
class GetCompanyFeesResponse200WithdrawalWindow:
    """The TED banking window for this account’s payout path. A payout over TED only runs on banking days, until the daily
    cutoff; one requested outside the window is accepted and scheduled for when it opens (`scheduledFor` on the
    withdrawal). A payout path without TED (a Pix leg, or sandbox) reads `open: true` with no cutoff.

        Attributes:
            open_ (bool): A withdrawal requested now goes out today.
            next_open_at (None | str): When the window is closed, when it opens again (00:00 in São Paulo on the next
                banking day). `null` while it is open.
            cutoff (None | str): The daily cutoff, `HH:MM` on São Paulo time. `null` when no TED is on this account’s payout
                path.
            closed_because (GetCompanyFeesResponse200WithdrawalWindowClosedBecauseType0 | None): Why the window is closed;
                `null` while it is open.
    """

    open_: bool
    next_open_at: None | str
    cutoff: None | str
    closed_because: GetCompanyFeesResponse200WithdrawalWindowClosedBecauseType0 | None

    def to_dict(self) -> dict[str, Any]:
        open_ = self.open_

        next_open_at: None | str
        next_open_at = self.next_open_at

        cutoff: None | str
        cutoff = self.cutoff

        closed_because: None | str
        if isinstance(
            self.closed_because,
            GetCompanyFeesResponse200WithdrawalWindowClosedBecauseType0,
        ):
            closed_because = self.closed_because.value
        else:
            closed_because = self.closed_because

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "open": open_,
                "nextOpenAt": next_open_at,
                "cutoff": cutoff,
                "closedBecause": closed_because,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        open_ = d.pop("open")

        def _parse_next_open_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        next_open_at = _parse_next_open_at(d.pop("nextOpenAt"))

        def _parse_cutoff(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        cutoff = _parse_cutoff(d.pop("cutoff"))

        def _parse_closed_because(
            data: object,
        ) -> GetCompanyFeesResponse200WithdrawalWindowClosedBecauseType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                closed_because_type_0 = (
                    GetCompanyFeesResponse200WithdrawalWindowClosedBecauseType0(data)
                )

                return closed_because_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetCompanyFeesResponse200WithdrawalWindowClosedBecauseType0 | None, data
            )

        closed_because = _parse_closed_because(d.pop("closedBecause"))

        get_company_fees_response_200_withdrawal_window = cls(
            open_=open_,
            next_open_at=next_open_at,
            cutoff=cutoff,
            closed_because=closed_because,
        )

        return get_company_fees_response_200_withdrawal_window

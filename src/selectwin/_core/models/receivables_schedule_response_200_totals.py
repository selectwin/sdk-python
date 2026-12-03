from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="ReceivablesScheduleResponse200Totals")


@_attrs_define
class ReceivablesScheduleResponse200Totals:
    """The sums over the window.

    Attributes:
        pending_cents (int): Total pending in the window, in cents.
        count (int): Total receivables in the window.
        warranty_cents (int): Total warranty due to return in the window, in cents.
    """

    pending_cents: int
    count: int
    warranty_cents: int

    def to_dict(self) -> dict[str, Any]:
        pending_cents = self.pending_cents

        count = self.count

        warranty_cents = self.warranty_cents

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "pendingCents": pending_cents,
                "count": count,
                "warrantyCents": warranty_cents,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        pending_cents = d.pop("pendingCents")

        count = d.pop("count")

        warranty_cents = d.pop("warrantyCents")

        receivables_schedule_response_200_totals = cls(
            pending_cents=pending_cents,
            count=count,
            warranty_cents=warranty_cents,
        )

        return receivables_schedule_response_200_totals

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="ReceivablesScheduleResponse200Overdue")


@_attrs_define
class ReceivablesScheduleResponse200Overdue:
    """Receivables whose release date is already past and are still pending.

    Attributes:
        pending_cents (int): Overdue amount, in cents.
        count (int): How many overdue receivables.
    """

    pending_cents: int
    count: int

    def to_dict(self) -> dict[str, Any]:
        pending_cents = self.pending_cents

        count = self.count

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "pendingCents": pending_cents,
                "count": count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        pending_cents = d.pop("pendingCents")

        count = d.pop("count")

        receivables_schedule_response_200_overdue = cls(
            pending_cents=pending_cents,
            count=count,
        )

        return receivables_schedule_response_200_overdue

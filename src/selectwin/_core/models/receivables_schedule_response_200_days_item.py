from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="ReceivablesScheduleResponse200DaysItem")


@_attrs_define
class ReceivablesScheduleResponse200DaysItem:
    """
    Attributes:
        date (str): The day (`YYYY-MM-DD`).
        pending_cents (int): Pending receivables expected to be released that day, in cents.
        count (int): How many receivables.
        warranty_cents (int): Warranty holds due to return that day, in cents.
    """

    date: str
    pending_cents: int
    count: int
    warranty_cents: int

    def to_dict(self) -> dict[str, Any]:
        date = self.date

        pending_cents = self.pending_cents

        count = self.count

        warranty_cents = self.warranty_cents

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "date": date,
                "pendingCents": pending_cents,
                "count": count,
                "warrantyCents": warranty_cents,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        date = d.pop("date")

        pending_cents = d.pop("pendingCents")

        count = d.pop("count")

        warranty_cents = d.pop("warrantyCents")

        receivables_schedule_response_200_days_item = cls(
            date=date,
            pending_cents=pending_cents,
            count=count,
            warranty_cents=warranty_cents,
        )

        return receivables_schedule_response_200_days_item

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="ListDisputesResponse200DataItemDeadline")


@_attrs_define
class ListDisputesResponse200DataItemDeadline:
    """The store's window to send documents.

    Attributes:
        deadline_at (None | str): When the store's window to send documents closes; `null` once the dispute is decided.
        hours_remaining (float | None): Whole hours left in that window (negative once it closed).
        expired (bool): The store's window to send documents closed.
        urgent (bool): The window is about to close: send the documents now.
    """

    deadline_at: None | str
    hours_remaining: float | None
    expired: bool
    urgent: bool

    def to_dict(self) -> dict[str, Any]:
        deadline_at: None | str
        deadline_at = self.deadline_at

        hours_remaining: float | None
        hours_remaining = self.hours_remaining

        expired = self.expired

        urgent = self.urgent

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "deadlineAt": deadline_at,
                "hoursRemaining": hours_remaining,
                "expired": expired,
                "urgent": urgent,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_deadline_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        deadline_at = _parse_deadline_at(d.pop("deadlineAt"))

        def _parse_hours_remaining(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        hours_remaining = _parse_hours_remaining(d.pop("hoursRemaining"))

        expired = d.pop("expired")

        urgent = d.pop("urgent")

        list_disputes_response_200_data_item_deadline = cls(
            deadline_at=deadline_at,
            hours_remaining=hours_remaining,
            expired=expired,
            urgent=urgent,
        )

        return list_disputes_response_200_data_item_deadline

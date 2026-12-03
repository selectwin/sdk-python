from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar(
    "T", bound="SubmitTransactionDisputeResponse200DisputesType0ItemDeadlineType0"
)


@_attrs_define
class SubmitTransactionDisputeResponse200DisputesType0ItemDeadlineType0:
    """
    Attributes:
        deadline_at (None | str): Until when evidence is accepted.
        hours_remaining (float | None): Hours left to submit evidence.
        expired (bool): The window is closed: evidence sent now is no longer accepted.
        urgent (bool): Still defensible, but close to the deadline.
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

        submit_transaction_dispute_response_200_disputes_type_0_item_deadline_type_0 = (
            cls(
                deadline_at=deadline_at,
                hours_remaining=hours_remaining,
                expired=expired,
                urgent=urgent,
            )
        )

        return (
            submit_transaction_dispute_response_200_disputes_type_0_item_deadline_type_0
        )

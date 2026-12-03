from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.submit_transaction_dispute_response_200_delivery_state import (
    SubmitTransactionDisputeResponse200DeliveryState,
)

T = TypeVar("T", bound="SubmitTransactionDisputeResponse200Delivery")


@_attrs_define
class SubmitTransactionDisputeResponse200Delivery:
    """The delivery of the sale, derived from `shippable` and the tracking recorded in `shipping`. An approved sale of a
    physical item without tracking turns `late` after 5 days.

        Attributes:
            required (bool): Whether the sale has physical items to deliver (`shippable`).
            shipped_at (None | str): When the shipment was recorded (`shipping.shippedAt`); `null` when not informed.
            tracking_code (None | str): The tracking code recorded in `shipping.trackingCode`; `null` when none.
            tracking_url (None | str): The carrier tracking page recorded in `shipping.trackingSiteUrl`; `null` when none.
            days_since_approval (int | None): Whole days since the charge was approved; `null` when it was never approved.
            state (SubmitTransactionDisputeResponse200DeliveryState): `not_required` (no physical item), `shipped` (tracking
                recorded), `pending` (approved less than 5 days ago, no tracking) or `late` (approved 5 days ago or more, no
                tracking).
    """

    required: bool
    shipped_at: None | str
    tracking_code: None | str
    tracking_url: None | str
    days_since_approval: int | None
    state: SubmitTransactionDisputeResponse200DeliveryState

    def to_dict(self) -> dict[str, Any]:
        required = self.required

        shipped_at: None | str
        shipped_at = self.shipped_at

        tracking_code: None | str
        tracking_code = self.tracking_code

        tracking_url: None | str
        tracking_url = self.tracking_url

        days_since_approval: int | None
        days_since_approval = self.days_since_approval

        state = self.state.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "required": required,
                "shippedAt": shipped_at,
                "trackingCode": tracking_code,
                "trackingUrl": tracking_url,
                "daysSinceApproval": days_since_approval,
                "state": state,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        required = d.pop("required")

        def _parse_shipped_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        shipped_at = _parse_shipped_at(d.pop("shippedAt"))

        def _parse_tracking_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        tracking_code = _parse_tracking_code(d.pop("trackingCode"))

        def _parse_tracking_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        tracking_url = _parse_tracking_url(d.pop("trackingUrl"))

        def _parse_days_since_approval(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        days_since_approval = _parse_days_since_approval(d.pop("daysSinceApproval"))

        state = SubmitTransactionDisputeResponse200DeliveryState(d.pop("state"))

        submit_transaction_dispute_response_200_delivery = cls(
            required=required,
            shipped_at=shipped_at,
            tracking_code=tracking_code,
            tracking_url=tracking_url,
            days_since_approval=days_since_approval,
            state=state,
        )

        return submit_transaction_dispute_response_200_delivery

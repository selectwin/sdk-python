from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.list_checkout_session_events_response_200_data_item_payload_type_0 import (
        ListCheckoutSessionEventsResponse200DataItemPayloadType0,
    )


T = TypeVar("T", bound="ListCheckoutSessionEventsResponse200DataItem")


@_attrs_define
class ListCheckoutSessionEventsResponse200DataItem:
    """
    Attributes:
        seq (int): Sequence number of the event in the session (the paging cursor).
        type_ (str): Event type (e.g. `step.enter`, `field.error`, `payment.submit`).
        step (int | None): Funnel step the event happened in; `null` when not tied to a step.
        payload (ListCheckoutSessionEventsResponse200DataItemPayloadType0 | None): Event details — shape and timing
            only, never what the buyer typed.
        occurred_at (str): When it happened (buyer clock).
        received_at (str): When it was received (server clock).
    """

    seq: int
    type_: str
    step: int | None
    payload: ListCheckoutSessionEventsResponse200DataItemPayloadType0 | None
    occurred_at: str
    received_at: str

    def to_dict(self) -> dict[str, Any]:
        from ..models.list_checkout_session_events_response_200_data_item_payload_type_0 import (
            ListCheckoutSessionEventsResponse200DataItemPayloadType0,
        )

        seq = self.seq

        type_ = self.type_

        step: int | None
        step = self.step

        payload: dict[str, Any] | None
        if isinstance(
            self.payload, ListCheckoutSessionEventsResponse200DataItemPayloadType0
        ):
            payload = self.payload.to_dict()
        else:
            payload = self.payload

        occurred_at = self.occurred_at

        received_at = self.received_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "seq": seq,
                "type": type_,
                "step": step,
                "payload": payload,
                "occurredAt": occurred_at,
                "receivedAt": received_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_checkout_session_events_response_200_data_item_payload_type_0 import (
            ListCheckoutSessionEventsResponse200DataItemPayloadType0,
        )

        d = dict(src_dict)
        seq = d.pop("seq")

        type_ = d.pop("type")

        def _parse_step(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        step = _parse_step(d.pop("step"))

        def _parse_payload(
            data: object,
        ) -> ListCheckoutSessionEventsResponse200DataItemPayloadType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                payload_type_0 = (
                    ListCheckoutSessionEventsResponse200DataItemPayloadType0.from_dict(
                        data
                    )
                )

                return payload_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                ListCheckoutSessionEventsResponse200DataItemPayloadType0 | None, data
            )

        payload = _parse_payload(d.pop("payload"))

        occurred_at = d.pop("occurredAt")

        received_at = d.pop("receivedAt")

        list_checkout_session_events_response_200_data_item = cls(
            seq=seq,
            type_=type_,
            step=step,
            payload=payload,
            occurred_at=occurred_at,
            received_at=received_at,
        )

        return list_checkout_session_events_response_200_data_item

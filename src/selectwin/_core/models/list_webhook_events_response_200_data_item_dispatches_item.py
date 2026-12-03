from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.list_webhook_events_response_200_data_item_dispatches_item_status import (
    ListWebhookEventsResponse200DataItemDispatchesItemStatus,
)

T = TypeVar("T", bound="ListWebhookEventsResponse200DataItemDispatchesItem")


@_attrs_define
class ListWebhookEventsResponse200DataItemDispatchesItem:
    """
    Attributes:
        id (str): Public identifier (wdi_…)
        event_id (None | str): The event delivered; `null` on a synthetic delivery (test ping).
        event_type (None | str): Type of the event delivered (e.g. `transaction.approved`); `null` on a synthetic
            delivery.
        endpoint_id (None | str): The endpoint it was delivered to.
        endpoint (str): The URL it was delivered to.
        status (ListWebhookEventsResponse200DataItemDispatchesItemStatus): `pending`, `success`, `failed`, `retrying` or
            `canceled`.
        attempts (int): Attempts made so far.
        response_status_code (int | None): HTTP status your endpoint answered; `null` when it did not answer.
        response_body (None | str): Body your endpoint answered (first 8 KB); `null` when none.
        response_time (int | None): How long your endpoint took to answer, in milliseconds.
        next_attempt_at (None | str): When the next attempt is scheduled; `null` when none.
        last_attempt_at (None | str): When the last attempt was made.
        success_at (None | str): When the delivery succeeded; `null` until then.
        created_at (str): When the resource was created (ISO 8601, UTC).
    """

    id: str
    event_id: None | str
    event_type: None | str
    endpoint_id: None | str
    endpoint: str
    status: ListWebhookEventsResponse200DataItemDispatchesItemStatus
    attempts: int
    response_status_code: int | None
    response_body: None | str
    response_time: int | None
    next_attempt_at: None | str
    last_attempt_at: None | str
    success_at: None | str
    created_at: str

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        event_id: None | str
        event_id = self.event_id

        event_type: None | str
        event_type = self.event_type

        endpoint_id: None | str
        endpoint_id = self.endpoint_id

        endpoint = self.endpoint

        status = self.status.value

        attempts = self.attempts

        response_status_code: int | None
        response_status_code = self.response_status_code

        response_body: None | str
        response_body = self.response_body

        response_time: int | None
        response_time = self.response_time

        next_attempt_at: None | str
        next_attempt_at = self.next_attempt_at

        last_attempt_at: None | str
        last_attempt_at = self.last_attempt_at

        success_at: None | str
        success_at = self.success_at

        created_at = self.created_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "eventId": event_id,
                "eventType": event_type,
                "endpointId": endpoint_id,
                "endpoint": endpoint,
                "status": status,
                "attempts": attempts,
                "responseStatusCode": response_status_code,
                "responseBody": response_body,
                "responseTime": response_time,
                "nextAttemptAt": next_attempt_at,
                "lastAttemptAt": last_attempt_at,
                "successAt": success_at,
                "createdAt": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        def _parse_event_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        event_id = _parse_event_id(d.pop("eventId"))

        def _parse_event_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        event_type = _parse_event_type(d.pop("eventType"))

        def _parse_endpoint_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        endpoint_id = _parse_endpoint_id(d.pop("endpointId"))

        endpoint = d.pop("endpoint")

        status = ListWebhookEventsResponse200DataItemDispatchesItemStatus(
            d.pop("status")
        )

        attempts = d.pop("attempts")

        def _parse_response_status_code(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        response_status_code = _parse_response_status_code(d.pop("responseStatusCode"))

        def _parse_response_body(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        response_body = _parse_response_body(d.pop("responseBody"))

        def _parse_response_time(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        response_time = _parse_response_time(d.pop("responseTime"))

        def _parse_next_attempt_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        next_attempt_at = _parse_next_attempt_at(d.pop("nextAttemptAt"))

        def _parse_last_attempt_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        last_attempt_at = _parse_last_attempt_at(d.pop("lastAttemptAt"))

        def _parse_success_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        success_at = _parse_success_at(d.pop("successAt"))

        created_at = d.pop("createdAt")

        list_webhook_events_response_200_data_item_dispatches_item = cls(
            id=id,
            event_id=event_id,
            event_type=event_type,
            endpoint_id=endpoint_id,
            endpoint=endpoint,
            status=status,
            attempts=attempts,
            response_status_code=response_status_code,
            response_body=response_body,
            response_time=response_time,
            next_attempt_at=next_attempt_at,
            last_attempt_at=last_attempt_at,
            success_at=success_at,
            created_at=created_at,
        )

        return list_webhook_events_response_200_data_item_dispatches_item

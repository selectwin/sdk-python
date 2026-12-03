from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.webhook_event_payload_payload import WebhookEventPayloadPayload


T = TypeVar("T", bound="WebhookEventPayload")


@_attrs_define
class WebhookEventPayload:
    """Envelope of the event delivered to your URL. The shape of `payload.object` depends on `type` (e.g.
    `transaction.approved`).

        Example:
            {'id': 'wbh_758c47e09f43c6d99cfe', 'type': 'transaction.approved', 'source': 'webhook', 'payload': {'object':
                {'id': 'tra_0a1b2c3d4e5f60718293', 'status': 'approved'}}, 'createdAt': '2026-01-15T12:00:00.000Z', 'updatedAt':
                '2026-01-15T12:00:00.000Z', 'correlationId': 'cor_1776016593'}

        Attributes:
            id (str): Public identifier of the event. Example: wbh_758c47e09f43c6d99cfe.
            type_ (str): Type in the `resource.action` format. Example: transaction.approved.
            source (str): Origin of the event on the platform. Example: webhook.
            payload (WebhookEventPayloadPayload): Event content; `object` is the related resource (fields vary by `type`).
            created_at (datetime.datetime): Event creation (UTC, ISO 8601). Example: 2026-01-15T12:00:00.000Z.
            updated_at (datetime.datetime): Last update (UTC, ISO 8601). Example: 2026-01-15T12:00:00.000Z.
            correlation_id (str): Identifier to correlate logs/support. Example: cor_1776016593.
            account (str | Unset): Only on the events a marketplace platform receives from one of its SUB-ACCOUNTS: the `id`
                (`bus_…`) of the sub-account the event belongs to. Absent on the account's own events. Example: bus_01hqzvsub1.
    """

    id: str
    type_: str
    source: str
    payload: WebhookEventPayloadPayload
    created_at: datetime.datetime
    updated_at: datetime.datetime
    correlation_id: str
    account: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        type_ = self.type_

        source = self.source

        payload = self.payload.to_dict()

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        correlation_id = self.correlation_id

        account = self.account

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "type": type_,
                "source": source,
                "payload": payload,
                "createdAt": created_at,
                "updatedAt": updated_at,
                "correlationId": correlation_id,
            }
        )
        if account is not UNSET:
            field_dict["account"] = account

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.webhook_event_payload_payload import WebhookEventPayloadPayload

        d = dict(src_dict)
        id = d.pop("id")

        type_ = d.pop("type")

        source = d.pop("source")

        payload = WebhookEventPayloadPayload.from_dict(d.pop("payload"))

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))

        correlation_id = d.pop("correlationId")

        account = d.pop("account", UNSET)

        webhook_event_payload = cls(
            id=id,
            type_=type_,
            source=source,
            payload=payload,
            created_at=created_at,
            updated_at=updated_at,
            correlation_id=correlation_id,
            account=account,
        )

        return webhook_event_payload

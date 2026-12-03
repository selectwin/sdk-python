from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.update_webhook_endpoint_body_events_item import (
    UpdateWebhookEndpointBodyEventsItem,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_webhook_endpoint_body_metadata import (
        UpdateWebhookEndpointBodyMetadata,
    )


T = TypeVar("T", bound="UpdateWebhookEndpointBody")


@_attrs_define
class UpdateWebhookEndpointBody:
    """
    Attributes:
        name (str | Unset): Endpoint name, for your reference.
        endpoint (str | Unset): The `https://` URL that receives the events.
        events (list[UpdateWebhookEndpointBodyEventsItem] | Unset): The event types to deliver (see `GET
            /v1/utils/types-of-webhooks`). Required unless `forceActive`.
        force_active (bool | Unset): Deliver EVERY event type, now and in the future, instead of the `events` list.
        enabled (bool | Unset): Whether the endpoint receives deliveries.
        header_authorization (str | Unset): Value sent in the `Authorization` header of every delivery.
        header_authorization_type (str | Unset): Scheme of the `Authorization` header (e.g. `Bearer`).
        metadata (UpdateWebhookEndpointBodyMetadata | Unset): Free JSON object — at most 50 keys, keys up to 40
            characters, each value up to 500 characters (its JSON, when not a string), the whole object up to 8192 bytes as
            JSON.
    """

    name: str | Unset = UNSET
    endpoint: str | Unset = UNSET
    events: list[UpdateWebhookEndpointBodyEventsItem] | Unset = UNSET
    force_active: bool | Unset = UNSET
    enabled: bool | Unset = UNSET
    header_authorization: str | Unset = UNSET
    header_authorization_type: str | Unset = UNSET
    metadata: UpdateWebhookEndpointBodyMetadata | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        endpoint = self.endpoint

        events: list[str] | Unset = UNSET
        if not isinstance(self.events, Unset):
            events = []
            for events_item_data in self.events:
                events_item = events_item_data.value
                events.append(events_item)

        force_active = self.force_active

        enabled = self.enabled

        header_authorization = self.header_authorization

        header_authorization_type = self.header_authorization_type

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if endpoint is not UNSET:
            field_dict["endpoint"] = endpoint
        if events is not UNSET:
            field_dict["events"] = events
        if force_active is not UNSET:
            field_dict["forceActive"] = force_active
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if header_authorization is not UNSET:
            field_dict["headerAuthorization"] = header_authorization
        if header_authorization_type is not UNSET:
            field_dict["headerAuthorizationType"] = header_authorization_type
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_webhook_endpoint_body_metadata import (
            UpdateWebhookEndpointBodyMetadata,
        )

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        endpoint = d.pop("endpoint", UNSET)

        _events = d.pop("events", UNSET)
        events: list[UpdateWebhookEndpointBodyEventsItem] | Unset = UNSET
        if _events is not UNSET:
            events = []
            for events_item_data in _events:
                events_item = UpdateWebhookEndpointBodyEventsItem(events_item_data)

                events.append(events_item)

        force_active = d.pop("forceActive", UNSET)

        enabled = d.pop("enabled", UNSET)

        header_authorization = d.pop("headerAuthorization", UNSET)

        header_authorization_type = d.pop("headerAuthorizationType", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: UpdateWebhookEndpointBodyMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = UpdateWebhookEndpointBodyMetadata.from_dict(_metadata)

        update_webhook_endpoint_body = cls(
            name=name,
            endpoint=endpoint,
            events=events,
            force_active=force_active,
            enabled=enabled,
            header_authorization=header_authorization,
            header_authorization_type=header_authorization_type,
            metadata=metadata,
        )

        update_webhook_endpoint_body.additional_properties = d
        return update_webhook_endpoint_body

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.list_webhook_endpoints_response_200_data_item_disabled_reason_type_0 import (
    ListWebhookEndpointsResponse200DataItemDisabledReasonType0,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.list_webhook_endpoints_response_200_data_item_created_by_app_type_0 import (
        ListWebhookEndpointsResponse200DataItemCreatedByAppType0,
    )
    from ..models.list_webhook_endpoints_response_200_data_item_links import (
        ListWebhookEndpointsResponse200DataItemLinks,
    )
    from ..models.list_webhook_endpoints_response_200_data_item_merchant import (
        ListWebhookEndpointsResponse200DataItemMerchant,
    )
    from ..models.list_webhook_endpoints_response_200_data_item_metadata_type_0 import (
        ListWebhookEndpointsResponse200DataItemMetadataType0,
    )


T = TypeVar("T", bound="ListWebhookEndpointsResponse200DataItem")


@_attrs_define
class ListWebhookEndpointsResponse200DataItem:
    """
    Attributes:
        id (str): Public identifier (wbe_/wbh_…)
        name (str): Endpoint name.
        endpoint (str): The URL that receives the events.
        enabled (bool): Whether the endpoint receives deliveries.
        created_by_app (ListWebhookEndpointsResponse200DataItemCreatedByAppType0 | None): The connected app that created
            this endpoint with its access; `null` when you created it.
        disabled_reason (ListWebhookEndpointsResponse200DataItemDisabledReasonType0 | None): Who disabled it: `seller`
            (you), `app` (the app that created it, through its own token), `circuitBreaker` (the automatic protection, after
            repeated failures), `staff`, or `appRevoked` (you revoked the access of the app that created it); `null` while
            enabled.
        disabled_at (None | str): When it was disabled; `null` while enabled.
        disabled_canceled_dispatches (int | None): How many pending deliveries the disabling canceled; `null` when you
            disabled it yourself.
        events (list[str] | None): The event types delivered; `null` with `forceActive`.
        force_active (bool): Whether every event type is delivered.
        shots_qty (int): Total deliveries attempted.
        failed_shots_qty (int): Deliveries that failed.
        last_delivery_at (None | str): When the last delivery was made; `null` when none.
        metadata (ListWebhookEndpointsResponse200DataItemMetadataType0 | None): Your key-value metadata; `null` when
            none.
        created_at (str): When the resource was created (ISO 8601, UTC).
        updated_at (str): When the resource was last updated (ISO 8601, UTC).
        merchant (ListWebhookEndpointsResponse200DataItemMerchant | Unset): The account that owns the resource (the
            merchant of record).
        field_links (ListWebhookEndpointsResponse200DataItemLinks | Unset): Links to related operations, keyed by action
            (`self`, `create`, `update`, `delete`, `list`…).
    """

    id: str
    name: str
    endpoint: str
    enabled: bool
    created_by_app: ListWebhookEndpointsResponse200DataItemCreatedByAppType0 | None
    disabled_reason: ListWebhookEndpointsResponse200DataItemDisabledReasonType0 | None
    disabled_at: None | str
    disabled_canceled_dispatches: int | None
    events: list[str] | None
    force_active: bool
    shots_qty: int
    failed_shots_qty: int
    last_delivery_at: None | str
    metadata: ListWebhookEndpointsResponse200DataItemMetadataType0 | None
    created_at: str
    updated_at: str
    merchant: ListWebhookEndpointsResponse200DataItemMerchant | Unset = UNSET
    field_links: ListWebhookEndpointsResponse200DataItemLinks | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.list_webhook_endpoints_response_200_data_item_created_by_app_type_0 import (
            ListWebhookEndpointsResponse200DataItemCreatedByAppType0,
        )
        from ..models.list_webhook_endpoints_response_200_data_item_metadata_type_0 import (
            ListWebhookEndpointsResponse200DataItemMetadataType0,
        )

        id = self.id

        name = self.name

        endpoint = self.endpoint

        enabled = self.enabled

        created_by_app: dict[str, Any] | None
        if isinstance(
            self.created_by_app,
            ListWebhookEndpointsResponse200DataItemCreatedByAppType0,
        ):
            created_by_app = self.created_by_app.to_dict()
        else:
            created_by_app = self.created_by_app

        disabled_reason: None | str
        if isinstance(
            self.disabled_reason,
            ListWebhookEndpointsResponse200DataItemDisabledReasonType0,
        ):
            disabled_reason = self.disabled_reason.value
        else:
            disabled_reason = self.disabled_reason

        disabled_at: None | str
        disabled_at = self.disabled_at

        disabled_canceled_dispatches: int | None
        disabled_canceled_dispatches = self.disabled_canceled_dispatches

        events: list[str] | None
        if isinstance(self.events, list):
            events = self.events

        else:
            events = self.events

        force_active = self.force_active

        shots_qty = self.shots_qty

        failed_shots_qty = self.failed_shots_qty

        last_delivery_at: None | str
        last_delivery_at = self.last_delivery_at

        metadata: dict[str, Any] | None
        if isinstance(
            self.metadata, ListWebhookEndpointsResponse200DataItemMetadataType0
        ):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        created_at = self.created_at

        updated_at = self.updated_at

        merchant: dict[str, Any] | Unset = UNSET
        if not isinstance(self.merchant, Unset):
            merchant = self.merchant.to_dict()

        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "endpoint": endpoint,
                "enabled": enabled,
                "createdByApp": created_by_app,
                "disabledReason": disabled_reason,
                "disabledAt": disabled_at,
                "disabledCanceledDispatches": disabled_canceled_dispatches,
                "events": events,
                "forceActive": force_active,
                "shotsQty": shots_qty,
                "failedShotsQty": failed_shots_qty,
                "lastDeliveryAt": last_delivery_at,
                "metadata": metadata,
                "createdAt": created_at,
                "updatedAt": updated_at,
            }
        )
        if merchant is not UNSET:
            field_dict["merchant"] = merchant
        if field_links is not UNSET:
            field_dict["_links"] = field_links

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_webhook_endpoints_response_200_data_item_created_by_app_type_0 import (
            ListWebhookEndpointsResponse200DataItemCreatedByAppType0,
        )
        from ..models.list_webhook_endpoints_response_200_data_item_links import (
            ListWebhookEndpointsResponse200DataItemLinks,
        )
        from ..models.list_webhook_endpoints_response_200_data_item_merchant import (
            ListWebhookEndpointsResponse200DataItemMerchant,
        )
        from ..models.list_webhook_endpoints_response_200_data_item_metadata_type_0 import (
            ListWebhookEndpointsResponse200DataItemMetadataType0,
        )

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        endpoint = d.pop("endpoint")

        enabled = d.pop("enabled")

        def _parse_created_by_app(
            data: object,
        ) -> ListWebhookEndpointsResponse200DataItemCreatedByAppType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                created_by_app_type_0 = (
                    ListWebhookEndpointsResponse200DataItemCreatedByAppType0.from_dict(
                        data
                    )
                )

                return created_by_app_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                ListWebhookEndpointsResponse200DataItemCreatedByAppType0 | None, data
            )

        created_by_app = _parse_created_by_app(d.pop("createdByApp"))

        def _parse_disabled_reason(
            data: object,
        ) -> ListWebhookEndpointsResponse200DataItemDisabledReasonType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                disabled_reason_type_0 = (
                    ListWebhookEndpointsResponse200DataItemDisabledReasonType0(data)
                )

                return disabled_reason_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                ListWebhookEndpointsResponse200DataItemDisabledReasonType0 | None, data
            )

        disabled_reason = _parse_disabled_reason(d.pop("disabledReason"))

        def _parse_disabled_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        disabled_at = _parse_disabled_at(d.pop("disabledAt"))

        def _parse_disabled_canceled_dispatches(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        disabled_canceled_dispatches = _parse_disabled_canceled_dispatches(
            d.pop("disabledCanceledDispatches")
        )

        def _parse_events(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                events_type_0 = cast(list[str], data)

                return events_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        events = _parse_events(d.pop("events"))

        force_active = d.pop("forceActive")

        shots_qty = d.pop("shotsQty")

        failed_shots_qty = d.pop("failedShotsQty")

        def _parse_last_delivery_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        last_delivery_at = _parse_last_delivery_at(d.pop("lastDeliveryAt"))

        def _parse_metadata(
            data: object,
        ) -> ListWebhookEndpointsResponse200DataItemMetadataType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_type_0 = (
                    ListWebhookEndpointsResponse200DataItemMetadataType0.from_dict(data)
                )

                return metadata_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                ListWebhookEndpointsResponse200DataItemMetadataType0 | None, data
            )

        metadata = _parse_metadata(d.pop("metadata"))

        created_at = d.pop("createdAt")

        updated_at = d.pop("updatedAt")

        _merchant = d.pop("merchant", UNSET)
        merchant: ListWebhookEndpointsResponse200DataItemMerchant | Unset
        if isinstance(_merchant, Unset):
            merchant = UNSET
        else:
            merchant = ListWebhookEndpointsResponse200DataItemMerchant.from_dict(
                _merchant
            )

        _field_links = d.pop("_links", UNSET)
        field_links: ListWebhookEndpointsResponse200DataItemLinks | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = ListWebhookEndpointsResponse200DataItemLinks.from_dict(
                _field_links
            )

        list_webhook_endpoints_response_200_data_item = cls(
            id=id,
            name=name,
            endpoint=endpoint,
            enabled=enabled,
            created_by_app=created_by_app,
            disabled_reason=disabled_reason,
            disabled_at=disabled_at,
            disabled_canceled_dispatches=disabled_canceled_dispatches,
            events=events,
            force_active=force_active,
            shots_qty=shots_qty,
            failed_shots_qty=failed_shots_qty,
            last_delivery_at=last_delivery_at,
            metadata=metadata,
            created_at=created_at,
            updated_at=updated_at,
            merchant=merchant,
            field_links=field_links,
        )

        return list_webhook_endpoints_response_200_data_item

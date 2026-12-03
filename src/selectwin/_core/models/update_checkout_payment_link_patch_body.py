from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_checkout_payment_link_patch_body_custom_inputs_item import (
        UpdateCheckoutPaymentLinkPatchBodyCustomInputsItem,
    )
    from ..models.update_checkout_payment_link_patch_body_items_item import (
        UpdateCheckoutPaymentLinkPatchBodyItemsItem,
    )
    from ..models.update_checkout_payment_link_patch_body_metadata import (
        UpdateCheckoutPaymentLinkPatchBodyMetadata,
    )


T = TypeVar("T", bound="UpdateCheckoutPaymentLinkPatchBody")


@_attrs_define
class UpdateCheckoutPaymentLinkPatchBody:
    """
    Attributes:
        name (str | Unset): Link name, for your reference.
        items (list[UpdateCheckoutPaymentLinkPatchBodyItemsItem] | Unset): The fixed cart of the link (1–100 lines).
        discounts (list[str] | Unset): Coupon codes applied when the link opens (validated at charge time).
        custom_inputs (list[UpdateCheckoutPaymentLinkPatchBodyCustomInputsItem] | Unset): Extra fields the checkout asks
            the buyer (free JSON, up to 50).
        expires_at (datetime.datetime | None | Unset): When the link stops opening; `null` clears it.
        available_at (datetime.datetime | None | Unset): When the link starts opening; `null` clears it.
        editable (bool | Unset): Whether the buyer can change the quantities.
        template_id (None | str | Unset): A checkout template of yours; `null` = back to the default checkout.
        enabled (bool | Unset): Turn the link on or off without changing its URL.
        domain_id (None | str | Unset): Move the link to another host (rewrites `accessFullUrl`, not `accessId`); `null`
            = back to the automatic choice.
        integration_id (str | Unset): The integration a sale through this link belongs to (`app_…`): the checkout
            session is stamped with it.
        metadata (UpdateCheckoutPaymentLinkPatchBodyMetadata | Unset): Free JSON object — at most 50 keys, keys up to 40
            characters, each value up to 500 characters (its JSON, when not a string), the whole object up to 8192 bytes as
            JSON.
    """

    name: str | Unset = UNSET
    items: list[UpdateCheckoutPaymentLinkPatchBodyItemsItem] | Unset = UNSET
    discounts: list[str] | Unset = UNSET
    custom_inputs: list[UpdateCheckoutPaymentLinkPatchBodyCustomInputsItem] | Unset = (
        UNSET
    )
    expires_at: datetime.datetime | None | Unset = UNSET
    available_at: datetime.datetime | None | Unset = UNSET
    editable: bool | Unset = UNSET
    template_id: None | str | Unset = UNSET
    enabled: bool | Unset = UNSET
    domain_id: None | str | Unset = UNSET
    integration_id: str | Unset = UNSET
    metadata: UpdateCheckoutPaymentLinkPatchBodyMetadata | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        items: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.items, Unset):
            items = []
            for items_item_data in self.items:
                items_item = items_item_data.to_dict()
                items.append(items_item)

        discounts: list[str] | Unset = UNSET
        if not isinstance(self.discounts, Unset):
            discounts = self.discounts

        custom_inputs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.custom_inputs, Unset):
            custom_inputs = []
            for custom_inputs_item_data in self.custom_inputs:
                custom_inputs_item = custom_inputs_item_data.to_dict()
                custom_inputs.append(custom_inputs_item)

        expires_at: None | str | Unset
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        elif isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        available_at: None | str | Unset
        if isinstance(self.available_at, Unset):
            available_at = UNSET
        elif isinstance(self.available_at, datetime.datetime):
            available_at = self.available_at.isoformat()
        else:
            available_at = self.available_at

        editable = self.editable

        template_id: None | str | Unset
        if isinstance(self.template_id, Unset):
            template_id = UNSET
        else:
            template_id = self.template_id

        enabled = self.enabled

        domain_id: None | str | Unset
        if isinstance(self.domain_id, Unset):
            domain_id = UNSET
        else:
            domain_id = self.domain_id

        integration_id = self.integration_id

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if items is not UNSET:
            field_dict["items"] = items
        if discounts is not UNSET:
            field_dict["discounts"] = discounts
        if custom_inputs is not UNSET:
            field_dict["customInputs"] = custom_inputs
        if expires_at is not UNSET:
            field_dict["expiresAt"] = expires_at
        if available_at is not UNSET:
            field_dict["availableAt"] = available_at
        if editable is not UNSET:
            field_dict["editable"] = editable
        if template_id is not UNSET:
            field_dict["templateId"] = template_id
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if domain_id is not UNSET:
            field_dict["domainId"] = domain_id
        if integration_id is not UNSET:
            field_dict["integrationId"] = integration_id
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_checkout_payment_link_patch_body_custom_inputs_item import (
            UpdateCheckoutPaymentLinkPatchBodyCustomInputsItem,
        )
        from ..models.update_checkout_payment_link_patch_body_items_item import (
            UpdateCheckoutPaymentLinkPatchBodyItemsItem,
        )
        from ..models.update_checkout_payment_link_patch_body_metadata import (
            UpdateCheckoutPaymentLinkPatchBodyMetadata,
        )

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        _items = d.pop("items", UNSET)
        items: list[UpdateCheckoutPaymentLinkPatchBodyItemsItem] | Unset = UNSET
        if _items is not UNSET:
            items = []
            for items_item_data in _items:
                items_item = UpdateCheckoutPaymentLinkPatchBodyItemsItem.from_dict(
                    items_item_data
                )

                items.append(items_item)

        discounts = cast(list[str], d.pop("discounts", UNSET))

        _custom_inputs = d.pop("customInputs", UNSET)
        custom_inputs: (
            list[UpdateCheckoutPaymentLinkPatchBodyCustomInputsItem] | Unset
        ) = UNSET
        if _custom_inputs is not UNSET:
            custom_inputs = []
            for custom_inputs_item_data in _custom_inputs:
                custom_inputs_item = (
                    UpdateCheckoutPaymentLinkPatchBodyCustomInputsItem.from_dict(
                        custom_inputs_item_data
                    )
                )

                custom_inputs.append(custom_inputs_item)

        def _parse_expires_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.datetime.fromisoformat(data)

                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expires_at = _parse_expires_at(d.pop("expiresAt", UNSET))

        def _parse_available_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                available_at_type_0 = datetime.datetime.fromisoformat(data)

                return available_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        available_at = _parse_available_at(d.pop("availableAt", UNSET))

        editable = d.pop("editable", UNSET)

        def _parse_template_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        template_id = _parse_template_id(d.pop("templateId", UNSET))

        enabled = d.pop("enabled", UNSET)

        def _parse_domain_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        domain_id = _parse_domain_id(d.pop("domainId", UNSET))

        integration_id = d.pop("integrationId", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: UpdateCheckoutPaymentLinkPatchBodyMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = UpdateCheckoutPaymentLinkPatchBodyMetadata.from_dict(_metadata)

        update_checkout_payment_link_patch_body = cls(
            name=name,
            items=items,
            discounts=discounts,
            custom_inputs=custom_inputs,
            expires_at=expires_at,
            available_at=available_at,
            editable=editable,
            template_id=template_id,
            enabled=enabled,
            domain_id=domain_id,
            integration_id=integration_id,
            metadata=metadata,
        )

        return update_checkout_payment_link_patch_body

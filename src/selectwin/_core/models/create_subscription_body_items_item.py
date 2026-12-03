from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_subscription_body_items_item_metadata import (
        CreateSubscriptionBodyItemsItemMetadata,
    )


T = TypeVar("T", bound="CreateSubscriptionBodyItemsItem")


@_attrs_define
class CreateSubscriptionBodyItemsItem:
    """A line item, from a recurring variant of your catalog.

    Attributes:
        variant_id (str): A recurring variant of your catalog — the price and the schedule come from it.
        quantity (int | Unset): Quantity. Default: 1.
        description (str | Unset): Your note on the item (does not change the price).
        external_reference (str | Unset): Your own identifier for the item.
        metadata (CreateSubscriptionBodyItemsItemMetadata | Unset): Free JSON object — at most 50 keys, keys up to 40
            characters, each value up to 500 characters (its JSON, when not a string), the whole object up to 8192 bytes as
            JSON.
    """

    variant_id: str
    quantity: int | Unset = 1
    description: str | Unset = UNSET
    external_reference: str | Unset = UNSET
    metadata: CreateSubscriptionBodyItemsItemMetadata | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        variant_id = self.variant_id

        quantity = self.quantity

        description = self.description

        external_reference = self.external_reference

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "variantId": variant_id,
            }
        )
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if description is not UNSET:
            field_dict["description"] = description
        if external_reference is not UNSET:
            field_dict["externalReference"] = external_reference
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_subscription_body_items_item_metadata import (
            CreateSubscriptionBodyItemsItemMetadata,
        )

        d = dict(src_dict)
        variant_id = d.pop("variantId")

        quantity = d.pop("quantity", UNSET)

        description = d.pop("description", UNSET)

        external_reference = d.pop("externalReference", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: CreateSubscriptionBodyItemsItemMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = CreateSubscriptionBodyItemsItemMetadata.from_dict(_metadata)

        create_subscription_body_items_item = cls(
            variant_id=variant_id,
            quantity=quantity,
            description=description,
            external_reference=external_reference,
            metadata=metadata,
        )

        create_subscription_body_items_item.additional_properties = d
        return create_subscription_body_items_item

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

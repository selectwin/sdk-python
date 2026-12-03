from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_transaction_body_items_item_metadata import (
        CreateTransactionBodyItemsItemMetadata,
    )
    from ..models.create_transaction_body_items_item_pricing import (
        CreateTransactionBodyItemsItemPricing,
    )


T = TypeVar("T", bound="CreateTransactionBodyItemsItem")


@_attrs_define
class CreateTransactionBodyItemsItem:
    """A cart item. The sum of `unitPrice × quantity` over the items must equal `amount`.

    Attributes:
        name (str): Item name.
        unit_price (int): Unit price, in cents.
        quantity (int): Quantity.
        description (str | Unset): Item description.
        currency (str | Unset): ISO 4217 currency code
        pricing (CreateTransactionBodyItemsItemPricing | Unset): Alias of the flat item fields (`unitPrice`, `quantity`,
            `currency`), nested.
        variant_id (str | Unset): The catalog variant this item refers to, when it comes from your catalog.
        images (list[str] | Unset): Image URLs of the item (up to 10).
        external_reference (str | Unset): Your own identifier for the item.
        metadata (CreateTransactionBodyItemsItemMetadata | Unset): Free JSON object — at most 50 keys, keys up to 40
            characters, each value up to 500 characters (its JSON, when not a string), the whole object up to 8192 bytes as
            JSON.
    """

    name: str
    unit_price: int
    quantity: int
    description: str | Unset = UNSET
    currency: str | Unset = UNSET
    pricing: CreateTransactionBodyItemsItemPricing | Unset = UNSET
    variant_id: str | Unset = UNSET
    images: list[str] | Unset = UNSET
    external_reference: str | Unset = UNSET
    metadata: CreateTransactionBodyItemsItemMetadata | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        unit_price = self.unit_price

        quantity = self.quantity

        description = self.description

        currency = self.currency

        pricing: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pricing, Unset):
            pricing = self.pricing.to_dict()

        variant_id = self.variant_id

        images: list[str] | Unset = UNSET
        if not isinstance(self.images, Unset):
            images = self.images

        external_reference = self.external_reference

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "unitPrice": unit_price,
                "quantity": quantity,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if currency is not UNSET:
            field_dict["currency"] = currency
        if pricing is not UNSET:
            field_dict["pricing"] = pricing
        if variant_id is not UNSET:
            field_dict["variantId"] = variant_id
        if images is not UNSET:
            field_dict["images"] = images
        if external_reference is not UNSET:
            field_dict["externalReference"] = external_reference
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_transaction_body_items_item_metadata import (
            CreateTransactionBodyItemsItemMetadata,
        )
        from ..models.create_transaction_body_items_item_pricing import (
            CreateTransactionBodyItemsItemPricing,
        )

        d = dict(src_dict)
        name = d.pop("name")

        unit_price = d.pop("unitPrice")

        quantity = d.pop("quantity")

        description = d.pop("description", UNSET)

        currency = d.pop("currency", UNSET)

        _pricing = d.pop("pricing", UNSET)
        pricing: CreateTransactionBodyItemsItemPricing | Unset
        if isinstance(_pricing, Unset):
            pricing = UNSET
        else:
            pricing = CreateTransactionBodyItemsItemPricing.from_dict(_pricing)

        variant_id = d.pop("variantId", UNSET)

        images = cast(list[str], d.pop("images", UNSET))

        external_reference = d.pop("externalReference", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: CreateTransactionBodyItemsItemMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = CreateTransactionBodyItemsItemMetadata.from_dict(_metadata)

        create_transaction_body_items_item = cls(
            name=name,
            unit_price=unit_price,
            quantity=quantity,
            description=description,
            currency=currency,
            pricing=pricing,
            variant_id=variant_id,
            images=images,
            external_reference=external_reference,
            metadata=metadata,
        )

        create_transaction_body_items_item.additional_properties = d
        return create_transaction_body_items_item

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

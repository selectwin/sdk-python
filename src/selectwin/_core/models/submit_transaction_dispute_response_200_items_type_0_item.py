from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="SubmitTransactionDisputeResponse200ItemsType0Item")


@_attrs_define
class SubmitTransactionDisputeResponse200ItemsType0Item:
    """
    Attributes:
        id (str): Public identifier (item_/tri_…)
        name (str): Item name.
        unit_price (int): Unit price, in cents.
        quantity (int): Quantity.
        currency (None | str): Currency (ISO 4217).
        description (None | str): Item description.
        images (list[str] | None): Image URLs of the item; `null` when none.
        is_upsell (bool | None): Whether the item was added by an upsell offer.
        is_orderbump (bool | None): Whether the item was added by an order bump.
        variant_id (None | str): The catalog variant; `null` for an ad hoc item.
        product_id (None | str): The catalog product of the variant; `null` for an ad hoc item.
        external_reference (None | str): Your own identifier for the item; `null` when none.
        updated_at (None | str):
        created_at (None | str):
        metadata (Any | None | Unset): Your key-value metadata of the item; `null` when none.
    """

    id: str
    name: str
    unit_price: int
    quantity: int
    currency: None | str
    description: None | str
    images: list[str] | None
    is_upsell: bool | None
    is_orderbump: bool | None
    variant_id: None | str
    product_id: None | str
    external_reference: None | str
    updated_at: None | str
    created_at: None | str
    metadata: Any | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        unit_price = self.unit_price

        quantity = self.quantity

        currency: None | str
        currency = self.currency

        description: None | str
        description = self.description

        images: list[str] | None
        if isinstance(self.images, list):
            images = self.images

        else:
            images = self.images

        is_upsell: bool | None
        is_upsell = self.is_upsell

        is_orderbump: bool | None
        is_orderbump = self.is_orderbump

        variant_id: None | str
        variant_id = self.variant_id

        product_id: None | str
        product_id = self.product_id

        external_reference: None | str
        external_reference = self.external_reference

        updated_at: None | str
        updated_at = self.updated_at

        created_at: None | str
        created_at = self.created_at

        metadata: Any | None | Unset
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        else:
            metadata = self.metadata

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "unitPrice": unit_price,
                "quantity": quantity,
                "currency": currency,
                "description": description,
                "images": images,
                "isUpsell": is_upsell,
                "isOrderbump": is_orderbump,
                "variantId": variant_id,
                "productId": product_id,
                "externalReference": external_reference,
                "updatedAt": updated_at,
                "createdAt": created_at,
            }
        )
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        unit_price = d.pop("unitPrice")

        quantity = d.pop("quantity")

        def _parse_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        currency = _parse_currency(d.pop("currency"))

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        def _parse_images(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                images_type_0 = cast(list[str], data)

                return images_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        images = _parse_images(d.pop("images"))

        def _parse_is_upsell(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        is_upsell = _parse_is_upsell(d.pop("isUpsell"))

        def _parse_is_orderbump(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        is_orderbump = _parse_is_orderbump(d.pop("isOrderbump"))

        def _parse_variant_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        variant_id = _parse_variant_id(d.pop("variantId"))

        def _parse_product_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        product_id = _parse_product_id(d.pop("productId"))

        def _parse_external_reference(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_reference = _parse_external_reference(d.pop("externalReference"))

        def _parse_updated_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        updated_at = _parse_updated_at(d.pop("updatedAt"))

        def _parse_created_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        created_at = _parse_created_at(d.pop("createdAt"))

        def _parse_metadata(data: object) -> Any | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Any | None | Unset, data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))

        submit_transaction_dispute_response_200_items_type_0_item = cls(
            id=id,
            name=name,
            unit_price=unit_price,
            quantity=quantity,
            currency=currency,
            description=description,
            images=images,
            is_upsell=is_upsell,
            is_orderbump=is_orderbump,
            variant_id=variant_id,
            product_id=product_id,
            external_reference=external_reference,
            updated_at=updated_at,
            created_at=created_at,
            metadata=metadata,
        )

        return submit_transaction_dispute_response_200_items_type_0_item

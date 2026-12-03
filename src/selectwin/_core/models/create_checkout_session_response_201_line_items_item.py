from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.create_checkout_session_response_201_line_items_item_metadata_type_0 import (
        CreateCheckoutSessionResponse201LineItemsItemMetadataType0,
    )


T = TypeVar("T", bound="CreateCheckoutSessionResponse201LineItemsItem")


@_attrs_define
class CreateCheckoutSessionResponse201LineItemsItem:
    """A cart line.

    Attributes:
        id (None | str): The catalog variant; `null` for an ad hoc item.
        name (None | str): Item name.
        quantity (int): Quantity.
        unit_price (float | None): Unit price, in cents; `null` when not priced yet.
        currency (str): Currency (ISO 4217).
        is_orderbump (bool): Whether the item was added by an order bump.
        is_upsell (bool): Whether the item was added by an upsell offer.
        metadata (CreateCheckoutSessionResponse201LineItemsItemMetadataType0 | None): Your key-value metadata of the
            item; `null` when none.
        external_reference (None | str): Your own identifier for the item; `null` when none.
    """

    id: None | str
    name: None | str
    quantity: int
    unit_price: float | None
    currency: str
    is_orderbump: bool
    is_upsell: bool
    metadata: CreateCheckoutSessionResponse201LineItemsItemMetadataType0 | None
    external_reference: None | str

    def to_dict(self) -> dict[str, Any]:
        from ..models.create_checkout_session_response_201_line_items_item_metadata_type_0 import (
            CreateCheckoutSessionResponse201LineItemsItemMetadataType0,
        )

        id: None | str
        id = self.id

        name: None | str
        name = self.name

        quantity = self.quantity

        unit_price: float | None
        unit_price = self.unit_price

        currency = self.currency

        is_orderbump = self.is_orderbump

        is_upsell = self.is_upsell

        metadata: dict[str, Any] | None
        if isinstance(
            self.metadata, CreateCheckoutSessionResponse201LineItemsItemMetadataType0
        ):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        external_reference: None | str
        external_reference = self.external_reference

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "quantity": quantity,
                "unitPrice": unit_price,
                "currency": currency,
                "isOrderbump": is_orderbump,
                "isUpsell": is_upsell,
                "metadata": metadata,
                "externalReference": external_reference,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_checkout_session_response_201_line_items_item_metadata_type_0 import (
            CreateCheckoutSessionResponse201LineItemsItemMetadataType0,
        )

        d = dict(src_dict)

        def _parse_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        id = _parse_id(d.pop("id"))

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        quantity = d.pop("quantity")

        def _parse_unit_price(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        unit_price = _parse_unit_price(d.pop("unitPrice"))

        currency = d.pop("currency")

        is_orderbump = d.pop("isOrderbump")

        is_upsell = d.pop("isUpsell")

        def _parse_metadata(
            data: object,
        ) -> CreateCheckoutSessionResponse201LineItemsItemMetadataType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_type_0 = CreateCheckoutSessionResponse201LineItemsItemMetadataType0.from_dict(
                    data
                )

                return metadata_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                CreateCheckoutSessionResponse201LineItemsItemMetadataType0 | None, data
            )

        metadata = _parse_metadata(d.pop("metadata"))

        def _parse_external_reference(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_reference = _parse_external_reference(d.pop("externalReference"))

        create_checkout_session_response_201_line_items_item = cls(
            id=id,
            name=name,
            quantity=quantity,
            unit_price=unit_price,
            currency=currency,
            is_orderbump=is_orderbump,
            is_upsell=is_upsell,
            metadata=metadata,
            external_reference=external_reference,
        )

        return create_checkout_session_response_201_line_items_item

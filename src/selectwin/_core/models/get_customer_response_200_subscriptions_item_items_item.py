from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.get_customer_response_200_subscriptions_item_items_item_images_type_0_item_type_1 import (
        GetCustomerResponse200SubscriptionsItemItemsItemImagesType0ItemType1,
    )
    from ..models.get_customer_response_200_subscriptions_item_items_item_metadata_type_0 import (
        GetCustomerResponse200SubscriptionsItemItemsItemMetadataType0,
    )


T = TypeVar("T", bound="GetCustomerResponse200SubscriptionsItemItemsItem")


@_attrs_define
class GetCustomerResponse200SubscriptionsItemItemsItem:
    """
    Attributes:
        id (str): Public identifier (sit_/item_…)
        name (str): Item name, from the variant.
        description (None | str): Your note on the item.
        enabled (bool): Whether the item is charged on the next cycles.
        pricing_schema (str): Pricing schema of the variant: `unit`, `tiered` or `package`.
        unit_price (int): Unit price snapshotted from the variant, in cents.
        quantity (int): Quantity.
        currency (str): Currency (ISO 4217).
        images (list[GetCustomerResponse200SubscriptionsItemItemsItemImagesType0ItemType1 | str] | None): Images of the
            variant; `null` when none.
        metadata (GetCustomerResponse200SubscriptionsItemItemsItemMetadataType0 | None): Your key-value metadata of the
            item; `null` when none.
        external_reference (None | str): Your own identifier for the item; `null` when none.
        updated_at (str): When the resource was last updated (ISO 8601, UTC).
        created_at (str): When the resource was created (ISO 8601, UTC).
    """

    id: str
    name: str
    description: None | str
    enabled: bool
    pricing_schema: str
    unit_price: int
    quantity: int
    currency: str
    images: (
        list[GetCustomerResponse200SubscriptionsItemItemsItemImagesType0ItemType1 | str]
        | None
    )
    metadata: GetCustomerResponse200SubscriptionsItemItemsItemMetadataType0 | None
    external_reference: None | str
    updated_at: str
    created_at: str

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_customer_response_200_subscriptions_item_items_item_images_type_0_item_type_1 import (
            GetCustomerResponse200SubscriptionsItemItemsItemImagesType0ItemType1,
        )
        from ..models.get_customer_response_200_subscriptions_item_items_item_metadata_type_0 import (
            GetCustomerResponse200SubscriptionsItemItemsItemMetadataType0,
        )

        id = self.id

        name = self.name

        description: None | str
        description = self.description

        enabled = self.enabled

        pricing_schema = self.pricing_schema

        unit_price = self.unit_price

        quantity = self.quantity

        currency = self.currency

        images: list[dict[str, Any] | str] | None
        if isinstance(self.images, list):
            images = []
            for images_type_0_item_data in self.images:
                images_type_0_item: dict[str, Any] | str
                if isinstance(
                    images_type_0_item_data,
                    GetCustomerResponse200SubscriptionsItemItemsItemImagesType0ItemType1,
                ):
                    images_type_0_item = images_type_0_item_data.to_dict()
                else:
                    images_type_0_item = images_type_0_item_data
                images.append(images_type_0_item)

        else:
            images = self.images

        metadata: dict[str, Any] | None
        if isinstance(
            self.metadata, GetCustomerResponse200SubscriptionsItemItemsItemMetadataType0
        ):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        external_reference: None | str
        external_reference = self.external_reference

        updated_at = self.updated_at

        created_at = self.created_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "description": description,
                "enabled": enabled,
                "pricingSchema": pricing_schema,
                "unitPrice": unit_price,
                "quantity": quantity,
                "currency": currency,
                "images": images,
                "metadata": metadata,
                "externalReference": external_reference,
                "updatedAt": updated_at,
                "createdAt": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_customer_response_200_subscriptions_item_items_item_images_type_0_item_type_1 import (
            GetCustomerResponse200SubscriptionsItemItemsItemImagesType0ItemType1,
        )
        from ..models.get_customer_response_200_subscriptions_item_items_item_metadata_type_0 import (
            GetCustomerResponse200SubscriptionsItemItemsItemMetadataType0,
        )

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        enabled = d.pop("enabled")

        pricing_schema = d.pop("pricingSchema")

        unit_price = d.pop("unitPrice")

        quantity = d.pop("quantity")

        currency = d.pop("currency")

        def _parse_images(
            data: object,
        ) -> (
            list[
                GetCustomerResponse200SubscriptionsItemItemsItemImagesType0ItemType1
                | str
            ]
            | None
        ):
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                images_type_0 = []
                _images_type_0 = data
                for images_type_0_item_data in _images_type_0:

                    def _parse_images_type_0_item(
                        data: object,
                    ) -> (
                        GetCustomerResponse200SubscriptionsItemItemsItemImagesType0ItemType1
                        | str
                    ):
                        try:
                            if not isinstance(data, dict):
                                raise TypeError()
                            images_type_0_item_type_1 = GetCustomerResponse200SubscriptionsItemItemsItemImagesType0ItemType1.from_dict(
                                data
                            )

                            return images_type_0_item_type_1
                        except (TypeError, ValueError, AttributeError, KeyError):
                            pass
                        return cast(
                            GetCustomerResponse200SubscriptionsItemItemsItemImagesType0ItemType1
                            | str,
                            data,
                        )

                    images_type_0_item = _parse_images_type_0_item(
                        images_type_0_item_data
                    )

                    images_type_0.append(images_type_0_item)

                return images_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[
                    GetCustomerResponse200SubscriptionsItemItemsItemImagesType0ItemType1
                    | str
                ]
                | None,
                data,
            )

        images = _parse_images(d.pop("images"))

        def _parse_metadata(
            data: object,
        ) -> GetCustomerResponse200SubscriptionsItemItemsItemMetadataType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_type_0 = GetCustomerResponse200SubscriptionsItemItemsItemMetadataType0.from_dict(
                    data
                )

                return metadata_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetCustomerResponse200SubscriptionsItemItemsItemMetadataType0 | None,
                data,
            )

        metadata = _parse_metadata(d.pop("metadata"))

        def _parse_external_reference(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_reference = _parse_external_reference(d.pop("externalReference"))

        updated_at = d.pop("updatedAt")

        created_at = d.pop("createdAt")

        get_customer_response_200_subscriptions_item_items_item = cls(
            id=id,
            name=name,
            description=description,
            enabled=enabled,
            pricing_schema=pricing_schema,
            unit_price=unit_price,
            quantity=quantity,
            currency=currency,
            images=images,
            metadata=metadata,
            external_reference=external_reference,
            updated_at=updated_at,
            created_at=created_at,
        )

        return get_customer_response_200_subscriptions_item_items_item

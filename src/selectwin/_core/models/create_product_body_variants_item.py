from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_product_body_variants_item_attributes import (
        CreateProductBodyVariantsItemAttributes,
    )
    from ..models.create_product_body_variants_item_fiscal_type_0 import (
        CreateProductBodyVariantsItemFiscalType0,
    )
    from ..models.create_product_body_variants_item_metadata import (
        CreateProductBodyVariantsItemMetadata,
    )
    from ..models.create_product_body_variants_item_pricing import (
        CreateProductBodyVariantsItemPricing,
    )


T = TypeVar("T", bound="CreateProductBodyVariantsItem")


@_attrs_define
class CreateProductBodyVariantsItem:
    """
    Attributes:
        name (str): Variant name.
        pricing (CreateProductBodyVariantsItemPricing): Price and billing model of the variant.
        description (str | Unset): Description.
        sku (str | Unset): Your SKU.
        images (list[str] | Unset): Image URLs. To attach a file, upload it first (`POST /v1/assets/uploads`, then
            confirm) and send the asset URL.
        metadata (CreateProductBodyVariantsItemMetadata | Unset): Free JSON object — at most 50 keys, keys up to 40
            characters, each value up to 500 characters (its JSON, when not a string), the whole object up to 8192 bytes as
            JSON.
        attributes (CreateProductBodyVariantsItemAttributes | Unset): Free attributes of the variant (size, colour…).
        external_reference (str | Unset): Your own identifier for the variant.
        enabled (bool | Unset): Whether the variant is on sale. Default: True.
        fiscal (CreateProductBodyVariantsItemFiscalType0 | None | Unset): What the variant changes in the fiscal profile
            of the product; `null` clears it.
    """

    name: str
    pricing: CreateProductBodyVariantsItemPricing
    description: str | Unset = UNSET
    sku: str | Unset = UNSET
    images: list[str] | Unset = UNSET
    metadata: CreateProductBodyVariantsItemMetadata | Unset = UNSET
    attributes: CreateProductBodyVariantsItemAttributes | Unset = UNSET
    external_reference: str | Unset = UNSET
    enabled: bool | Unset = True
    fiscal: CreateProductBodyVariantsItemFiscalType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.create_product_body_variants_item_fiscal_type_0 import (
            CreateProductBodyVariantsItemFiscalType0,
        )

        name = self.name

        pricing = self.pricing.to_dict()

        description = self.description

        sku = self.sku

        images: list[str] | Unset = UNSET
        if not isinstance(self.images, Unset):
            images = self.images

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        attributes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.attributes, Unset):
            attributes = self.attributes.to_dict()

        external_reference = self.external_reference

        enabled = self.enabled

        fiscal: dict[str, Any] | None | Unset
        if isinstance(self.fiscal, Unset):
            fiscal = UNSET
        elif isinstance(self.fiscal, CreateProductBodyVariantsItemFiscalType0):
            fiscal = self.fiscal.to_dict()
        else:
            fiscal = self.fiscal

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "pricing": pricing,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if sku is not UNSET:
            field_dict["sku"] = sku
        if images is not UNSET:
            field_dict["images"] = images
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if attributes is not UNSET:
            field_dict["attributes"] = attributes
        if external_reference is not UNSET:
            field_dict["externalReference"] = external_reference
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if fiscal is not UNSET:
            field_dict["fiscal"] = fiscal

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_product_body_variants_item_attributes import (
            CreateProductBodyVariantsItemAttributes,
        )
        from ..models.create_product_body_variants_item_fiscal_type_0 import (
            CreateProductBodyVariantsItemFiscalType0,
        )
        from ..models.create_product_body_variants_item_metadata import (
            CreateProductBodyVariantsItemMetadata,
        )
        from ..models.create_product_body_variants_item_pricing import (
            CreateProductBodyVariantsItemPricing,
        )

        d = dict(src_dict)
        name = d.pop("name")

        pricing = CreateProductBodyVariantsItemPricing.from_dict(d.pop("pricing"))

        description = d.pop("description", UNSET)

        sku = d.pop("sku", UNSET)

        images = cast(list[str], d.pop("images", UNSET))

        _metadata = d.pop("metadata", UNSET)
        metadata: CreateProductBodyVariantsItemMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = CreateProductBodyVariantsItemMetadata.from_dict(_metadata)

        _attributes = d.pop("attributes", UNSET)
        attributes: CreateProductBodyVariantsItemAttributes | Unset
        if isinstance(_attributes, Unset):
            attributes = UNSET
        else:
            attributes = CreateProductBodyVariantsItemAttributes.from_dict(_attributes)

        external_reference = d.pop("externalReference", UNSET)

        enabled = d.pop("enabled", UNSET)

        def _parse_fiscal(
            data: object,
        ) -> CreateProductBodyVariantsItemFiscalType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                fiscal_type_0 = CreateProductBodyVariantsItemFiscalType0.from_dict(data)

                return fiscal_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateProductBodyVariantsItemFiscalType0 | None | Unset, data)

        fiscal = _parse_fiscal(d.pop("fiscal", UNSET))

        create_product_body_variants_item = cls(
            name=name,
            pricing=pricing,
            description=description,
            sku=sku,
            images=images,
            metadata=metadata,
            attributes=attributes,
            external_reference=external_reference,
            enabled=enabled,
            fiscal=fiscal,
        )

        create_product_body_variants_item.additional_properties = d
        return create_product_body_variants_item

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

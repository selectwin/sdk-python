from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_product_variant_put_body_attributes import (
        UpdateProductVariantPutBodyAttributes,
    )
    from ..models.update_product_variant_put_body_fiscal_type_0 import (
        UpdateProductVariantPutBodyFiscalType0,
    )
    from ..models.update_product_variant_put_body_metadata import (
        UpdateProductVariantPutBodyMetadata,
    )
    from ..models.update_product_variant_put_body_pricing import (
        UpdateProductVariantPutBodyPricing,
    )


T = TypeVar("T", bound="UpdateProductVariantPutBody")


@_attrs_define
class UpdateProductVariantPutBody:
    """
    Attributes:
        name (str | Unset): Variant name.
        description (str | Unset): Description.
        sku (str | Unset): Your SKU.
        pricing (UpdateProductVariantPutBodyPricing | Unset): Price and billing model of the variant; only the fields
            sent change.
        images (list[str] | Unset): Image URLs. To attach a file, upload it first (`POST /v1/assets/uploads`, then
            confirm) and send the asset URL.
        metadata (UpdateProductVariantPutBodyMetadata | Unset): Free JSON object — at most 50 keys, keys up to 40
            characters, each value up to 500 characters (its JSON, when not a string), the whole object up to 8192 bytes as
            JSON.
        attributes (UpdateProductVariantPutBodyAttributes | Unset): Free attributes of the variant (size, colour…).
        external_reference (str | Unset): Your own identifier for the variant.
        enabled (bool | Unset): Whether the variant is on sale.
        fiscal (None | Unset | UpdateProductVariantPutBodyFiscalType0): What the variant changes in the fiscal profile
            of the product; `null` clears it.
    """

    name: str | Unset = UNSET
    description: str | Unset = UNSET
    sku: str | Unset = UNSET
    pricing: UpdateProductVariantPutBodyPricing | Unset = UNSET
    images: list[str] | Unset = UNSET
    metadata: UpdateProductVariantPutBodyMetadata | Unset = UNSET
    attributes: UpdateProductVariantPutBodyAttributes | Unset = UNSET
    external_reference: str | Unset = UNSET
    enabled: bool | Unset = UNSET
    fiscal: None | Unset | UpdateProductVariantPutBodyFiscalType0 = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.update_product_variant_put_body_fiscal_type_0 import (
            UpdateProductVariantPutBodyFiscalType0,
        )

        name = self.name

        description = self.description

        sku = self.sku

        pricing: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pricing, Unset):
            pricing = self.pricing.to_dict()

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
        elif isinstance(self.fiscal, UpdateProductVariantPutBodyFiscalType0):
            fiscal = self.fiscal.to_dict()
        else:
            fiscal = self.fiscal

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if sku is not UNSET:
            field_dict["sku"] = sku
        if pricing is not UNSET:
            field_dict["pricing"] = pricing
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
        from ..models.update_product_variant_put_body_attributes import (
            UpdateProductVariantPutBodyAttributes,
        )
        from ..models.update_product_variant_put_body_fiscal_type_0 import (
            UpdateProductVariantPutBodyFiscalType0,
        )
        from ..models.update_product_variant_put_body_metadata import (
            UpdateProductVariantPutBodyMetadata,
        )
        from ..models.update_product_variant_put_body_pricing import (
            UpdateProductVariantPutBodyPricing,
        )

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        sku = d.pop("sku", UNSET)

        _pricing = d.pop("pricing", UNSET)
        pricing: UpdateProductVariantPutBodyPricing | Unset
        if isinstance(_pricing, Unset):
            pricing = UNSET
        else:
            pricing = UpdateProductVariantPutBodyPricing.from_dict(_pricing)

        images = cast(list[str], d.pop("images", UNSET))

        _metadata = d.pop("metadata", UNSET)
        metadata: UpdateProductVariantPutBodyMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = UpdateProductVariantPutBodyMetadata.from_dict(_metadata)

        _attributes = d.pop("attributes", UNSET)
        attributes: UpdateProductVariantPutBodyAttributes | Unset
        if isinstance(_attributes, Unset):
            attributes = UNSET
        else:
            attributes = UpdateProductVariantPutBodyAttributes.from_dict(_attributes)

        external_reference = d.pop("externalReference", UNSET)

        enabled = d.pop("enabled", UNSET)

        def _parse_fiscal(
            data: object,
        ) -> None | Unset | UpdateProductVariantPutBodyFiscalType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                fiscal_type_0 = UpdateProductVariantPutBodyFiscalType0.from_dict(data)

                return fiscal_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateProductVariantPutBodyFiscalType0, data)

        fiscal = _parse_fiscal(d.pop("fiscal", UNSET))

        update_product_variant_put_body = cls(
            name=name,
            description=description,
            sku=sku,
            pricing=pricing,
            images=images,
            metadata=metadata,
            attributes=attributes,
            external_reference=external_reference,
            enabled=enabled,
            fiscal=fiscal,
        )

        update_product_variant_put_body.additional_properties = d
        return update_product_variant_put_body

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

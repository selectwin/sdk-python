from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_product_body_type import CreateProductBodyType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_product_body_fiscal_type_0 import CreateProductBodyFiscalType0
    from ..models.create_product_body_variants_item import CreateProductBodyVariantsItem


T = TypeVar("T", bound="CreateProductBody")


@_attrs_define
class CreateProductBody:
    """
    Attributes:
        name (str): Product name (the `slug` is derived from it).
        type_ (CreateProductBodyType): `physical` (shipped), `digital` or `other`.
        category (str): Category, free text.
        warranty_days (int): Warranty offered to the buyer, in days (7–3650).
        variants (list[CreateProductBodyVariantsItem]): The variants (1–100). The first one is the primary.
        sales_page (str | Unset): URL of the sales page.
        description (str | Unset): Description.
        enabled (bool | Unset): Whether the product is on sale. Default: True.
        language (str | Unset): Language of the product (e.g. `pt-BR`). Default: 'pt-BR'.
        external_reference (str | Unset): Your own identifier for the product.
        images (list[str] | Unset): Image URLs. To attach a file, upload it first (`POST /v1/assets/uploads`, then
            confirm) and send the asset URL.
        fiscal (CreateProductBodyFiscalType0 | None | Unset): Fiscal profile of the product; `null` clears it.
    """

    name: str
    type_: CreateProductBodyType
    category: str
    warranty_days: int
    variants: list[CreateProductBodyVariantsItem]
    sales_page: str | Unset = UNSET
    description: str | Unset = UNSET
    enabled: bool | Unset = True
    language: str | Unset = "pt-BR"
    external_reference: str | Unset = UNSET
    images: list[str] | Unset = UNSET
    fiscal: CreateProductBodyFiscalType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.create_product_body_fiscal_type_0 import (
            CreateProductBodyFiscalType0,
        )

        name = self.name

        type_ = self.type_.value

        category = self.category

        warranty_days = self.warranty_days

        variants = []
        for variants_item_data in self.variants:
            variants_item = variants_item_data.to_dict()
            variants.append(variants_item)

        sales_page = self.sales_page

        description = self.description

        enabled = self.enabled

        language = self.language

        external_reference = self.external_reference

        images: list[str] | Unset = UNSET
        if not isinstance(self.images, Unset):
            images = self.images

        fiscal: dict[str, Any] | None | Unset
        if isinstance(self.fiscal, Unset):
            fiscal = UNSET
        elif isinstance(self.fiscal, CreateProductBodyFiscalType0):
            fiscal = self.fiscal.to_dict()
        else:
            fiscal = self.fiscal

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "type": type_,
                "category": category,
                "warrantyDays": warranty_days,
                "variants": variants,
            }
        )
        if sales_page is not UNSET:
            field_dict["salesPage"] = sales_page
        if description is not UNSET:
            field_dict["description"] = description
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if language is not UNSET:
            field_dict["language"] = language
        if external_reference is not UNSET:
            field_dict["externalReference"] = external_reference
        if images is not UNSET:
            field_dict["images"] = images
        if fiscal is not UNSET:
            field_dict["fiscal"] = fiscal

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_product_body_fiscal_type_0 import (
            CreateProductBodyFiscalType0,
        )
        from ..models.create_product_body_variants_item import (
            CreateProductBodyVariantsItem,
        )

        d = dict(src_dict)
        name = d.pop("name")

        type_ = CreateProductBodyType(d.pop("type"))

        category = d.pop("category")

        warranty_days = d.pop("warrantyDays")

        variants = []
        _variants = d.pop("variants")
        for variants_item_data in _variants:
            variants_item = CreateProductBodyVariantsItem.from_dict(variants_item_data)

            variants.append(variants_item)

        sales_page = d.pop("salesPage", UNSET)

        description = d.pop("description", UNSET)

        enabled = d.pop("enabled", UNSET)

        language = d.pop("language", UNSET)

        external_reference = d.pop("externalReference", UNSET)

        images = cast(list[str], d.pop("images", UNSET))

        def _parse_fiscal(data: object) -> CreateProductBodyFiscalType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                fiscal_type_0 = CreateProductBodyFiscalType0.from_dict(data)

                return fiscal_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateProductBodyFiscalType0 | None | Unset, data)

        fiscal = _parse_fiscal(d.pop("fiscal", UNSET))

        create_product_body = cls(
            name=name,
            type_=type_,
            category=category,
            warranty_days=warranty_days,
            variants=variants,
            sales_page=sales_page,
            description=description,
            enabled=enabled,
            language=language,
            external_reference=external_reference,
            images=images,
            fiscal=fiscal,
        )

        create_product_body.additional_properties = d
        return create_product_body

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

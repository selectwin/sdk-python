from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.update_product_put_body_type import UpdateProductPutBodyType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_product_put_body_fiscal_type_0 import (
        UpdateProductPutBodyFiscalType0,
    )


T = TypeVar("T", bound="UpdateProductPutBody")


@_attrs_define
class UpdateProductPutBody:
    """
    Attributes:
        name (str | Unset): Product name (the `slug` is derived from it).
        sales_page (str | Unset): URL of the sales page.
        description (str | Unset): Description.
        enabled (bool | Unset): Whether the product is on sale.
        type_ (UpdateProductPutBodyType | Unset): `physical` (shipped), `digital` or `other`.
        language (str | Unset): Language of the product (e.g. `pt-BR`).
        category (str | Unset): Category, free text.
        external_reference (str | Unset): Your own identifier for the product.
        warranty_days (int | Unset): Warranty offered to the buyer, in days (7–3650).
        images (list[str] | Unset): Image URLs. To attach a file, upload it first (`POST /v1/assets/uploads`, then
            confirm) and send the asset URL.
        fiscal (None | Unset | UpdateProductPutBodyFiscalType0): Fiscal profile of the product; `null` clears it.
    """

    name: str | Unset = UNSET
    sales_page: str | Unset = UNSET
    description: str | Unset = UNSET
    enabled: bool | Unset = UNSET
    type_: UpdateProductPutBodyType | Unset = UNSET
    language: str | Unset = UNSET
    category: str | Unset = UNSET
    external_reference: str | Unset = UNSET
    warranty_days: int | Unset = UNSET
    images: list[str] | Unset = UNSET
    fiscal: None | Unset | UpdateProductPutBodyFiscalType0 = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.update_product_put_body_fiscal_type_0 import (
            UpdateProductPutBodyFiscalType0,
        )

        name = self.name

        sales_page = self.sales_page

        description = self.description

        enabled = self.enabled

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        language = self.language

        category = self.category

        external_reference = self.external_reference

        warranty_days = self.warranty_days

        images: list[str] | Unset = UNSET
        if not isinstance(self.images, Unset):
            images = self.images

        fiscal: dict[str, Any] | None | Unset
        if isinstance(self.fiscal, Unset):
            fiscal = UNSET
        elif isinstance(self.fiscal, UpdateProductPutBodyFiscalType0):
            fiscal = self.fiscal.to_dict()
        else:
            fiscal = self.fiscal

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if sales_page is not UNSET:
            field_dict["salesPage"] = sales_page
        if description is not UNSET:
            field_dict["description"] = description
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if type_ is not UNSET:
            field_dict["type"] = type_
        if language is not UNSET:
            field_dict["language"] = language
        if category is not UNSET:
            field_dict["category"] = category
        if external_reference is not UNSET:
            field_dict["externalReference"] = external_reference
        if warranty_days is not UNSET:
            field_dict["warrantyDays"] = warranty_days
        if images is not UNSET:
            field_dict["images"] = images
        if fiscal is not UNSET:
            field_dict["fiscal"] = fiscal

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_product_put_body_fiscal_type_0 import (
            UpdateProductPutBodyFiscalType0,
        )

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        sales_page = d.pop("salesPage", UNSET)

        description = d.pop("description", UNSET)

        enabled = d.pop("enabled", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: UpdateProductPutBodyType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = UpdateProductPutBodyType(_type_)

        language = d.pop("language", UNSET)

        category = d.pop("category", UNSET)

        external_reference = d.pop("externalReference", UNSET)

        warranty_days = d.pop("warrantyDays", UNSET)

        images = cast(list[str], d.pop("images", UNSET))

        def _parse_fiscal(
            data: object,
        ) -> None | Unset | UpdateProductPutBodyFiscalType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                fiscal_type_0 = UpdateProductPutBodyFiscalType0.from_dict(data)

                return fiscal_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateProductPutBodyFiscalType0, data)

        fiscal = _parse_fiscal(d.pop("fiscal", UNSET))

        update_product_put_body = cls(
            name=name,
            sales_page=sales_page,
            description=description,
            enabled=enabled,
            type_=type_,
            language=language,
            category=category,
            external_reference=external_reference,
            warranty_days=warranty_days,
            images=images,
            fiscal=fiscal,
        )

        update_product_put_body.additional_properties = d
        return update_product_put_body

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

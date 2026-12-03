from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.get_public_pricing_response_200_products_item_plans_item_items_item_product_kind import (
    GetPublicPricingResponse200ProductsItemPlansItemItemsItemProductKind,
)

T = TypeVar(
    "T", bound="GetPublicPricingResponse200ProductsItemPlansItemItemsItemProduct"
)


@_attrs_define
class GetPublicPricingResponse200ProductsItemPlansItemItemsItemProduct:
    """The product the bundled plan belongs to.

    Attributes:
        code (str): Product code.
        name (str): Product name.
        kind (GetPublicPricingResponse200ProductsItemPlansItemItemsItemProductKind): Kind of product.
    """

    code: str
    name: str
    kind: GetPublicPricingResponse200ProductsItemPlansItemItemsItemProductKind

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        name = self.name

        kind = self.kind.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "code": code,
                "name": name,
                "kind": kind,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = d.pop("code")

        name = d.pop("name")

        kind = GetPublicPricingResponse200ProductsItemPlansItemItemsItemProductKind(
            d.pop("kind")
        )

        get_public_pricing_response_200_products_item_plans_item_items_item_product = (
            cls(
                code=code,
                name=name,
                kind=kind,
            )
        )

        return (
            get_public_pricing_response_200_products_item_plans_item_items_item_product
        )

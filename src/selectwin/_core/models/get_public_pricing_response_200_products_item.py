from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.get_public_pricing_response_200_products_item_kind import (
    GetPublicPricingResponse200ProductsItemKind,
)

if TYPE_CHECKING:
    from ..models.get_public_pricing_response_200_products_item_plans_item import (
        GetPublicPricingResponse200ProductsItemPlansItem,
    )


T = TypeVar("T", bound="GetPublicPricingResponse200ProductsItem")


@_attrs_define
class GetPublicPricingResponse200ProductsItem:
    """
    Attributes:
        code (str): Product code (stable identifier).
        name (str): Product name.
        kind (GetPublicPricingResponse200ProductsItemKind): Kind of product.
        plans (list[GetPublicPricingResponse200ProductsItemPlansItem]): The plans of the product.
    """

    code: str
    name: str
    kind: GetPublicPricingResponse200ProductsItemKind
    plans: list[GetPublicPricingResponse200ProductsItemPlansItem]

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        name = self.name

        kind = self.kind.value

        plans = []
        for plans_item_data in self.plans:
            plans_item = plans_item_data.to_dict()
            plans.append(plans_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "code": code,
                "name": name,
                "kind": kind,
                "plans": plans,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_public_pricing_response_200_products_item_plans_item import (
            GetPublicPricingResponse200ProductsItemPlansItem,
        )

        d = dict(src_dict)
        code = d.pop("code")

        name = d.pop("name")

        kind = GetPublicPricingResponse200ProductsItemKind(d.pop("kind"))

        plans = []
        _plans = d.pop("plans")
        for plans_item_data in _plans:
            plans_item = GetPublicPricingResponse200ProductsItemPlansItem.from_dict(
                plans_item_data
            )

            plans.append(plans_item)

        get_public_pricing_response_200_products_item = cls(
            code=code,
            name=name,
            kind=kind,
            plans=plans,
        )

        return get_public_pricing_response_200_products_item

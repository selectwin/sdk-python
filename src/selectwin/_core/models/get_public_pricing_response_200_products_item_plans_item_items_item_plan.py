from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="GetPublicPricingResponse200ProductsItemPlansItemItemsItemPlan")


@_attrs_define
class GetPublicPricingResponse200ProductsItemPlansItemItemsItemPlan:
    """The plan of that product the bundle includes.

    Attributes:
        code (str): Plan code.
        name (str): Plan name.
    """

    code: str
    name: str

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "code": code,
                "name": name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = d.pop("code")

        name = d.pop("name")

        get_public_pricing_response_200_products_item_plans_item_items_item_plan = cls(
            code=code,
            name=name,
        )

        return get_public_pricing_response_200_products_item_plans_item_items_item_plan

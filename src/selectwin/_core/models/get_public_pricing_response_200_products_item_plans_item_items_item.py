from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.get_public_pricing_response_200_products_item_plans_item_items_item_meters_item import (
        GetPublicPricingResponse200ProductsItemPlansItemItemsItemMetersItem,
    )
    from ..models.get_public_pricing_response_200_products_item_plans_item_items_item_plan import (
        GetPublicPricingResponse200ProductsItemPlansItemItemsItemPlan,
    )
    from ..models.get_public_pricing_response_200_products_item_plans_item_items_item_product import (
        GetPublicPricingResponse200ProductsItemPlansItemItemsItemProduct,
    )


T = TypeVar("T", bound="GetPublicPricingResponse200ProductsItemPlansItemItemsItem")


@_attrs_define
class GetPublicPricingResponse200ProductsItemPlansItemItemsItem:
    """
    Attributes:
        product (GetPublicPricingResponse200ProductsItemPlansItemItemsItemProduct): The product the bundled plan belongs
            to.
        plan (GetPublicPricingResponse200ProductsItemPlansItemItemsItemPlan): The plan of that product the bundle
            includes.
        meters (list[GetPublicPricingResponse200ProductsItemPlansItemItemsItemMetersItem]): The meters of that plan.
    """

    product: GetPublicPricingResponse200ProductsItemPlansItemItemsItemProduct
    plan: GetPublicPricingResponse200ProductsItemPlansItemItemsItemPlan
    meters: list[GetPublicPricingResponse200ProductsItemPlansItemItemsItemMetersItem]

    def to_dict(self) -> dict[str, Any]:
        product = self.product.to_dict()

        plan = self.plan.to_dict()

        meters = []
        for meters_item_data in self.meters:
            meters_item = meters_item_data.to_dict()
            meters.append(meters_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "product": product,
                "plan": plan,
                "meters": meters,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_public_pricing_response_200_products_item_plans_item_items_item_meters_item import (
            GetPublicPricingResponse200ProductsItemPlansItemItemsItemMetersItem,
        )
        from ..models.get_public_pricing_response_200_products_item_plans_item_items_item_plan import (
            GetPublicPricingResponse200ProductsItemPlansItemItemsItemPlan,
        )
        from ..models.get_public_pricing_response_200_products_item_plans_item_items_item_product import (
            GetPublicPricingResponse200ProductsItemPlansItemItemsItemProduct,
        )

        d = dict(src_dict)
        product = (
            GetPublicPricingResponse200ProductsItemPlansItemItemsItemProduct.from_dict(
                d.pop("product")
            )
        )

        plan = GetPublicPricingResponse200ProductsItemPlansItemItemsItemPlan.from_dict(
            d.pop("plan")
        )

        meters = []
        _meters = d.pop("meters")
        for meters_item_data in _meters:
            meters_item = GetPublicPricingResponse200ProductsItemPlansItemItemsItemMetersItem.from_dict(
                meters_item_data
            )

            meters.append(meters_item)

        get_public_pricing_response_200_products_item_plans_item_items_item = cls(
            product=product,
            plan=plan,
            meters=meters,
        )

        return get_public_pricing_response_200_products_item_plans_item_items_item

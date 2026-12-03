from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.get_public_pricing_response_200_products_item_plans_item_items_item_meters_item_overage_policy import (
    GetPublicPricingResponse200ProductsItemPlansItemItemsItemMetersItemOveragePolicy,
)
from ..models.get_public_pricing_response_200_products_item_plans_item_items_item_meters_item_unit import (
    GetPublicPricingResponse200ProductsItemPlansItemItemsItemMetersItemUnit,
)

T = TypeVar(
    "T", bound="GetPublicPricingResponse200ProductsItemPlansItemItemsItemMetersItem"
)


@_attrs_define
class GetPublicPricingResponse200ProductsItemPlansItemItemsItemMetersItem:
    """
    Attributes:
        code (str): records (Lince) · storage, bandwidth (Club, in bytes) · dispatches (apps) · sms (SmartOps - SMS) ·
            domains (custom domain).
        label (str): Display name of the meter.
        unit (GetPublicPricingResponse200ProductsItemPlansItemItemsItemMetersItemUnit): Unit of the meter: `count` or
            `bytes`.
        included_units (int | None): Monthly allowance; null = no allowance.
        overage_policy (GetPublicPricingResponse200ProductsItemPlansItemItemsItemMetersItemOveragePolicy): block = the
            product stops at the allowance · charge = each block above it is charged.
        overage_unit_price_cents (int | None): Price of ONE overage block, in cents.
        overage_block_size (int | None): Block size, in the meter unit.
    """

    code: str
    label: str
    unit: GetPublicPricingResponse200ProductsItemPlansItemItemsItemMetersItemUnit
    included_units: int | None
    overage_policy: (
        GetPublicPricingResponse200ProductsItemPlansItemItemsItemMetersItemOveragePolicy
    )
    overage_unit_price_cents: int | None
    overage_block_size: int | None

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        label = self.label

        unit = self.unit.value

        included_units: int | None
        included_units = self.included_units

        overage_policy = self.overage_policy.value

        overage_unit_price_cents: int | None
        overage_unit_price_cents = self.overage_unit_price_cents

        overage_block_size: int | None
        overage_block_size = self.overage_block_size

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "code": code,
                "label": label,
                "unit": unit,
                "includedUnits": included_units,
                "overagePolicy": overage_policy,
                "overageUnitPriceCents": overage_unit_price_cents,
                "overageBlockSize": overage_block_size,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = d.pop("code")

        label = d.pop("label")

        unit = GetPublicPricingResponse200ProductsItemPlansItemItemsItemMetersItemUnit(
            d.pop("unit")
        )

        def _parse_included_units(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        included_units = _parse_included_units(d.pop("includedUnits"))

        overage_policy = GetPublicPricingResponse200ProductsItemPlansItemItemsItemMetersItemOveragePolicy(
            d.pop("overagePolicy")
        )

        def _parse_overage_unit_price_cents(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        overage_unit_price_cents = _parse_overage_unit_price_cents(
            d.pop("overageUnitPriceCents")
        )

        def _parse_overage_block_size(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        overage_block_size = _parse_overage_block_size(d.pop("overageBlockSize"))

        get_public_pricing_response_200_products_item_plans_item_items_item_meters_item = cls(
            code=code,
            label=label,
            unit=unit,
            included_units=included_units,
            overage_policy=overage_policy,
            overage_unit_price_cents=overage_unit_price_cents,
            overage_block_size=overage_block_size,
        )

        return get_public_pricing_response_200_products_item_plans_item_items_item_meters_item

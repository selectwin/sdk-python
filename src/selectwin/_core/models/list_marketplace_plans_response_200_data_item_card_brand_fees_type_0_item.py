from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="ListMarketplacePlansResponse200DataItemCardBrandFeesType0Item")


@_attrs_define
class ListMarketplacePlansResponse200DataItemCardBrandFeesType0Item:
    """The fee of one card brand.

    Attributes:
        brand (str): Card brand.
        debit (float | None): Debit fee for this brand, percent; `null` = the plan’s `debit` applies.
        credit (list[float]): Credit fee for this brand, percent, by number of installments (first item = 1x).
    """

    brand: str
    debit: float | None
    credit: list[float]

    def to_dict(self) -> dict[str, Any]:
        brand = self.brand

        debit: float | None
        debit = self.debit

        credit = self.credit

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "brand": brand,
                "debit": debit,
                "credit": credit,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        brand = d.pop("brand")

        def _parse_debit(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        debit = _parse_debit(d.pop("debit"))

        credit = cast(list[float], d.pop("credit"))

        list_marketplace_plans_response_200_data_item_card_brand_fees_type_0_item = cls(
            brand=brand,
            debit=debit,
            credit=credit,
        )

        return list_marketplace_plans_response_200_data_item_card_brand_fees_type_0_item

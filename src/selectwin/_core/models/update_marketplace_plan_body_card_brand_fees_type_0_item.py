from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateMarketplacePlanBodyCardBrandFeesType0Item")


@_attrs_define
class UpdateMarketplacePlanBodyCardBrandFeesType0Item:
    """The fee of one card brand.

    Attributes:
        brand (str): Card brand: `visa`, `mastercard`, `elo`, `american-express`, `hipercard`, `diners-club`…
        credit (list[float]): Credit fee, as a percentage of the sale (0–100), by number of installments: the first item
            is 1x, the second 2x… Past the last item, the last one applies. On credit every brand pays one rate per number
            of installments: the highest of the sheet.
        debit (float | Unset): Debit fee for this brand, as a percentage of the sale (0–100). Omitted ⇒ the plan’s
            `debit` applies.
    """

    brand: str
    credit: list[float]
    debit: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        brand = self.brand

        credit = self.credit

        debit = self.debit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "brand": brand,
                "credit": credit,
            }
        )
        if debit is not UNSET:
            field_dict["debit"] = debit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        brand = d.pop("brand")

        credit = cast(list[float], d.pop("credit"))

        debit = d.pop("debit", UNSET)

        update_marketplace_plan_body_card_brand_fees_type_0_item = cls(
            brand=brand,
            credit=credit,
            debit=debit,
        )

        update_marketplace_plan_body_card_brand_fees_type_0_item.additional_properties = d
        return update_marketplace_plan_body_card_brand_fees_type_0_item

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

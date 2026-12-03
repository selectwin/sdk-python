from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_product_body_variants_item_pricing_transform_quantity_round import (
    CreateProductBodyVariantsItemPricingTransformQuantityRound,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateProductBodyVariantsItemPricingTransformQuantity")


@_attrs_define
class CreateProductBodyVariantsItemPricingTransformQuantity:
    """For `schema=package`: how many units make one block, and how a partial block is rounded.

    Attributes:
        divide_by (int): Units per block.
        round_ (CreateProductBodyVariantsItemPricingTransformQuantityRound | Unset): How a partial block is rounded.
            Default: CreateProductBodyVariantsItemPricingTransformQuantityRound.UP.
    """

    divide_by: int
    round_: CreateProductBodyVariantsItemPricingTransformQuantityRound | Unset = (
        CreateProductBodyVariantsItemPricingTransformQuantityRound.UP
    )
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        divide_by = self.divide_by

        round_: str | Unset = UNSET
        if not isinstance(self.round_, Unset):
            round_ = self.round_.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "divideBy": divide_by,
            }
        )
        if round_ is not UNSET:
            field_dict["round"] = round_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        divide_by = d.pop("divideBy")

        _round_ = d.pop("round", UNSET)
        round_: CreateProductBodyVariantsItemPricingTransformQuantityRound | Unset
        if isinstance(_round_, Unset):
            round_ = UNSET
        else:
            round_ = CreateProductBodyVariantsItemPricingTransformQuantityRound(_round_)

        create_product_body_variants_item_pricing_transform_quantity = cls(
            divide_by=divide_by,
            round_=round_,
        )

        create_product_body_variants_item_pricing_transform_quantity.additional_properties = d
        return create_product_body_variants_item_pricing_transform_quantity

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

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ValidateCouponBody")


@_attrs_define
class ValidateCouponBody:
    """
    Attributes:
        code (str): The coupon code.
        amount (int): Cart amount in cents, before the discount.
        item_count (int | Unset): Number of items in the cart.
        item_ids (list[str] | Unset): Variant ids in the cart — for coupons restricted to specific items.
        customer_id (str | Unset): The buyer — for coupons limited to one use per customer or to specific customers.
    """

    code: str
    amount: int
    item_count: int | Unset = UNSET
    item_ids: list[str] | Unset = UNSET
    customer_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        amount = self.amount

        item_count = self.item_count

        item_ids: list[str] | Unset = UNSET
        if not isinstance(self.item_ids, Unset):
            item_ids = self.item_ids

        customer_id = self.customer_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code": code,
                "amount": amount,
            }
        )
        if item_count is not UNSET:
            field_dict["itemCount"] = item_count
        if item_ids is not UNSET:
            field_dict["itemIds"] = item_ids
        if customer_id is not UNSET:
            field_dict["customerId"] = customer_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = d.pop("code")

        amount = d.pop("amount")

        item_count = d.pop("itemCount", UNSET)

        item_ids = cast(list[str], d.pop("itemIds", UNSET))

        customer_id = d.pop("customerId", UNSET)

        validate_coupon_body = cls(
            code=code,
            amount=amount,
            item_count=item_count,
            item_ids=item_ids,
            customer_id=customer_id,
        )

        validate_coupon_body.additional_properties = d
        return validate_coupon_body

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

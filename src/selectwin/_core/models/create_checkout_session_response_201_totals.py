from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="CreateCheckoutSessionResponse201Totals")


@_attrs_define
class CreateCheckoutSessionResponse201Totals:
    """The totals of the cart; all `null` when it was never priced.

    Attributes:
        amount (int | None): Cart total, in cents; `null` when the cart was never priced.
        discount (int | None): Total discount, in cents.
        shipping (int | None): Shipping total, in cents.
        tax (int | None): Tax total, in cents.
    """

    amount: int | None
    discount: int | None
    shipping: int | None
    tax: int | None

    def to_dict(self) -> dict[str, Any]:
        amount: int | None
        amount = self.amount

        discount: int | None
        discount = self.discount

        shipping: int | None
        shipping = self.shipping

        tax: int | None
        tax = self.tax

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "amount": amount,
                "discount": discount,
                "shipping": shipping,
                "tax": tax,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_amount(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        amount = _parse_amount(d.pop("amount"))

        def _parse_discount(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        discount = _parse_discount(d.pop("discount"))

        def _parse_shipping(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        shipping = _parse_shipping(d.pop("shipping"))

        def _parse_tax(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        tax = _parse_tax(d.pop("tax"))

        create_checkout_session_response_201_totals = cls(
            amount=amount,
            discount=discount,
            shipping=shipping,
            tax=tax,
        )

        return create_checkout_session_response_201_totals

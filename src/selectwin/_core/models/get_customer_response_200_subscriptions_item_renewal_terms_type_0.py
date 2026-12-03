from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.get_customer_response_200_subscriptions_item_renewal_terms_type_0_discount_method_type_0 import (
    GetCustomerResponse200SubscriptionsItemRenewalTermsType0DiscountMethodType0,
)

T = TypeVar("T", bound="GetCustomerResponse200SubscriptionsItemRenewalTermsType0")


@_attrs_define
class GetCustomerResponse200SubscriptionsItemRenewalTermsType0:
    """What each renewal charges besides the items, frozen when the subscription was created.

    Attributes:
        shipping (bool): Whether the shipping is charged on every renewal.
        shipping_amount (int): The shipping quoted at the checkout, in cents (0 = none).
        method_discount (bool): Whether the payment-method discount applies to the renewals charged by `discountMethod`.
        discount_method (GetCustomerResponse200SubscriptionsItemRenewalTermsType0DiscountMethodType0 | None): The method
            that granted the discount at the checkout; `null` when none.
        discount_percentage (float): The discount of that method, as a percentage (e.g. 5 = 5%).
    """

    shipping: bool
    shipping_amount: int
    method_discount: bool
    discount_method: (
        GetCustomerResponse200SubscriptionsItemRenewalTermsType0DiscountMethodType0
        | None
    )
    discount_percentage: float

    def to_dict(self) -> dict[str, Any]:
        shipping = self.shipping

        shipping_amount = self.shipping_amount

        method_discount = self.method_discount

        discount_method: None | str
        if isinstance(
            self.discount_method,
            GetCustomerResponse200SubscriptionsItemRenewalTermsType0DiscountMethodType0,
        ):
            discount_method = self.discount_method.value
        else:
            discount_method = self.discount_method

        discount_percentage = self.discount_percentage

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "shipping": shipping,
                "shippingAmount": shipping_amount,
                "methodDiscount": method_discount,
                "discountMethod": discount_method,
                "discountPercentage": discount_percentage,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        shipping = d.pop("shipping")

        shipping_amount = d.pop("shippingAmount")

        method_discount = d.pop("methodDiscount")

        def _parse_discount_method(
            data: object,
        ) -> (
            GetCustomerResponse200SubscriptionsItemRenewalTermsType0DiscountMethodType0
            | None
        ):
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                discount_method_type_0 = GetCustomerResponse200SubscriptionsItemRenewalTermsType0DiscountMethodType0(
                    data
                )

                return discount_method_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetCustomerResponse200SubscriptionsItemRenewalTermsType0DiscountMethodType0
                | None,
                data,
            )

        discount_method = _parse_discount_method(d.pop("discountMethod"))

        discount_percentage = d.pop("discountPercentage")

        get_customer_response_200_subscriptions_item_renewal_terms_type_0 = cls(
            shipping=shipping,
            shipping_amount=shipping_amount,
            method_discount=method_discount,
            discount_method=discount_method,
            discount_percentage=discount_percentage,
        )

        return get_customer_response_200_subscriptions_item_renewal_terms_type_0

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="TestCheckoutPaymentLinkResponse201ItemsItem")


@_attrs_define
class TestCheckoutPaymentLinkResponse201ItemsItem:
    """A line of the test link: the production variant and its sandbox copy.

    Attributes:
        live_variant_id (str): The production variant.
        variant_id (str): Its copy in the sandbox.
        product_id (str): The sandbox product of the copy.
        quantity (int): Quantity.
        copied_now (bool): Whether the sandbox copy was created by this test.
    """

    live_variant_id: str
    variant_id: str
    product_id: str
    quantity: int
    copied_now: bool

    def to_dict(self) -> dict[str, Any]:
        live_variant_id = self.live_variant_id

        variant_id = self.variant_id

        product_id = self.product_id

        quantity = self.quantity

        copied_now = self.copied_now

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "liveVariantId": live_variant_id,
                "variantId": variant_id,
                "productId": product_id,
                "quantity": quantity,
                "copiedNow": copied_now,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        live_variant_id = d.pop("liveVariantId")

        variant_id = d.pop("variantId")

        product_id = d.pop("productId")

        quantity = d.pop("quantity")

        copied_now = d.pop("copiedNow")

        test_checkout_payment_link_response_201_items_item = cls(
            live_variant_id=live_variant_id,
            variant_id=variant_id,
            product_id=product_id,
            quantity=quantity,
            copied_now=copied_now,
        )

        return test_checkout_payment_link_response_201_items_item

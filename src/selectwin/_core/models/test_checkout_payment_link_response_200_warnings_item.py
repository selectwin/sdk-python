from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.test_checkout_payment_link_response_200_warnings_item_code import (
    TestCheckoutPaymentLinkResponse200WarningsItemCode,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="TestCheckoutPaymentLinkResponse200WarningsItem")


@_attrs_define
class TestCheckoutPaymentLinkResponse200WarningsItem:
    """
    Attributes:
        code (TestCheckoutPaymentLinkResponse200WarningsItemCode): What did not carry over: `variantsNotOnSale`,
            `couponsNotInSandbox`, `templateNotCarried` or `integrationNotCarried`.
        values (list[str] | Unset): The affected ids or codes.
    """

    code: TestCheckoutPaymentLinkResponse200WarningsItemCode
    values: list[str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        code = self.code.value

        values: list[str] | Unset = UNSET
        if not isinstance(self.values, Unset):
            values = self.values

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "code": code,
            }
        )
        if values is not UNSET:
            field_dict["values"] = values

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = TestCheckoutPaymentLinkResponse200WarningsItemCode(d.pop("code"))

        values = cast(list[str], d.pop("values", UNSET))

        test_checkout_payment_link_response_200_warnings_item = cls(
            code=code,
            values=values,
        )

        return test_checkout_payment_link_response_200_warnings_item

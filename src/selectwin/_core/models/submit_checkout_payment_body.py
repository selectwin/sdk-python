from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.submit_checkout_payment_body_payment import (
        SubmitCheckoutPaymentBodyPayment,
    )


T = TypeVar("T", bound="SubmitCheckoutPaymentBody")


@_attrs_define
class SubmitCheckoutPaymentBody:
    """
    Attributes:
        payment (SubmitCheckoutPaymentBodyPayment): The payment selection; the cart and the buyer come from the session.
    """

    payment: SubmitCheckoutPaymentBodyPayment
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        payment = self.payment.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "payment": payment,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.submit_checkout_payment_body_payment import (
            SubmitCheckoutPaymentBodyPayment,
        )

        d = dict(src_dict)
        payment = SubmitCheckoutPaymentBodyPayment.from_dict(d.pop("payment"))

        submit_checkout_payment_body = cls(
            payment=payment,
        )

        submit_checkout_payment_body.additional_properties = d
        return submit_checkout_payment_body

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

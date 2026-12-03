from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.submit_checkout_payment_body_payment_method import (
    SubmitCheckoutPaymentBodyPaymentMethod,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="SubmitCheckoutPaymentBodyPayment")


@_attrs_define
class SubmitCheckoutPaymentBodyPayment:
    """The payment selection; the cart and the buyer come from the session.

    Attributes:
        method (SubmitCheckoutPaymentBodyPaymentMethod): Payment method: `credit`, `pix` or `billet`.
        card_id (str | Unset): The saved card to charge; required for `credit`.
        installments (int | Unset): Number of installments (1–21); the maximum offered is the one configured for the
            account. Default: 1.
        capture (bool | Unset): Whether to capture the card charge at once (`true`) or only authorize it (`false`).
            Default: True.
    """

    method: SubmitCheckoutPaymentBodyPaymentMethod
    card_id: str | Unset = UNSET
    installments: int | Unset = 1
    capture: bool | Unset = True
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        method = self.method.value

        card_id = self.card_id

        installments = self.installments

        capture = self.capture

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "method": method,
            }
        )
        if card_id is not UNSET:
            field_dict["cardId"] = card_id
        if installments is not UNSET:
            field_dict["installments"] = installments
        if capture is not UNSET:
            field_dict["capture"] = capture

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        method = SubmitCheckoutPaymentBodyPaymentMethod(d.pop("method"))

        card_id = d.pop("cardId", UNSET)

        installments = d.pop("installments", UNSET)

        capture = d.pop("capture", UNSET)

        submit_checkout_payment_body_payment = cls(
            method=method,
            card_id=card_id,
            installments=installments,
            capture=capture,
        )

        submit_checkout_payment_body_payment.additional_properties = d
        return submit_checkout_payment_body_payment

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

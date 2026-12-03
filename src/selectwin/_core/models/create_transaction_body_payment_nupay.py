from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateTransactionBodyPaymentNupay")


@_attrs_define
class CreateTransactionBodyPaymentNupay:
    """NuPay options — required with `method=nupay`. The charge comes back with `payment.nupayPaymentUrl`, where the buyer
    approves it.

        Attributes:
            return_url (str): Where the buyer comes back to after approving the payment in the app.
            cancel_url (str): Where the buyer comes back to after giving up.
            order_url (str | Unset): The order page in your store.
            expires_in_minutes (int | Unset): How long the buyer has to approve, in minutes (default from your account
                settings, else 30).
    """

    return_url: str
    cancel_url: str
    order_url: str | Unset = UNSET
    expires_in_minutes: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return_url = self.return_url

        cancel_url = self.cancel_url

        order_url = self.order_url

        expires_in_minutes = self.expires_in_minutes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "returnUrl": return_url,
                "cancelUrl": cancel_url,
            }
        )
        if order_url is not UNSET:
            field_dict["orderUrl"] = order_url
        if expires_in_minutes is not UNSET:
            field_dict["expiresInMinutes"] = expires_in_minutes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        return_url = d.pop("returnUrl")

        cancel_url = d.pop("cancelUrl")

        order_url = d.pop("orderUrl", UNSET)

        expires_in_minutes = d.pop("expiresInMinutes", UNSET)

        create_transaction_body_payment_nupay = cls(
            return_url=return_url,
            cancel_url=cancel_url,
            order_url=order_url,
            expires_in_minutes=expires_in_minutes,
        )

        create_transaction_body_payment_nupay.additional_properties = d
        return create_transaction_body_payment_nupay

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

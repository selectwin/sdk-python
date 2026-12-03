from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateSubscriptionBodyPaymentCard")


@_attrs_define
class CreateSubscriptionBodyPaymentCard:
    """The card of a credit charge: a saved card (`id`), a token minted in the buyer browser (`token`), or the full card
    inline. The inline card is tokenized before the charge.

        Attributes:
            id (str | Unset): A saved card of the customer.
            token (str | Unset): Single-use card token minted in the buyer browser by `POST /v1/tokenization/tokens` (valid
                for one hour).
            holder_name (str | Unset): Name printed on the card (inline card only).
            expiration_month (int | Unset): Expiry month, 1–12 (inline card only).
            expiration_year (int | Unset): Expiry year, 4 digits — 2 digits are accepted (inline card only).
            numbering (str | Unset): Card number (PAN), digits only — spaces and dashes are stripped. Tokenized on receipt.
            security_code (str | Unset): Card security code (CVV/CVC), 3 or 4 digits.
    """

    id: str | Unset = UNSET
    token: str | Unset = UNSET
    holder_name: str | Unset = UNSET
    expiration_month: int | Unset = UNSET
    expiration_year: int | Unset = UNSET
    numbering: str | Unset = UNSET
    security_code: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        token = self.token

        holder_name = self.holder_name

        expiration_month = self.expiration_month

        expiration_year = self.expiration_year

        numbering = self.numbering

        security_code = self.security_code

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if token is not UNSET:
            field_dict["token"] = token
        if holder_name is not UNSET:
            field_dict["holderName"] = holder_name
        if expiration_month is not UNSET:
            field_dict["expirationMonth"] = expiration_month
        if expiration_year is not UNSET:
            field_dict["expirationYear"] = expiration_year
        if numbering is not UNSET:
            field_dict["numbering"] = numbering
        if security_code is not UNSET:
            field_dict["securityCode"] = security_code

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        token = d.pop("token", UNSET)

        holder_name = d.pop("holderName", UNSET)

        expiration_month = d.pop("expirationMonth", UNSET)

        expiration_year = d.pop("expirationYear", UNSET)

        numbering = d.pop("numbering", UNSET)

        security_code = d.pop("securityCode", UNSET)

        create_subscription_body_payment_card = cls(
            id=id,
            token=token,
            holder_name=holder_name,
            expiration_month=expiration_month,
            expiration_year=expiration_year,
            numbering=numbering,
            security_code=security_code,
        )

        create_subscription_body_payment_card.additional_properties = d
        return create_subscription_body_payment_card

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

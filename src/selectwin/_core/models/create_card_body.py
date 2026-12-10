from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateCardBody")


@_attrs_define
class CreateCardBody:
    """
    Attributes:
        customer_id (str): The customer the card belongs to.
        token (str | Unset): Single-use card token minted in the buyer browser by `POST /v1/tokenization/tokens` (valid
            for one hour).
        holder_name (str | Unset): Name printed on the card (inline card only).
        expiration_month (int | Unset): Expiry month, 1–12 (inline card only).
        expiration_year (int | Unset): Expiry year, 4 digits — 2 digits are accepted (inline card only).
        numbering (str | Unset): Card number (PAN), digits only — spaces and dashes are stripped. Tokenized on receipt.
        security_code (str | Unset): Card security code (CVV/CVC), 3 or 4 digits.
        primary (bool | Unset): Make this the primary card of the customer — the previous one stops being primary.
            Absent: the card is primary only when the customer has none.
    """

    customer_id: str
    token: str | Unset = UNSET
    holder_name: str | Unset = UNSET
    expiration_month: int | Unset = UNSET
    expiration_year: int | Unset = UNSET
    numbering: str | Unset = UNSET
    security_code: str | Unset = UNSET
    primary: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        customer_id = self.customer_id

        token = self.token

        holder_name = self.holder_name

        expiration_month = self.expiration_month

        expiration_year = self.expiration_year

        numbering = self.numbering

        security_code = self.security_code

        primary = self.primary

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "customerId": customer_id,
            }
        )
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
        if primary is not UNSET:
            field_dict["primary"] = primary

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        customer_id = d.pop("customerId")

        token = d.pop("token", UNSET)

        holder_name = d.pop("holderName", UNSET)

        expiration_month = d.pop("expirationMonth", UNSET)

        expiration_year = d.pop("expirationYear", UNSET)

        numbering = d.pop("numbering", UNSET)

        security_code = d.pop("securityCode", UNSET)

        primary = d.pop("primary", UNSET)

        create_card_body = cls(
            customer_id=customer_id,
            token=token,
            holder_name=holder_name,
            expiration_month=expiration_month,
            expiration_year=expiration_year,
            numbering=numbering,
            security_code=security_code,
            primary=primary,
        )

        create_card_body.additional_properties = d
        return create_card_body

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

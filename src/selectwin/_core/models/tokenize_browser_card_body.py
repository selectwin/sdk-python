from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="TokenizeBrowserCardBody")


@_attrs_define
class TokenizeBrowserCardBody:
    """
    Attributes:
        holder_name (str): Name printed on the card.
        numbering (str): Card number (PAN), digits only — spaces and dashes are stripped. Tokenized on receipt.
        expiration_month (int): Expiry month, 1–12.
        expiration_year (int): Expiry year, 4 digits — 2 digits are accepted.
        security_code (str): Card security code (CVV/CVC), 3 or 4 digits.
    """

    holder_name: str
    numbering: str
    expiration_month: int
    expiration_year: int
    security_code: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        holder_name = self.holder_name

        numbering = self.numbering

        expiration_month = self.expiration_month

        expiration_year = self.expiration_year

        security_code = self.security_code

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "holderName": holder_name,
                "numbering": numbering,
                "expirationMonth": expiration_month,
                "expirationYear": expiration_year,
                "securityCode": security_code,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        holder_name = d.pop("holderName")

        numbering = d.pop("numbering")

        expiration_month = d.pop("expirationMonth")

        expiration_year = d.pop("expirationYear")

        security_code = d.pop("securityCode")

        tokenize_browser_card_body = cls(
            holder_name=holder_name,
            numbering=numbering,
            expiration_month=expiration_month,
            expiration_year=expiration_year,
            security_code=security_code,
        )

        tokenize_browser_card_body.additional_properties = d
        return tokenize_browser_card_body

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

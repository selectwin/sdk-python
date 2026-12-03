from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="GetTokenizationConfigResponse200TokenizationFields")


@_attrs_define
class GetTokenizationConfigResponse200TokenizationFields:
    """The body field name of each card field.

    Attributes:
        holder_name (str): Body field for the name on the card.
        number (str): Body field for the card number.
        expiration_month (str): Body field for the expiry month.
        expiration_year (str): Body field for the expiry year.
        security_code (str): Body field for the security code.
    """

    holder_name: str
    number: str
    expiration_month: str
    expiration_year: str
    security_code: str

    def to_dict(self) -> dict[str, Any]:
        holder_name = self.holder_name

        number = self.number

        expiration_month = self.expiration_month

        expiration_year = self.expiration_year

        security_code = self.security_code

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "holderName": holder_name,
                "number": number,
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

        number = d.pop("number")

        expiration_month = d.pop("expirationMonth")

        expiration_year = d.pop("expirationYear")

        security_code = d.pop("securityCode")

        get_tokenization_config_response_200_tokenization_fields = cls(
            holder_name=holder_name,
            number=number,
            expiration_month=expiration_month,
            expiration_year=expiration_year,
            security_code=security_code,
        )

        return get_tokenization_config_response_200_tokenization_fields

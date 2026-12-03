from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="TokenizeBrowserCardResponse201Card")


@_attrs_define
class TokenizeBrowserCardResponse201Card:
    """What is known about the card, for display.

    Attributes:
        brand (str): Card brand.
        brand_type (str): `credit`, `debit`…
        first_digits (str): First six digits.
        last_digits (str): Last four digits.
        expiration_month (str): Expiry month (`MM`).
        expiration_year (str): Expiry year (`YYYY`).
        holder_name (str): Name printed on the card.
    """

    brand: str
    brand_type: str
    first_digits: str
    last_digits: str
    expiration_month: str
    expiration_year: str
    holder_name: str

    def to_dict(self) -> dict[str, Any]:
        brand = self.brand

        brand_type = self.brand_type

        first_digits = self.first_digits

        last_digits = self.last_digits

        expiration_month = self.expiration_month

        expiration_year = self.expiration_year

        holder_name = self.holder_name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "brand": brand,
                "brandType": brand_type,
                "firstDigits": first_digits,
                "lastDigits": last_digits,
                "expirationMonth": expiration_month,
                "expirationYear": expiration_year,
                "holderName": holder_name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        brand = d.pop("brand")

        brand_type = d.pop("brandType")

        first_digits = d.pop("firstDigits")

        last_digits = d.pop("lastDigits")

        expiration_month = d.pop("expirationMonth")

        expiration_year = d.pop("expirationYear")

        holder_name = d.pop("holderName")

        tokenize_browser_card_response_201_card = cls(
            brand=brand,
            brand_type=brand_type,
            first_digits=first_digits,
            last_digits=last_digits,
            expiration_month=expiration_month,
            expiration_year=expiration_year,
            holder_name=holder_name,
        )

        return tokenize_browser_card_response_201_card

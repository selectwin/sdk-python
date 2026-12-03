from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateSubscriptionBodyCustomerTelephone")


@_attrs_define
class CreateSubscriptionBodyCustomerTelephone:
    """Buyer phone, in parts; `line` is the whole number.

    Attributes:
        country_code (str | Unset): Country calling code (e.g. `55`).
        area_code (str | Unset): Area code (e.g. `11`).
        number (str | Unset): Local number, digits only.
        line (str | Unset): The whole number with country and area codes (e.g. `5511987654321`) — the only phone that
            reaches the payment provider (boleto, 3DS).
    """

    country_code: str | Unset = UNSET
    area_code: str | Unset = UNSET
    number: str | Unset = UNSET
    line: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        country_code = self.country_code

        area_code = self.area_code

        number = self.number

        line = self.line

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if country_code is not UNSET:
            field_dict["countryCode"] = country_code
        if area_code is not UNSET:
            field_dict["areaCode"] = area_code
        if number is not UNSET:
            field_dict["number"] = number
        if line is not UNSET:
            field_dict["line"] = line

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        country_code = d.pop("countryCode", UNSET)

        area_code = d.pop("areaCode", UNSET)

        number = d.pop("number", UNSET)

        line = d.pop("line", UNSET)

        create_subscription_body_customer_telephone = cls(
            country_code=country_code,
            area_code=area_code,
            number=number,
            line=line,
        )

        create_subscription_body_customer_telephone.additional_properties = d
        return create_subscription_body_customer_telephone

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

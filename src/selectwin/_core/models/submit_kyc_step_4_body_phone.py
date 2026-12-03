from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SubmitKycStep4BodyPhone")


@_attrs_define
class SubmitKycStep4BodyPhone:
    """Support phone — the contact the buyer sees (`cellphone`); recorded as `supportPhone` in the onboarding overview.

    Attributes:
        country_code (str): Country calling code, digits only (e.g. `55`).
        area_code (str): Area code, digits only (e.g. `11`).
        number (str): Number, digits only.
    """

    country_code: str
    area_code: str
    number: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        country_code = self.country_code

        area_code = self.area_code

        number = self.number

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "countryCode": country_code,
                "areaCode": area_code,
                "number": number,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        country_code = d.pop("countryCode")

        area_code = d.pop("areaCode")

        number = d.pop("number")

        submit_kyc_step_4_body_phone = cls(
            country_code=country_code,
            area_code=area_code,
            number=number,
        )

        submit_kyc_step_4_body_phone.additional_properties = d
        return submit_kyc_step_4_body_phone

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

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SubmitKycStep2BodyType0Address")


@_attrs_define
class SubmitKycStep2BodyType0Address:
    """Registered address of the company.

    Attributes:
        postcode (str): Brazilian postal code (CEP), 8 digits — the hyphen is accepted.
        street (str): Street name.
        number (str): Street number.
        district (str): District / neighbourhood.
        complement (str | Unset): Address line 2 (apartment, suite, block…).
        city (str | Unset): City.
        state (str | Unset): State (two-letter code).
        country (str | Unset): Country code (ISO 3166-1).
    """

    postcode: str
    street: str
    number: str
    district: str
    complement: str | Unset = UNSET
    city: str | Unset = UNSET
    state: str | Unset = UNSET
    country: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        postcode = self.postcode

        street = self.street

        number = self.number

        district = self.district

        complement = self.complement

        city = self.city

        state = self.state

        country = self.country

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "postcode": postcode,
                "street": street,
                "number": number,
                "district": district,
            }
        )
        if complement is not UNSET:
            field_dict["complement"] = complement
        if city is not UNSET:
            field_dict["city"] = city
        if state is not UNSET:
            field_dict["state"] = state
        if country is not UNSET:
            field_dict["country"] = country

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        postcode = d.pop("postcode")

        street = d.pop("street")

        number = d.pop("number")

        district = d.pop("district")

        complement = d.pop("complement", UNSET)

        city = d.pop("city", UNSET)

        state = d.pop("state", UNSET)

        country = d.pop("country", UNSET)

        submit_kyc_step_2_body_type_0_address = cls(
            postcode=postcode,
            street=street,
            number=number,
            district=district,
            complement=complement,
            city=city,
            state=state,
            country=country,
        )

        submit_kyc_step_2_body_type_0_address.additional_properties = d
        return submit_kyc_step_2_body_type_0_address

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

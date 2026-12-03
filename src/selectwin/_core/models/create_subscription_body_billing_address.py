from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateSubscriptionBodyBillingAddress")


@_attrs_define
class CreateSubscriptionBodyBillingAddress:
    """Payer address: a saved address (`id`) or inline fields (`postcode`, `street` and `number` at least). Required for
    boleto; stored as a snapshot for the other methods.

        Attributes:
            id (str | Unset): A saved address of the buyer.
            postcode (str | Unset): Brazilian postal code (CEP), 8 digits — the hyphen is accepted.
            street (str | Unset): Street name.
            number (str | Unset): Street number.
            complement (str | Unset): Address line 2 (apartment, suite, block…).
            district (str | Unset): District / neighbourhood.
            city (str | Unset): City.
            state (str | Unset): State (two-letter code, e.g. `SP`).
            country (str | Unset): Country code (ISO 3166-1, e.g. `BR`).
    """

    id: str | Unset = UNSET
    postcode: str | Unset = UNSET
    street: str | Unset = UNSET
    number: str | Unset = UNSET
    complement: str | Unset = UNSET
    district: str | Unset = UNSET
    city: str | Unset = UNSET
    state: str | Unset = UNSET
    country: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        postcode = self.postcode

        street = self.street

        number = self.number

        complement = self.complement

        district = self.district

        city = self.city

        state = self.state

        country = self.country

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if postcode is not UNSET:
            field_dict["postcode"] = postcode
        if street is not UNSET:
            field_dict["street"] = street
        if number is not UNSET:
            field_dict["number"] = number
        if complement is not UNSET:
            field_dict["complement"] = complement
        if district is not UNSET:
            field_dict["district"] = district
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
        id = d.pop("id", UNSET)

        postcode = d.pop("postcode", UNSET)

        street = d.pop("street", UNSET)

        number = d.pop("number", UNSET)

        complement = d.pop("complement", UNSET)

        district = d.pop("district", UNSET)

        city = d.pop("city", UNSET)

        state = d.pop("state", UNSET)

        country = d.pop("country", UNSET)

        create_subscription_body_billing_address = cls(
            id=id,
            postcode=postcode,
            street=street,
            number=number,
            complement=complement,
            district=district,
            city=city,
            state=state,
            country=country,
        )

        create_subscription_body_billing_address.additional_properties = d
        return create_subscription_body_billing_address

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

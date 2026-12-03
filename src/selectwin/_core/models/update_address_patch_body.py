from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_address_patch_body_metadata import (
        UpdateAddressPatchBodyMetadata,
    )


T = TypeVar("T", bound="UpdateAddressPatchBody")


@_attrs_define
class UpdateAddressPatchBody:
    """
    Attributes:
        street (str | Unset): Street name.
        number (str | Unset): Street number.
        complement (str | Unset): Address line 2 (apartment, suite, block…).
        district (str | Unset): District / neighbourhood.
        city (str | Unset): City.
        state (str | Unset): State (two-letter code, e.g. `SP`).
        country (str | Unset): Country code (ISO 3166-1, e.g. `BR`).
        postcode (str | Unset): Brazilian postal code (CEP), 8 digits — the hyphen is accepted.
        latitude (str | Unset): Latitude, decimal degrees as text.
        longitude (str | Unset): Longitude, decimal degrees as text.
        metadata (UpdateAddressPatchBodyMetadata | Unset): Free JSON object — at most 50 keys, keys up to 40 characters,
            each value up to 500 characters (its JSON, when not a string), the whole object up to 8192 bytes as JSON.
        primary (bool | Unset): Make this the primary address of the customer.
    """

    street: str | Unset = UNSET
    number: str | Unset = UNSET
    complement: str | Unset = UNSET
    district: str | Unset = UNSET
    city: str | Unset = UNSET
    state: str | Unset = UNSET
    country: str | Unset = UNSET
    postcode: str | Unset = UNSET
    latitude: str | Unset = UNSET
    longitude: str | Unset = UNSET
    metadata: UpdateAddressPatchBodyMetadata | Unset = UNSET
    primary: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        street = self.street

        number = self.number

        complement = self.complement

        district = self.district

        city = self.city

        state = self.state

        country = self.country

        postcode = self.postcode

        latitude = self.latitude

        longitude = self.longitude

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        primary = self.primary

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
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
        if postcode is not UNSET:
            field_dict["postcode"] = postcode
        if latitude is not UNSET:
            field_dict["latitude"] = latitude
        if longitude is not UNSET:
            field_dict["longitude"] = longitude
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if primary is not UNSET:
            field_dict["primary"] = primary

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_address_patch_body_metadata import (
            UpdateAddressPatchBodyMetadata,
        )

        d = dict(src_dict)
        street = d.pop("street", UNSET)

        number = d.pop("number", UNSET)

        complement = d.pop("complement", UNSET)

        district = d.pop("district", UNSET)

        city = d.pop("city", UNSET)

        state = d.pop("state", UNSET)

        country = d.pop("country", UNSET)

        postcode = d.pop("postcode", UNSET)

        latitude = d.pop("latitude", UNSET)

        longitude = d.pop("longitude", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: UpdateAddressPatchBodyMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = UpdateAddressPatchBodyMetadata.from_dict(_metadata)

        primary = d.pop("primary", UNSET)

        update_address_patch_body = cls(
            street=street,
            number=number,
            complement=complement,
            district=district,
            city=city,
            state=state,
            country=country,
            postcode=postcode,
            latitude=latitude,
            longitude=longitude,
            metadata=metadata,
            primary=primary,
        )

        update_address_patch_body.additional_properties = d
        return update_address_patch_body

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

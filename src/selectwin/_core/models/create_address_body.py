from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_address_body_metadata import CreateAddressBodyMetadata


T = TypeVar("T", bound="CreateAddressBody")


@_attrs_define
class CreateAddressBody:
    """
    Attributes:
        country (str): Country code (ISO 3166-1, e.g. `BR`).
        postcode (str): Brazilian postal code (CEP), 8 digits — the hyphen is accepted.
        customer_id (str): The customer that owns the address.
        street (str | Unset): Street name.
        number (str | Unset): Street number.
        complement (str | Unset): Address line 2 (apartment, suite, block…).
        district (str | Unset): District / neighbourhood.
        city (str | Unset): City.
        state (str | Unset): State (two-letter code, e.g. `SP`).
        latitude (str | Unset): Latitude, decimal degrees as text.
        longitude (str | Unset): Longitude, decimal degrees as text.
        metadata (CreateAddressBodyMetadata | Unset): Free JSON object — at most 50 keys, keys up to 40 characters, each
            value up to 500 characters (its JSON, when not a string), the whole object up to 8192 bytes as JSON.
        primary (bool | Unset): Make this the primary address of the customer.
    """

    country: str
    postcode: str
    customer_id: str
    street: str | Unset = UNSET
    number: str | Unset = UNSET
    complement: str | Unset = UNSET
    district: str | Unset = UNSET
    city: str | Unset = UNSET
    state: str | Unset = UNSET
    latitude: str | Unset = UNSET
    longitude: str | Unset = UNSET
    metadata: CreateAddressBodyMetadata | Unset = UNSET
    primary: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        country = self.country

        postcode = self.postcode

        customer_id = self.customer_id

        street = self.street

        number = self.number

        complement = self.complement

        district = self.district

        city = self.city

        state = self.state

        latitude = self.latitude

        longitude = self.longitude

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        primary = self.primary

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "country": country,
                "postcode": postcode,
                "customerId": customer_id,
            }
        )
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
        from ..models.create_address_body_metadata import CreateAddressBodyMetadata

        d = dict(src_dict)
        country = d.pop("country")

        postcode = d.pop("postcode")

        customer_id = d.pop("customerId")

        street = d.pop("street", UNSET)

        number = d.pop("number", UNSET)

        complement = d.pop("complement", UNSET)

        district = d.pop("district", UNSET)

        city = d.pop("city", UNSET)

        state = d.pop("state", UNSET)

        latitude = d.pop("latitude", UNSET)

        longitude = d.pop("longitude", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: CreateAddressBodyMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = CreateAddressBodyMetadata.from_dict(_metadata)

        primary = d.pop("primary", UNSET)

        create_address_body = cls(
            country=country,
            postcode=postcode,
            customer_id=customer_id,
            street=street,
            number=number,
            complement=complement,
            district=district,
            city=city,
            state=state,
            latitude=latitude,
            longitude=longitude,
            metadata=metadata,
            primary=primary,
        )

        create_address_body.additional_properties = d
        return create_address_body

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

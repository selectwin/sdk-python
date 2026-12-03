from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateTransactionBodyGeolocation")


@_attrs_define
class CreateTransactionBodyGeolocation:
    """Device and location signals of the buyer, for the fraud analysis. All optional: the request headers are used when
    omitted.

        Attributes:
            ip_address (str | Unset): IP address of the buyer.
            latitude (float | Unset): Latitude of the buyer.
            longitude (float | Unset): Longitude of the buyer.
            device_fingerprint (str | Unset): Device fingerprint collected by your front end.
            user_agent (str | Unset): `User-Agent` of the buyer browser.
            accept_language (str | Unset): `Accept-Language` of the buyer browser.
    """

    ip_address: str | Unset = UNSET
    latitude: float | Unset = UNSET
    longitude: float | Unset = UNSET
    device_fingerprint: str | Unset = UNSET
    user_agent: str | Unset = UNSET
    accept_language: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ip_address = self.ip_address

        latitude = self.latitude

        longitude = self.longitude

        device_fingerprint = self.device_fingerprint

        user_agent = self.user_agent

        accept_language = self.accept_language

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if ip_address is not UNSET:
            field_dict["ipAddress"] = ip_address
        if latitude is not UNSET:
            field_dict["latitude"] = latitude
        if longitude is not UNSET:
            field_dict["longitude"] = longitude
        if device_fingerprint is not UNSET:
            field_dict["deviceFingerprint"] = device_fingerprint
        if user_agent is not UNSET:
            field_dict["userAgent"] = user_agent
        if accept_language is not UNSET:
            field_dict["acceptLanguage"] = accept_language

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ip_address = d.pop("ipAddress", UNSET)

        latitude = d.pop("latitude", UNSET)

        longitude = d.pop("longitude", UNSET)

        device_fingerprint = d.pop("deviceFingerprint", UNSET)

        user_agent = d.pop("userAgent", UNSET)

        accept_language = d.pop("acceptLanguage", UNSET)

        create_transaction_body_geolocation = cls(
            ip_address=ip_address,
            latitude=latitude,
            longitude=longitude,
            device_fingerprint=device_fingerprint,
            user_agent=user_agent,
            accept_language=accept_language,
        )

        create_transaction_body_geolocation.additional_properties = d
        return create_transaction_body_geolocation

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

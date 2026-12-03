from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.submit_kyc_step_4_body_phone import SubmitKycStep4BodyPhone


T = TypeVar("T", bound="SubmitKycStep4Body")


@_attrs_define
class SubmitKycStep4Body:
    """
    Attributes:
        soft_descriptor (str): What appears on the buyer card statement (up to 13 characters).
        email (str): E-mail address (normalized to lowercase).
        phone (SubmitKycStep4BodyPhone): Support phone — the contact the buyer sees (`cellphone`); recorded as
            `supportPhone` in the onboarding overview.
    """

    soft_descriptor: str
    email: str
    phone: SubmitKycStep4BodyPhone
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        soft_descriptor = self.soft_descriptor

        email = self.email

        phone = self.phone.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "softDescriptor": soft_descriptor,
                "email": email,
                "phone": phone,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.submit_kyc_step_4_body_phone import SubmitKycStep4BodyPhone

        d = dict(src_dict)
        soft_descriptor = d.pop("softDescriptor")

        email = d.pop("email")

        phone = SubmitKycStep4BodyPhone.from_dict(d.pop("phone"))

        submit_kyc_step_4_body = cls(
            soft_descriptor=soft_descriptor,
            email=email,
            phone=phone,
        )

        submit_kyc_step_4_body.additional_properties = d
        return submit_kyc_step_4_body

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

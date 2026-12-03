from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SubmitKycStep6Body")


@_attrs_define
class SubmitKycStep6Body:
    """
    Attributes:
        category (str): Business category.
        description (str): What the company sells.
        referrer (str | Unset): How the company heard of the platform.
        invite_code (str | Unset): Referral code, if any.
        website (str | Unset): Absolute http:// or https:// URL.
        monthly_billing_estimate (int | Unset): Expected monthly sales volume, in cents (minimum 5000). Omitted ⇒ the
            monthly revenue declared in step 1 (`revenue`).
    """

    category: str
    description: str
    referrer: str | Unset = UNSET
    invite_code: str | Unset = UNSET
    website: str | Unset = UNSET
    monthly_billing_estimate: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        category = self.category

        description = self.description

        referrer = self.referrer

        invite_code = self.invite_code

        website = self.website

        monthly_billing_estimate = self.monthly_billing_estimate

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "category": category,
                "description": description,
            }
        )
        if referrer is not UNSET:
            field_dict["referrer"] = referrer
        if invite_code is not UNSET:
            field_dict["inviteCode"] = invite_code
        if website is not UNSET:
            field_dict["website"] = website
        if monthly_billing_estimate is not UNSET:
            field_dict["monthlyBillingEstimate"] = monthly_billing_estimate

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        category = d.pop("category")

        description = d.pop("description")

        referrer = d.pop("referrer", UNSET)

        invite_code = d.pop("inviteCode", UNSET)

        website = d.pop("website", UNSET)

        monthly_billing_estimate = d.pop("monthlyBillingEstimate", UNSET)

        submit_kyc_step_6_body = cls(
            category=category,
            description=description,
            referrer=referrer,
            invite_code=invite_code,
            website=website,
            monthly_billing_estimate=monthly_billing_estimate,
        )

        submit_kyc_step_6_body.additional_properties = d
        return submit_kyc_step_6_body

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

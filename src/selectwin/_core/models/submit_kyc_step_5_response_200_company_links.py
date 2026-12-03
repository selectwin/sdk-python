from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="SubmitKycStep5Response200CompanyLinks")


@_attrs_define
class SubmitKycStep5Response200CompanyLinks:
    """Links to this company and its onboarding.

    Attributes:
        self_ (str): URL of this company.
        onboarding (str): URL of the onboarding view.
    """

    self_: str
    onboarding: str

    def to_dict(self) -> dict[str, Any]:
        self_ = self.self_

        onboarding = self.onboarding

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "self": self_,
                "onboarding": onboarding,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        self_ = d.pop("self")

        onboarding = d.pop("onboarding")

        submit_kyc_step_5_response_200_company_links = cls(
            self_=self_,
            onboarding=onboarding,
        )

        return submit_kyc_step_5_response_200_company_links

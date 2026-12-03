from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="ViewKycOnboardingResponse200StatusReasonType0")


@_attrs_define
class ViewKycOnboardingResponse200StatusReasonType0:
    """
    Attributes:
        code (str): The reason code (e.g. `chargebacksAboveLimit`).
        text (str): The reason, written for the seller.
    """

    code: str
    text: str

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        text = self.text

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "code": code,
                "text": text,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = d.pop("code")

        text = d.pop("text")

        view_kyc_onboarding_response_200_status_reason_type_0 = cls(
            code=code,
            text=text,
        )

        return view_kyc_onboarding_response_200_status_reason_type_0

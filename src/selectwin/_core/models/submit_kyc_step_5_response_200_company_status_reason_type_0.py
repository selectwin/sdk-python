from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="SubmitKycStep5Response200CompanyStatusReasonType0")


@_attrs_define
class SubmitKycStep5Response200CompanyStatusReasonType0:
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

        submit_kyc_step_5_response_200_company_status_reason_type_0 = cls(
            code=code,
            text=text,
        )

        return submit_kyc_step_5_response_200_company_status_reason_type_0

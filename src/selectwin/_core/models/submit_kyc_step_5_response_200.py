from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.submit_kyc_step_5_response_200_company import (
        SubmitKycStep5Response200Company,
    )
    from ..models.submit_kyc_step_5_response_200_wallet import (
        SubmitKycStep5Response200Wallet,
    )


T = TypeVar("T", bound="SubmitKycStep5Response200")


@_attrs_define
class SubmitKycStep5Response200:
    """
    Attributes:
        company (SubmitKycStep5Response200Company): The company after the step.
        wallet (SubmitKycStep5Response200Wallet): The bank account registered as the withdrawal destination.
    """

    company: SubmitKycStep5Response200Company
    wallet: SubmitKycStep5Response200Wallet

    def to_dict(self) -> dict[str, Any]:
        company = self.company.to_dict()

        wallet = self.wallet.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "company": company,
                "wallet": wallet,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.submit_kyc_step_5_response_200_company import (
            SubmitKycStep5Response200Company,
        )
        from ..models.submit_kyc_step_5_response_200_wallet import (
            SubmitKycStep5Response200Wallet,
        )

        d = dict(src_dict)
        company = SubmitKycStep5Response200Company.from_dict(d.pop("company"))

        wallet = SubmitKycStep5Response200Wallet.from_dict(d.pop("wallet"))

        submit_kyc_step_5_response_200 = cls(
            company=company,
            wallet=wallet,
        )

        return submit_kyc_step_5_response_200

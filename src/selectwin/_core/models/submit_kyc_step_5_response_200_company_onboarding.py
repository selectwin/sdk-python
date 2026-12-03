from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.submit_kyc_step_5_response_200_company_onboarding_checklist import (
        SubmitKycStep5Response200CompanyOnboardingChecklist,
    )
    from ..models.submit_kyc_step_5_response_200_company_onboarding_overview import (
        SubmitKycStep5Response200CompanyOnboardingOverview,
    )


T = TypeVar("T", bound="SubmitKycStep5Response200CompanyOnboarding")


@_attrs_define
class SubmitKycStep5Response200CompanyOnboarding:
    """Progress of the onboarding.

    Attributes:
        onboarding_id (None | str):
        current_step (str): The step the onboarding is at (`1` to `6`).
        is_completed (bool): Whether every step was completed.
        completed_at (None | str): When the onboarding was completed (ISO 8601); `null` until then.
        invite_code (None | str): The referral code sent in step 6; `null` when none. (The invite code redeemed in step
            1, which releases the CPF, is not here.)
        referral_source (None | str): How the company heard of the platform; `null` when not informed.
        overview (SubmitKycStep5Response200CompanyOnboardingOverview): What each step recorded (sensitive fields
            masked).
        checklist (SubmitKycStep5Response200CompanyOnboardingChecklist): Which steps were completed
            (`checkListStep1Complete`…`checkListStep6Complete`).
    """

    onboarding_id: None | str
    current_step: str
    is_completed: bool
    completed_at: None | str
    invite_code: None | str
    referral_source: None | str
    overview: SubmitKycStep5Response200CompanyOnboardingOverview
    checklist: SubmitKycStep5Response200CompanyOnboardingChecklist

    def to_dict(self) -> dict[str, Any]:
        onboarding_id: None | str
        onboarding_id = self.onboarding_id

        current_step = self.current_step

        is_completed = self.is_completed

        completed_at: None | str
        completed_at = self.completed_at

        invite_code: None | str
        invite_code = self.invite_code

        referral_source: None | str
        referral_source = self.referral_source

        overview = self.overview.to_dict()

        checklist = self.checklist.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "onboardingId": onboarding_id,
                "currentStep": current_step,
                "isCompleted": is_completed,
                "completedAt": completed_at,
                "inviteCode": invite_code,
                "referralSource": referral_source,
                "overview": overview,
                "checklist": checklist,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.submit_kyc_step_5_response_200_company_onboarding_checklist import (
            SubmitKycStep5Response200CompanyOnboardingChecklist,
        )
        from ..models.submit_kyc_step_5_response_200_company_onboarding_overview import (
            SubmitKycStep5Response200CompanyOnboardingOverview,
        )

        d = dict(src_dict)

        def _parse_onboarding_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        onboarding_id = _parse_onboarding_id(d.pop("onboardingId"))

        current_step = d.pop("currentStep")

        is_completed = d.pop("isCompleted")

        def _parse_completed_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        completed_at = _parse_completed_at(d.pop("completedAt"))

        def _parse_invite_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        invite_code = _parse_invite_code(d.pop("inviteCode"))

        def _parse_referral_source(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        referral_source = _parse_referral_source(d.pop("referralSource"))

        overview = SubmitKycStep5Response200CompanyOnboardingOverview.from_dict(
            d.pop("overview")
        )

        checklist = SubmitKycStep5Response200CompanyOnboardingChecklist.from_dict(
            d.pop("checklist")
        )

        submit_kyc_step_5_response_200_company_onboarding = cls(
            onboarding_id=onboarding_id,
            current_step=current_step,
            is_completed=is_completed,
            completed_at=completed_at,
            invite_code=invite_code,
            referral_source=referral_source,
            overview=overview,
            checklist=checklist,
        )

        return submit_kyc_step_5_response_200_company_onboarding

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="GetSubAccountOnboardingResponse200Onboarding")


@_attrs_define
class GetSubAccountOnboardingResponse200Onboarding:
    """Progress of the registration steps.

    Attributes:
        current_step (str): The step the registration is at.
        is_completed (bool): Whether every step was submitted.
        completed_at (None | str): When the last step was submitted; `null` until then.
    """

    current_step: str
    is_completed: bool
    completed_at: None | str

    def to_dict(self) -> dict[str, Any]:
        current_step = self.current_step

        is_completed = self.is_completed

        completed_at: None | str
        completed_at = self.completed_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "currentStep": current_step,
                "isCompleted": is_completed,
                "completedAt": completed_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        current_step = d.pop("currentStep")

        is_completed = d.pop("isCompleted")

        def _parse_completed_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        completed_at = _parse_completed_at(d.pop("completedAt"))

        get_sub_account_onboarding_response_200_onboarding = cls(
            current_step=current_step,
            is_completed=is_completed,
            completed_at=completed_at,
        )

        return get_sub_account_onboarding_response_200_onboarding

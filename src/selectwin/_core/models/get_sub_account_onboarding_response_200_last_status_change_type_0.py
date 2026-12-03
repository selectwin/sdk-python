from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.get_sub_account_onboarding_response_200_last_status_change_type_0_by import (
    GetSubAccountOnboardingResponse200LastStatusChangeType0By,
)

T = TypeVar("T", bound="GetSubAccountOnboardingResponse200LastStatusChangeType0")


@_attrs_define
class GetSubAccountOnboardingResponse200LastStatusChangeType0:
    """
    Attributes:
        from_ (None | str): The previous status.
        to (None | str): The new status.
        by (GetSubAccountOnboardingResponse200LastStatusChangeType0By): Who changed it: `staff` (Selectwin), `provider`,
            `seller`, `platform` (you) or `system`.
        at (str): When.
    """

    from_: None | str
    to: None | str
    by: GetSubAccountOnboardingResponse200LastStatusChangeType0By
    at: str

    def to_dict(self) -> dict[str, Any]:
        from_: None | str
        from_ = self.from_

        to: None | str
        to = self.to

        by = self.by.value

        at = self.at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "from": from_,
                "to": to,
                "by": by,
                "at": at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_from_(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        from_ = _parse_from_(d.pop("from"))

        def _parse_to(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        to = _parse_to(d.pop("to"))

        by = GetSubAccountOnboardingResponse200LastStatusChangeType0By(d.pop("by"))

        at = d.pop("at")

        get_sub_account_onboarding_response_200_last_status_change_type_0 = cls(
            from_=from_,
            to=to,
            by=by,
            at=at,
        )

        return get_sub_account_onboarding_response_200_last_status_change_type_0

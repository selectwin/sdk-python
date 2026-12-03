from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.resume_subscription_response_200_pause_type_0_paused_by_type_0 import (
    ResumeSubscriptionResponse200PauseType0PausedByType0,
)
from ..models.resume_subscription_response_200_pause_type_0_reason_code_type_0 import (
    ResumeSubscriptionResponse200PauseType0ReasonCodeType0,
)

T = TypeVar("T", bound="ResumeSubscriptionResponse200PauseType0")


@_attrs_define
class ResumeSubscriptionResponse200PauseType0:
    """
    Attributes:
        paused_by (None | ResumeSubscriptionResponse200PauseType0PausedByType0): Who paused it: `seller` (API or
            dashboard), `customer` (portal) or `platform` (Selectwin); `null` on an old pause.
        reason_code (None | ResumeSubscriptionResponse200PauseType0ReasonCodeType0): Why Selectwin paused it:
            `productTakenDown` (a line item is a product Selectwin took off sale; nothing was charged); `null` on a pause by
            the seller or the customer.
    """

    paused_by: None | ResumeSubscriptionResponse200PauseType0PausedByType0
    reason_code: None | ResumeSubscriptionResponse200PauseType0ReasonCodeType0

    def to_dict(self) -> dict[str, Any]:
        paused_by: None | str
        if isinstance(
            self.paused_by, ResumeSubscriptionResponse200PauseType0PausedByType0
        ):
            paused_by = self.paused_by.value
        else:
            paused_by = self.paused_by

        reason_code: None | str
        if isinstance(
            self.reason_code, ResumeSubscriptionResponse200PauseType0ReasonCodeType0
        ):
            reason_code = self.reason_code.value
        else:
            reason_code = self.reason_code

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "pausedBy": paused_by,
                "reasonCode": reason_code,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_paused_by(
            data: object,
        ) -> None | ResumeSubscriptionResponse200PauseType0PausedByType0:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                paused_by_type_0 = ResumeSubscriptionResponse200PauseType0PausedByType0(
                    data
                )

                return paused_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None | ResumeSubscriptionResponse200PauseType0PausedByType0, data
            )

        paused_by = _parse_paused_by(d.pop("pausedBy"))

        def _parse_reason_code(
            data: object,
        ) -> None | ResumeSubscriptionResponse200PauseType0ReasonCodeType0:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reason_code_type_0 = (
                    ResumeSubscriptionResponse200PauseType0ReasonCodeType0(data)
                )

                return reason_code_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None | ResumeSubscriptionResponse200PauseType0ReasonCodeType0, data
            )

        reason_code = _parse_reason_code(d.pop("reasonCode"))

        resume_subscription_response_200_pause_type_0 = cls(
            paused_by=paused_by,
            reason_code=reason_code,
        )

        return resume_subscription_response_200_pause_type_0

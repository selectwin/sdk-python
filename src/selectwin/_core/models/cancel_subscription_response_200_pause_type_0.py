from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.cancel_subscription_response_200_pause_type_0_paused_by_type_0 import (
    CancelSubscriptionResponse200PauseType0PausedByType0,
)
from ..models.cancel_subscription_response_200_pause_type_0_reason_code_type_0 import (
    CancelSubscriptionResponse200PauseType0ReasonCodeType0,
)

T = TypeVar("T", bound="CancelSubscriptionResponse200PauseType0")


@_attrs_define
class CancelSubscriptionResponse200PauseType0:
    """
    Attributes:
        paused_by (CancelSubscriptionResponse200PauseType0PausedByType0 | None): Who paused it: `seller` (API or
            dashboard), `customer` (portal) or `platform` (Selectwin); `null` on an old pause.
        reason_code (CancelSubscriptionResponse200PauseType0ReasonCodeType0 | None): Why Selectwin paused it:
            `productTakenDown` (a line item is a product Selectwin took off sale; nothing was charged); `null` on a pause by
            the seller or the customer.
    """

    paused_by: CancelSubscriptionResponse200PauseType0PausedByType0 | None
    reason_code: CancelSubscriptionResponse200PauseType0ReasonCodeType0 | None

    def to_dict(self) -> dict[str, Any]:
        paused_by: None | str
        if isinstance(
            self.paused_by, CancelSubscriptionResponse200PauseType0PausedByType0
        ):
            paused_by = self.paused_by.value
        else:
            paused_by = self.paused_by

        reason_code: None | str
        if isinstance(
            self.reason_code, CancelSubscriptionResponse200PauseType0ReasonCodeType0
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
        ) -> CancelSubscriptionResponse200PauseType0PausedByType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                paused_by_type_0 = CancelSubscriptionResponse200PauseType0PausedByType0(
                    data
                )

                return paused_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                CancelSubscriptionResponse200PauseType0PausedByType0 | None, data
            )

        paused_by = _parse_paused_by(d.pop("pausedBy"))

        def _parse_reason_code(
            data: object,
        ) -> CancelSubscriptionResponse200PauseType0ReasonCodeType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reason_code_type_0 = (
                    CancelSubscriptionResponse200PauseType0ReasonCodeType0(data)
                )

                return reason_code_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                CancelSubscriptionResponse200PauseType0ReasonCodeType0 | None, data
            )

        reason_code = _parse_reason_code(d.pop("reasonCode"))

        cancel_subscription_response_200_pause_type_0 = cls(
            paused_by=paused_by,
            reason_code=reason_code,
        )

        return cancel_subscription_response_200_pause_type_0

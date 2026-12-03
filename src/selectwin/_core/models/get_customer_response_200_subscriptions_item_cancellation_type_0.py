from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.get_customer_response_200_subscriptions_item_cancellation_type_0_canceled_by_type_0 import (
    GetCustomerResponse200SubscriptionsItemCancellationType0CanceledByType0,
)
from ..models.get_customer_response_200_subscriptions_item_cancellation_type_0_reason_code_type_0 import (
    GetCustomerResponse200SubscriptionsItemCancellationType0ReasonCodeType0,
)

T = TypeVar("T", bound="GetCustomerResponse200SubscriptionsItemCancellationType0")


@_attrs_define
class GetCustomerResponse200SubscriptionsItemCancellationType0:
    """
    Attributes:
        reason_code (GetCustomerResponse200SubscriptionsItemCancellationType0ReasonCodeType0 | None): The reason from
            the list; `null` on old cancellations and on the platform's own.
        reason (None | str): The free text written by whoever canceled.
        canceled_by (GetCustomerResponse200SubscriptionsItemCancellationType0CanceledByType0 | None): `seller` (API or
            dashboard), `customer` (portal) or `platform` (dunning, chargeback, refund).
    """

    reason_code: (
        GetCustomerResponse200SubscriptionsItemCancellationType0ReasonCodeType0 | None
    )
    reason: None | str
    canceled_by: (
        GetCustomerResponse200SubscriptionsItemCancellationType0CanceledByType0 | None
    )

    def to_dict(self) -> dict[str, Any]:
        reason_code: None | str
        if isinstance(
            self.reason_code,
            GetCustomerResponse200SubscriptionsItemCancellationType0ReasonCodeType0,
        ):
            reason_code = self.reason_code.value
        else:
            reason_code = self.reason_code

        reason: None | str
        reason = self.reason

        canceled_by: None | str
        if isinstance(
            self.canceled_by,
            GetCustomerResponse200SubscriptionsItemCancellationType0CanceledByType0,
        ):
            canceled_by = self.canceled_by.value
        else:
            canceled_by = self.canceled_by

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "reasonCode": reason_code,
                "reason": reason,
                "canceledBy": canceled_by,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_reason_code(
            data: object,
        ) -> (
            GetCustomerResponse200SubscriptionsItemCancellationType0ReasonCodeType0
            | None
        ):
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reason_code_type_0 = GetCustomerResponse200SubscriptionsItemCancellationType0ReasonCodeType0(
                    data
                )

                return reason_code_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetCustomerResponse200SubscriptionsItemCancellationType0ReasonCodeType0
                | None,
                data,
            )

        reason_code = _parse_reason_code(d.pop("reasonCode"))

        def _parse_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reason = _parse_reason(d.pop("reason"))

        def _parse_canceled_by(
            data: object,
        ) -> (
            GetCustomerResponse200SubscriptionsItemCancellationType0CanceledByType0
            | None
        ):
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                canceled_by_type_0 = GetCustomerResponse200SubscriptionsItemCancellationType0CanceledByType0(
                    data
                )

                return canceled_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetCustomerResponse200SubscriptionsItemCancellationType0CanceledByType0
                | None,
                data,
            )

        canceled_by = _parse_canceled_by(d.pop("canceledBy"))

        get_customer_response_200_subscriptions_item_cancellation_type_0 = cls(
            reason_code=reason_code,
            reason=reason,
            canceled_by=canceled_by,
        )

        return get_customer_response_200_subscriptions_item_cancellation_type_0

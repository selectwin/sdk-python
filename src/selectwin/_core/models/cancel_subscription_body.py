from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.cancel_subscription_body_reason_code import (
    CancelSubscriptionBodyReasonCode,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CancelSubscriptionBody")


@_attrs_define
class CancelSubscriptionBody:
    """
    Attributes:
        reason_code (CancelSubscriptionBodyReasonCode | Unset): Why, from the list: `price`, `not_using`,
            `technical_issue`, `switched_provider` or `other`.
        reason (str | Unset): Why, in your words (optional complement).
        immediately (bool | Unset): `true` cancels now; `false` (default) at the end of the current period.
    """

    reason_code: CancelSubscriptionBodyReasonCode | Unset = UNSET
    reason: str | Unset = UNSET
    immediately: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        reason_code: str | Unset = UNSET
        if not isinstance(self.reason_code, Unset):
            reason_code = self.reason_code.value

        reason = self.reason

        immediately = self.immediately

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if reason_code is not UNSET:
            field_dict["reasonCode"] = reason_code
        if reason is not UNSET:
            field_dict["reason"] = reason
        if immediately is not UNSET:
            field_dict["immediately"] = immediately

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _reason_code = d.pop("reasonCode", UNSET)
        reason_code: CancelSubscriptionBodyReasonCode | Unset
        if isinstance(_reason_code, Unset):
            reason_code = UNSET
        else:
            reason_code = CancelSubscriptionBodyReasonCode(_reason_code)

        reason = d.pop("reason", UNSET)

        immediately = d.pop("immediately", UNSET)

        cancel_subscription_body = cls(
            reason_code=reason_code,
            reason=reason,
            immediately=immediately,
        )

        cancel_subscription_body.additional_properties = d
        return cancel_subscription_body

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties

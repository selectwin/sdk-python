from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.validate_kyc_invite_code_response_200_reason_type_0 import (
    ValidateKycInviteCodeResponse200ReasonType0,
)
from ..models.validate_kyc_invite_code_response_200_unlocks_item import (
    ValidateKycInviteCodeResponse200UnlocksItem,
)

T = TypeVar("T", bound="ValidateKycInviteCodeResponse200")


@_attrs_define
class ValidateKycInviteCodeResponse200:
    """
    Attributes:
        valid (bool): Whether the code unlocks the requested document type.
        reason (None | ValidateKycInviteCodeResponse200ReasonType0): Always `null`: the response does not say why a code
            does not apply. Kept for older clients.
        unlocks (list[ValidateKycInviteCodeResponse200UnlocksItem]): Document types the invite unlocks (`[]` when it
            does not apply).
        label (None | str): Always `null`. Kept for older clients.
        expires_at (None | str): When the invite expires (ISO 8601); `null` when it does not expire, or does not apply.
        remaining_redemptions (int | None): Always `null`. Kept for older clients.
    """

    valid: bool
    reason: None | ValidateKycInviteCodeResponse200ReasonType0
    unlocks: list[ValidateKycInviteCodeResponse200UnlocksItem]
    label: None | str
    expires_at: None | str
    remaining_redemptions: int | None

    def to_dict(self) -> dict[str, Any]:
        valid = self.valid

        reason: None | str
        if isinstance(self.reason, ValidateKycInviteCodeResponse200ReasonType0):
            reason = self.reason.value
        else:
            reason = self.reason

        unlocks = []
        for unlocks_item_data in self.unlocks:
            unlocks_item = unlocks_item_data.value
            unlocks.append(unlocks_item)

        label: None | str
        label = self.label

        expires_at: None | str
        expires_at = self.expires_at

        remaining_redemptions: int | None
        remaining_redemptions = self.remaining_redemptions

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "valid": valid,
                "reason": reason,
                "unlocks": unlocks,
                "label": label,
                "expiresAt": expires_at,
                "remainingRedemptions": remaining_redemptions,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        valid = d.pop("valid")

        def _parse_reason(
            data: object,
        ) -> None | ValidateKycInviteCodeResponse200ReasonType0:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reason_type_0 = ValidateKycInviteCodeResponse200ReasonType0(data)

                return reason_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ValidateKycInviteCodeResponse200ReasonType0, data)

        reason = _parse_reason(d.pop("reason"))

        unlocks = []
        _unlocks = d.pop("unlocks")
        for unlocks_item_data in _unlocks:
            unlocks_item = ValidateKycInviteCodeResponse200UnlocksItem(
                unlocks_item_data
            )

            unlocks.append(unlocks_item)

        def _parse_label(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        label = _parse_label(d.pop("label"))

        def _parse_expires_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        expires_at = _parse_expires_at(d.pop("expiresAt"))

        def _parse_remaining_redemptions(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        remaining_redemptions = _parse_remaining_redemptions(
            d.pop("remainingRedemptions")
        )

        validate_kyc_invite_code_response_200 = cls(
            valid=valid,
            reason=reason,
            unlocks=unlocks,
            label=label,
            expires_at=expires_at,
            remaining_redemptions=remaining_redemptions,
        )

        return validate_kyc_invite_code_response_200

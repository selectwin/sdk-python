from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.get_marketplace_status_response_200_approval_status_type_0 import (
    GetMarketplaceStatusResponse200ApprovalStatusType0,
)

T = TypeVar("T", bound="GetMarketplaceStatusResponse200")


@_attrs_define
class GetMarketplaceStatusResponse200:
    """
    Attributes:
        enabled (bool): Whether the marketplace function is enabled on your account.
        sub_account_count (int): How many sub-accounts you have.
        sub_account_limit (int): How many sub-accounts you may have.
        is_sub_account (bool): `true` when your account is itself a sub-account of a platform.
        approval_status (GetMarketplaceStatusResponse200ApprovalStatusType0 | None): The compliance approval of your
            platform: creating sub-accounts needs `approved`; `null` while the marketplace was never enabled.
    """

    enabled: bool
    sub_account_count: int
    sub_account_limit: int
    is_sub_account: bool
    approval_status: GetMarketplaceStatusResponse200ApprovalStatusType0 | None

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        sub_account_count = self.sub_account_count

        sub_account_limit = self.sub_account_limit

        is_sub_account = self.is_sub_account

        approval_status: None | str
        if isinstance(
            self.approval_status, GetMarketplaceStatusResponse200ApprovalStatusType0
        ):
            approval_status = self.approval_status.value
        else:
            approval_status = self.approval_status

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "enabled": enabled,
                "subAccountCount": sub_account_count,
                "subAccountLimit": sub_account_limit,
                "isSubAccount": is_sub_account,
                "approvalStatus": approval_status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled = d.pop("enabled")

        sub_account_count = d.pop("subAccountCount")

        sub_account_limit = d.pop("subAccountLimit")

        is_sub_account = d.pop("isSubAccount")

        def _parse_approval_status(
            data: object,
        ) -> GetMarketplaceStatusResponse200ApprovalStatusType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                approval_status_type_0 = (
                    GetMarketplaceStatusResponse200ApprovalStatusType0(data)
                )

                return approval_status_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetMarketplaceStatusResponse200ApprovalStatusType0 | None, data)

        approval_status = _parse_approval_status(d.pop("approvalStatus"))

        get_marketplace_status_response_200 = cls(
            enabled=enabled,
            sub_account_count=sub_account_count,
            sub_account_limit=sub_account_limit,
            is_sub_account=is_sub_account,
            approval_status=approval_status,
        )

        return get_marketplace_status_response_200

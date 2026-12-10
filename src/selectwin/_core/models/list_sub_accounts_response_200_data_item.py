from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.list_sub_accounts_response_200_data_item_environment import (
    ListSubAccountsResponse200DataItemEnvironment,
)

if TYPE_CHECKING:
    from ..models.list_sub_accounts_response_200_data_item_platform_fee_type_0 import (
        ListSubAccountsResponse200DataItemPlatformFeeType0,
    )


T = TypeVar("T", bound="ListSubAccountsResponse200DataItem")


@_attrs_define
class ListSubAccountsResponse200DataItem:
    """
    Attributes:
        id (str): Public identifier (bus_…)
        name (str): Name of the seller.
        status (None | str): Registration status: `pending`, `analyzing`, `awaiting-documents`, `active`, `disabled`…
        platform_fee (ListSubAccountsResponse200DataItemPlatformFeeType0 | None): The platform fee on the sales of the
            sub-account; `null` when none (or when a fee plan applies).
        plan_id (None | str): The fee plan assigned; `null` when the sub-account uses `platformFee` or none.
        created_at (str): When the resource was created (ISO 8601, UTC).
        kyc_submitted_at (None | str): When the sub-account finished its registration and the review started; `null`
            while it has not submitted yet.
        approved_at (None | str): When the registration was approved; `null` when never.
        volume_30_d_cents (int | None): Approved sales of the sub-account in the last 30 days, in cents (production
            only); `null` when it could not be read.
        environment (ListSubAccountsResponse200DataItemEnvironment): Where the sub-account exists: `live` is a real
            account; `sandbox` is a test sub-account, created with a sandbox key, that exists only in the sandbox (its
            registration review is simulated and it never operates in production).
    """

    id: str
    name: str
    status: None | str
    platform_fee: ListSubAccountsResponse200DataItemPlatformFeeType0 | None
    plan_id: None | str
    created_at: str
    kyc_submitted_at: None | str
    approved_at: None | str
    volume_30_d_cents: int | None
    environment: ListSubAccountsResponse200DataItemEnvironment

    def to_dict(self) -> dict[str, Any]:
        from ..models.list_sub_accounts_response_200_data_item_platform_fee_type_0 import (
            ListSubAccountsResponse200DataItemPlatformFeeType0,
        )

        id = self.id

        name = self.name

        status: None | str
        status = self.status

        platform_fee: dict[str, Any] | None
        if isinstance(
            self.platform_fee, ListSubAccountsResponse200DataItemPlatformFeeType0
        ):
            platform_fee = self.platform_fee.to_dict()
        else:
            platform_fee = self.platform_fee

        plan_id: None | str
        plan_id = self.plan_id

        created_at = self.created_at

        kyc_submitted_at: None | str
        kyc_submitted_at = self.kyc_submitted_at

        approved_at: None | str
        approved_at = self.approved_at

        volume_30_d_cents: int | None
        volume_30_d_cents = self.volume_30_d_cents

        environment = self.environment.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "status": status,
                "platformFee": platform_fee,
                "planId": plan_id,
                "createdAt": created_at,
                "kycSubmittedAt": kyc_submitted_at,
                "approvedAt": approved_at,
                "volume30dCents": volume_30_d_cents,
                "environment": environment,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_sub_accounts_response_200_data_item_platform_fee_type_0 import (
            ListSubAccountsResponse200DataItemPlatformFeeType0,
        )

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        def _parse_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status = _parse_status(d.pop("status"))

        def _parse_platform_fee(
            data: object,
        ) -> ListSubAccountsResponse200DataItemPlatformFeeType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                platform_fee_type_0 = (
                    ListSubAccountsResponse200DataItemPlatformFeeType0.from_dict(data)
                )

                return platform_fee_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ListSubAccountsResponse200DataItemPlatformFeeType0 | None, data)

        platform_fee = _parse_platform_fee(d.pop("platformFee"))

        def _parse_plan_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        plan_id = _parse_plan_id(d.pop("planId"))

        created_at = d.pop("createdAt")

        def _parse_kyc_submitted_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        kyc_submitted_at = _parse_kyc_submitted_at(d.pop("kycSubmittedAt"))

        def _parse_approved_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        approved_at = _parse_approved_at(d.pop("approvedAt"))

        def _parse_volume_30_d_cents(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        volume_30_d_cents = _parse_volume_30_d_cents(d.pop("volume30dCents"))

        environment = ListSubAccountsResponse200DataItemEnvironment(
            d.pop("environment")
        )

        list_sub_accounts_response_200_data_item = cls(
            id=id,
            name=name,
            status=status,
            platform_fee=platform_fee,
            plan_id=plan_id,
            created_at=created_at,
            kyc_submitted_at=kyc_submitted_at,
            approved_at=approved_at,
            volume_30_d_cents=volume_30_d_cents,
            environment=environment,
        )

        return list_sub_accounts_response_200_data_item

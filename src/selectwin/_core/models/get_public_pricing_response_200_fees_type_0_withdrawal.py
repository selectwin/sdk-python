from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="GetPublicPricingResponse200FeesType0Withdrawal")


@_attrs_define
class GetPublicPricingResponse200FeesType0Withdrawal:
    """The withdrawal terms as a withdrawal applies them: the same block as `withdrawal` in the account's `GET
    /v1/companies/fees`.

        Attributes:
            enabled (bool): The account may withdraw its balance.
            min_amount (int): The smallest withdrawal, in cents.
            fee (int): The fee per withdrawal, in cents; `0` = free.
    """

    enabled: bool
    min_amount: int
    fee: int

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        min_amount = self.min_amount

        fee = self.fee

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "enabled": enabled,
                "minAmount": min_amount,
                "fee": fee,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled = d.pop("enabled")

        min_amount = d.pop("minAmount")

        fee = d.pop("fee")

        get_public_pricing_response_200_fees_type_0_withdrawal = cls(
            enabled=enabled,
            min_amount=min_amount,
            fee=fee,
        )

        return get_public_pricing_response_200_fees_type_0_withdrawal

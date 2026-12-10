from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="GetPublicPricingResponse200UsageDomains")


@_attrs_define
class GetPublicPricingResponse200UsageDomains:
    """Custom domains for the checkout and the members area.

    Attributes:
        included_checkout (int): Custom checkout domains with no monthly fee, per account.
        included_members (int): Custom members-area domains with no monthly fee, per account.
        extra_monthly_cents (int): The monthly fee of each custom domain beyond those, in cents.
    """

    included_checkout: int
    included_members: int
    extra_monthly_cents: int

    def to_dict(self) -> dict[str, Any]:
        included_checkout = self.included_checkout

        included_members = self.included_members

        extra_monthly_cents = self.extra_monthly_cents

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "includedCheckout": included_checkout,
                "includedMembers": included_members,
                "extraMonthlyCents": extra_monthly_cents,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        included_checkout = d.pop("includedCheckout")

        included_members = d.pop("includedMembers")

        extra_monthly_cents = d.pop("extraMonthlyCents")

        get_public_pricing_response_200_usage_domains = cls(
            included_checkout=included_checkout,
            included_members=included_members,
            extra_monthly_cents=extra_monthly_cents,
        )

        return get_public_pricing_response_200_usage_domains

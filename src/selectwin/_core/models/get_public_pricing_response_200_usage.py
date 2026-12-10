from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.get_public_pricing_response_200_usage_domains import (
        GetPublicPricingResponse200UsageDomains,
    )
    from ..models.get_public_pricing_response_200_usage_smartops import (
        GetPublicPricingResponse200UsageSmartops,
    )


T = TypeVar("T", bound="GetPublicPricingResponse200Usage")


@_attrs_define
class GetPublicPricingResponse200Usage:
    """The usage prices of the platform, the same for every account.

    Attributes:
        smartops (GetPublicPricingResponse200UsageSmartops): SmartOps: what is charged per use (the plans of the apps
            are in `products`).
        domains (GetPublicPricingResponse200UsageDomains): Custom domains for the checkout and the members area.
    """

    smartops: GetPublicPricingResponse200UsageSmartops
    domains: GetPublicPricingResponse200UsageDomains

    def to_dict(self) -> dict[str, Any]:
        smartops = self.smartops.to_dict()

        domains = self.domains.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "smartops": smartops,
                "domains": domains,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_public_pricing_response_200_usage_domains import (
            GetPublicPricingResponse200UsageDomains,
        )
        from ..models.get_public_pricing_response_200_usage_smartops import (
            GetPublicPricingResponse200UsageSmartops,
        )

        d = dict(src_dict)
        smartops = GetPublicPricingResponse200UsageSmartops.from_dict(d.pop("smartops"))

        domains = GetPublicPricingResponse200UsageDomains.from_dict(d.pop("domains"))

        get_public_pricing_response_200_usage = cls(
            smartops=smartops,
            domains=domains,
        )

        return get_public_pricing_response_200_usage

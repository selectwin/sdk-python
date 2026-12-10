from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.get_public_pricing_response_200_usage_smartops_whatsapp import (
        GetPublicPricingResponse200UsageSmartopsWhatsapp,
    )


T = TypeVar("T", bound="GetPublicPricingResponse200UsageSmartops")


@_attrs_define
class GetPublicPricingResponse200UsageSmartops:
    """SmartOps: what is charged per use (the plans of the apps are in `products`).

    Attributes:
        sms_price_cents (int): SmartOps - SMS: the price of each SMS part, in cents, paid from the balance when it is
            sent. The text goes out without accents: one part holds up to 160 characters, and a longer text goes in parts of
            up to 153.
        whatsapp (GetPublicPricingResponse200UsageSmartopsWhatsapp): SmartOps - WhatsApp: what Selectwin charges for
            WhatsApp. The conversations are billed by Meta, straight to the WhatsApp Business account.
    """

    sms_price_cents: int
    whatsapp: GetPublicPricingResponse200UsageSmartopsWhatsapp

    def to_dict(self) -> dict[str, Any]:
        sms_price_cents = self.sms_price_cents

        whatsapp = self.whatsapp.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "smsPriceCents": sms_price_cents,
                "whatsapp": whatsapp,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_public_pricing_response_200_usage_smartops_whatsapp import (
            GetPublicPricingResponse200UsageSmartopsWhatsapp,
        )

        d = dict(src_dict)
        sms_price_cents = d.pop("smsPriceCents")

        whatsapp = GetPublicPricingResponse200UsageSmartopsWhatsapp.from_dict(
            d.pop("whatsapp")
        )

        get_public_pricing_response_200_usage_smartops = cls(
            sms_price_cents=sms_price_cents,
            whatsapp=whatsapp,
        )

        return get_public_pricing_response_200_usage_smartops

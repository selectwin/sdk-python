from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="GetPublicPricingResponse200UsageSmartopsWhatsapp")


@_attrs_define
class GetPublicPricingResponse200UsageSmartopsWhatsapp:
    """SmartOps - WhatsApp: what Selectwin charges for WhatsApp. The conversations are billed by Meta, straight to the
    WhatsApp Business account.

        Attributes:
            number_monthly_cents (int): The monthly fee of each connected WhatsApp number, in cents, paid from the balance
                before each month.
            message_fee_cents (int): Selectwin's fee per WhatsApp message the store sends, in cents, paid from the balance
                before the message goes out and given back when it does not go out; `0` = no fee. The messages the customers
                send are free.
            free_messages_per_month (int): The messages of the month with no Selectwin fee; `0` = every sent message pays
                the fee.
    """

    number_monthly_cents: int
    message_fee_cents: int
    free_messages_per_month: int

    def to_dict(self) -> dict[str, Any]:
        number_monthly_cents = self.number_monthly_cents

        message_fee_cents = self.message_fee_cents

        free_messages_per_month = self.free_messages_per_month

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "numberMonthlyCents": number_monthly_cents,
                "messageFeeCents": message_fee_cents,
                "freeMessagesPerMonth": free_messages_per_month,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        number_monthly_cents = d.pop("numberMonthlyCents")

        message_fee_cents = d.pop("messageFeeCents")

        free_messages_per_month = d.pop("freeMessagesPerMonth")

        get_public_pricing_response_200_usage_smartops_whatsapp = cls(
            number_monthly_cents=number_monthly_cents,
            message_fee_cents=message_fee_cents,
            free_messages_per_month=free_messages_per_month,
        )

        return get_public_pricing_response_200_usage_smartops_whatsapp

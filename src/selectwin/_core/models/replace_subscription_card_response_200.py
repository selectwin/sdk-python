from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.replace_subscription_card_response_200_due_payment import (
    ReplaceSubscriptionCardResponse200DuePayment,
)

T = TypeVar("T", bound="ReplaceSubscriptionCardResponse200")


@_attrs_define
class ReplaceSubscriptionCardResponse200:
    """
    Attributes:
        subscription_id (str):
        card (str): The card the subscription is charged on from now on.
        due_payment (ReplaceSubscriptionCardResponse200DuePayment): `processing`: the subscription has an overdue cycle,
            and it is charged on this card as soon as the card is ready (the result comes in the transaction and
            subscription events); `none`: nothing overdue.
    """

    subscription_id: str
    card: str
    due_payment: ReplaceSubscriptionCardResponse200DuePayment

    def to_dict(self) -> dict[str, Any]:
        subscription_id = self.subscription_id

        card = self.card

        due_payment = self.due_payment.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "subscriptionId": subscription_id,
                "card": card,
                "duePayment": due_payment,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        subscription_id = d.pop("subscriptionId")

        card = d.pop("card")

        due_payment = ReplaceSubscriptionCardResponse200DuePayment(d.pop("duePayment"))

        replace_subscription_card_response_200 = cls(
            subscription_id=subscription_id,
            card=card,
            due_payment=due_payment,
        )

        return replace_subscription_card_response_200

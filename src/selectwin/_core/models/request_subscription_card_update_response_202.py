from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.request_subscription_card_update_response_202_sent_to import (
        RequestSubscriptionCardUpdateResponse202SentTo,
    )


T = TypeVar("T", bound="RequestSubscriptionCardUpdateResponse202")


@_attrs_define
class RequestSubscriptionCardUpdateResponse202:
    """
    Attributes:
        subscription_id (str):
        url (str): The link to send to the customer: it only replaces the card of this subscription (and pays the
            overdue cycle). Show it only inside the conversation with the customer.
        expires_at (str): When the link stops working (72 hours; one use).
        sent_to (RequestSubscriptionCardUpdateResponse202SentTo):
    """

    subscription_id: str
    url: str
    expires_at: str
    sent_to: RequestSubscriptionCardUpdateResponse202SentTo

    def to_dict(self) -> dict[str, Any]:
        subscription_id = self.subscription_id

        url = self.url

        expires_at = self.expires_at

        sent_to = self.sent_to.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "subscriptionId": subscription_id,
                "url": url,
                "expiresAt": expires_at,
                "sentTo": sent_to,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.request_subscription_card_update_response_202_sent_to import (
            RequestSubscriptionCardUpdateResponse202SentTo,
        )

        d = dict(src_dict)
        subscription_id = d.pop("subscriptionId")

        url = d.pop("url")

        expires_at = d.pop("expiresAt")

        sent_to = RequestSubscriptionCardUpdateResponse202SentTo.from_dict(
            d.pop("sentTo")
        )

        request_subscription_card_update_response_202 = cls(
            subscription_id=subscription_id,
            url=url,
            expires_at=expires_at,
            sent_to=sent_to,
        )

        return request_subscription_card_update_response_202

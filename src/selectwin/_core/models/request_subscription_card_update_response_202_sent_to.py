from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="RequestSubscriptionCardUpdateResponse202SentTo")


@_attrs_define
class RequestSubscriptionCardUpdateResponse202SentTo:
    """
    Attributes:
        email (None | str): The customer's e-mail the link was also sent to, masked; `null` when the customer has no
            e-mail.
    """

    email: None | str

    def to_dict(self) -> dict[str, Any]:
        email: None | str
        email = self.email

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "email": email,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_email(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        email = _parse_email(d.pop("email"))

        request_subscription_card_update_response_202_sent_to = cls(
            email=email,
        )

        return request_subscription_card_update_response_202_sent_to

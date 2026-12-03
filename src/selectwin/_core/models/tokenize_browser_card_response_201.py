from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.tokenize_browser_card_response_201_card import (
        TokenizeBrowserCardResponse201Card,
    )


T = TypeVar("T", bound="TokenizeBrowserCardResponse201")


@_attrs_define
class TokenizeBrowserCardResponse201:
    """
    Attributes:
        token (str): The single-use card token — what `POST /v1/cards` (`token`) and `payment.card.token` take.
        ttl_seconds (int): How long the token stays usable, in seconds.
        card (TokenizeBrowserCardResponse201Card): What is known about the card, for display.
    """

    token: str
    ttl_seconds: int
    card: TokenizeBrowserCardResponse201Card

    def to_dict(self) -> dict[str, Any]:
        token = self.token

        ttl_seconds = self.ttl_seconds

        card = self.card.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "token": token,
                "ttlSeconds": ttl_seconds,
                "card": card,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tokenize_browser_card_response_201_card import (
            TokenizeBrowserCardResponse201Card,
        )

        d = dict(src_dict)
        token = d.pop("token")

        ttl_seconds = d.pop("ttlSeconds")

        card = TokenizeBrowserCardResponse201Card.from_dict(d.pop("card"))

        tokenize_browser_card_response_201 = cls(
            token=token,
            ttl_seconds=ttl_seconds,
            card=card,
        )

        return tokenize_browser_card_response_201

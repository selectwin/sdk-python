from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.get_tokenization_config_response_200_environment import (
    GetTokenizationConfigResponse200Environment,
)

if TYPE_CHECKING:
    from ..models.get_tokenization_config_response_200_elements import (
        GetTokenizationConfigResponse200Elements,
    )
    from ..models.get_tokenization_config_response_200_tokenization import (
        GetTokenizationConfigResponse200Tokenization,
    )


T = TypeVar("T", bound="GetTokenizationConfigResponse200")


@_attrs_define
class GetTokenizationConfigResponse200:
    """
    Attributes:
        environment (GetTokenizationConfigResponse200Environment): The environment the key belongs to.
        public_key (None | str): Your publishable key, echoed so a page that got here with a `SelectKey` can keep using
            the pk.
        tokenization (GetTokenizationConfigResponse200Tokenization): Where and how the browser tokenizes a card.
        accepted_brands (list[str]): Brands you accept (`visa`, `mastercard`…) — for the page to refuse a brand before
            tokenizing.
        elements (GetTokenizationConfigResponse200Elements): Selectwin Elements: the hosted card iframe — the card
            fields live on the Selectwin origin, so your page never holds the card number.
    """

    environment: GetTokenizationConfigResponse200Environment
    public_key: None | str
    tokenization: GetTokenizationConfigResponse200Tokenization
    accepted_brands: list[str]
    elements: GetTokenizationConfigResponse200Elements

    def to_dict(self) -> dict[str, Any]:
        environment = self.environment.value

        public_key: None | str
        public_key = self.public_key

        tokenization = self.tokenization.to_dict()

        accepted_brands = self.accepted_brands

        elements = self.elements.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "environment": environment,
                "publicKey": public_key,
                "tokenization": tokenization,
                "acceptedBrands": accepted_brands,
                "elements": elements,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_tokenization_config_response_200_elements import (
            GetTokenizationConfigResponse200Elements,
        )
        from ..models.get_tokenization_config_response_200_tokenization import (
            GetTokenizationConfigResponse200Tokenization,
        )

        d = dict(src_dict)
        environment = GetTokenizationConfigResponse200Environment(d.pop("environment"))

        def _parse_public_key(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        public_key = _parse_public_key(d.pop("publicKey"))

        tokenization = GetTokenizationConfigResponse200Tokenization.from_dict(
            d.pop("tokenization")
        )

        accepted_brands = cast(list[str], d.pop("acceptedBrands"))

        elements = GetTokenizationConfigResponse200Elements.from_dict(d.pop("elements"))

        get_tokenization_config_response_200 = cls(
            environment=environment,
            public_key=public_key,
            tokenization=tokenization,
            accepted_brands=accepted_brands,
            elements=elements,
        )

        return get_tokenization_config_response_200

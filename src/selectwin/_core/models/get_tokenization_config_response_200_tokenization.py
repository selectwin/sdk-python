from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.get_tokenization_config_response_200_tokenization_method import (
    GetTokenizationConfigResponse200TokenizationMethod,
)

if TYPE_CHECKING:
    from ..models.get_tokenization_config_response_200_tokenization_fields import (
        GetTokenizationConfigResponse200TokenizationFields,
    )
    from ..models.get_tokenization_config_response_200_tokenization_headers import (
        GetTokenizationConfigResponse200TokenizationHeaders,
    )


T = TypeVar("T", bound="GetTokenizationConfigResponse200Tokenization")


@_attrs_define
class GetTokenizationConfigResponse200Tokenization:
    """Where and how the browser tokenizes a card.

    Attributes:
        method (GetTokenizationConfigResponse200TokenizationMethod): Always `POST`.
        url (str): Where the browser POSTs the card: the Selectwin tokenization endpoint, already carrying `?pk=`.
        headers (GetTokenizationConfigResponse200TokenizationHeaders): Headers to send verbatim (the content type only —
            no credential travels to the page).
        fields (GetTokenizationConfigResponse200TokenizationFields): The body field name of each card field.
        token_field (str): The field of the JSON answer that carries the token.
        ttl_seconds (int): How long a minted token stays usable, in seconds (single use).
    """

    method: GetTokenizationConfigResponse200TokenizationMethod
    url: str
    headers: GetTokenizationConfigResponse200TokenizationHeaders
    fields: GetTokenizationConfigResponse200TokenizationFields
    token_field: str
    ttl_seconds: int

    def to_dict(self) -> dict[str, Any]:
        method = self.method.value

        url = self.url

        headers = self.headers.to_dict()

        fields = self.fields.to_dict()

        token_field = self.token_field

        ttl_seconds = self.ttl_seconds

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "method": method,
                "url": url,
                "headers": headers,
                "fields": fields,
                "tokenField": token_field,
                "ttlSeconds": ttl_seconds,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_tokenization_config_response_200_tokenization_fields import (
            GetTokenizationConfigResponse200TokenizationFields,
        )
        from ..models.get_tokenization_config_response_200_tokenization_headers import (
            GetTokenizationConfigResponse200TokenizationHeaders,
        )

        d = dict(src_dict)
        method = GetTokenizationConfigResponse200TokenizationMethod(d.pop("method"))

        url = d.pop("url")

        headers = GetTokenizationConfigResponse200TokenizationHeaders.from_dict(
            d.pop("headers")
        )

        fields = GetTokenizationConfigResponse200TokenizationFields.from_dict(
            d.pop("fields")
        )

        token_field = d.pop("tokenField")

        ttl_seconds = d.pop("ttlSeconds")

        get_tokenization_config_response_200_tokenization = cls(
            method=method,
            url=url,
            headers=headers,
            fields=fields,
            token_field=token_field,
            ttl_seconds=ttl_seconds,
        )

        return get_tokenization_config_response_200_tokenization

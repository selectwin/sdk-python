from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="GetTokenizationConfigResponse200Elements")


@_attrs_define
class GetTokenizationConfigResponse200Elements:
    """Selectwin Elements: the hosted card iframe — the card fields live on the Selectwin origin, so your page never holds
    the card number.

        Attributes:
            script_url (str): The script your page loads to mount the card element.
            fields_url (str): The hosted card fields the element embeds.
    """

    script_url: str
    fields_url: str

    def to_dict(self) -> dict[str, Any]:
        script_url = self.script_url

        fields_url = self.fields_url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "scriptUrl": script_url,
                "fieldsUrl": fields_url,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        script_url = d.pop("scriptUrl")

        fields_url = d.pop("fieldsUrl")

        get_tokenization_config_response_200_elements = cls(
            script_url=script_url,
            fields_url=fields_url,
        )

        return get_tokenization_config_response_200_elements

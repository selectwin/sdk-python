from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="UtilsTypesOfWebhooksResponse200DataItem")


@_attrs_define
class UtilsTypesOfWebhooksResponse200DataItem:
    """
    Attributes:
        key (str): Event type (e.g. `transaction.approved`).
        group (str): The resource group it belongs to.
        description (str): When it is sent.
    """

    key: str
    group: str
    description: str

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        group = self.group

        description = self.description

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "group": group,
                "description": description,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key")

        group = d.pop("group")

        description = d.pop("description")

        utils_types_of_webhooks_response_200_data_item = cls(
            key=key,
            group=group,
            description=description,
        )

        return utils_types_of_webhooks_response_200_data_item

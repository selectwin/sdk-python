from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar(
    "T", bound="RemoveSubscriptionSplitResponse200SplitsItemLinksAdditionalProperty"
)


@_attrs_define
class RemoveSubscriptionSplitResponse200SplitsItemLinksAdditionalProperty:
    """A link to a related operation.

    Attributes:
        href (str): Absolute URL of the operation.
        method (str): HTTP method of the operation.
        description (str): What the operation does.
    """

    href: str
    method: str
    description: str

    def to_dict(self) -> dict[str, Any]:
        href = self.href

        method = self.method

        description = self.description

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "href": href,
                "method": method,
                "description": description,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        href = d.pop("href")

        method = d.pop("method")

        description = d.pop("description")

        remove_subscription_split_response_200_splits_item_links_additional_property = (
            cls(
                href=href,
                method=method,
                description=description,
            )
        )

        return (
            remove_subscription_split_response_200_splits_item_links_additional_property
        )

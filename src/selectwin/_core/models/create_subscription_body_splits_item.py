from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_subscription_body_splits_item_type import (
    CreateSubscriptionBodySplitsItemType,
)

T = TypeVar("T", bound="CreateSubscriptionBodySplitsItem")


@_attrs_define
class CreateSubscriptionBodySplitsItem:
    """
    Attributes:
        recipient (str): The account that receives the share (`bus_…`).
        type_ (CreateSubscriptionBodySplitsItemType): `percentage` or `flat`.
        value (float): The percentage (0–100) or the flat amount, per `type`.
    """

    recipient: str
    type_: CreateSubscriptionBodySplitsItemType
    value: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        recipient = self.recipient

        type_ = self.type_.value

        value = self.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "recipient": recipient,
                "type": type_,
                "value": value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        recipient = d.pop("recipient")

        type_ = CreateSubscriptionBodySplitsItemType(d.pop("type"))

        value = d.pop("value")

        create_subscription_body_splits_item = cls(
            recipient=recipient,
            type_=type_,
            value=value,
        )

        create_subscription_body_splits_item.additional_properties = d
        return create_subscription_body_splits_item

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties

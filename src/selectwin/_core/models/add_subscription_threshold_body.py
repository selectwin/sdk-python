from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.add_subscription_threshold_body_kind import (
    AddSubscriptionThresholdBodyKind,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="AddSubscriptionThresholdBody")


@_attrs_define
class AddSubscriptionThresholdBody:
    """
    Attributes:
        kind (AddSubscriptionThresholdBodyKind): What is measured: the `amount` in cents, or the `quantity` of usage.
        value (int): The threshold that triggers a charge (cents or units, per `kind`).
        item_id (str | Unset): Only this line item; omitted = the whole subscription.
        enabled (bool | Unset): Whether the threshold is active (default `true`).
    """

    kind: AddSubscriptionThresholdBodyKind
    value: int
    item_id: str | Unset = UNSET
    enabled: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        value = self.value

        item_id = self.item_id

        enabled = self.enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "value": value,
            }
        )
        if item_id is not UNSET:
            field_dict["itemId"] = item_id
        if enabled is not UNSET:
            field_dict["enabled"] = enabled

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = AddSubscriptionThresholdBodyKind(d.pop("kind"))

        value = d.pop("value")

        item_id = d.pop("itemId", UNSET)

        enabled = d.pop("enabled", UNSET)

        add_subscription_threshold_body = cls(
            kind=kind,
            value=value,
            item_id=item_id,
            enabled=enabled,
        )

        add_subscription_threshold_body.additional_properties = d
        return add_subscription_threshold_body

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

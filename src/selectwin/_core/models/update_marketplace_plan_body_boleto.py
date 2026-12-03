from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateMarketplacePlanBodyBoleto")


@_attrs_define
class UpdateMarketplacePlanBodyBoleto:
    """The fee of one payment method.

    Attributes:
        percent (float | Unset): Fee as a percentage of the sale (0–100).
        fixed (int | Unset): Fixed fee per sale, in cents.
        release_days (int | Unset): Days until the funds of this method are released to the sub-account (never before
            you receive them).
    """

    percent: float | Unset = UNSET
    fixed: int | Unset = UNSET
    release_days: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        percent = self.percent

        fixed = self.fixed

        release_days = self.release_days

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if percent is not UNSET:
            field_dict["percent"] = percent
        if fixed is not UNSET:
            field_dict["fixed"] = fixed
        if release_days is not UNSET:
            field_dict["releaseDays"] = release_days

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        percent = d.pop("percent", UNSET)

        fixed = d.pop("fixed", UNSET)

        release_days = d.pop("releaseDays", UNSET)

        update_marketplace_plan_body_boleto = cls(
            percent=percent,
            fixed=fixed,
            release_days=release_days,
        )

        update_marketplace_plan_body_boleto.additional_properties = d
        return update_marketplace_plan_body_boleto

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

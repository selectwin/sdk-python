from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_marketplace_plan_body_credit_installments_item import (
        CreateMarketplacePlanBodyCreditInstallmentsItem,
    )


T = TypeVar("T", bound="CreateMarketplacePlanBodyCredit")


@_attrs_define
class CreateMarketplacePlanBodyCredit:
    """The fee of credit-card sales, optionally per number of installments.

    Attributes:
        percent (float | Unset): Fee as a percentage of the sale (0–100).
        fixed (int | Unset): Fixed fee per sale, in cents.
        installments (list[CreateMarketplacePlanBodyCreditInstallmentsItem] | Unset): Fee per number of installments,
            overriding `percent`.
        release_days (int | Unset): Days until the funds of this method are released to the sub-account (never before
            you receive them).
    """

    percent: float | Unset = UNSET
    fixed: int | Unset = UNSET
    installments: list[CreateMarketplacePlanBodyCreditInstallmentsItem] | Unset = UNSET
    release_days: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        percent = self.percent

        fixed = self.fixed

        installments: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.installments, Unset):
            installments = []
            for installments_item_data in self.installments:
                installments_item = installments_item_data.to_dict()
                installments.append(installments_item)

        release_days = self.release_days

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if percent is not UNSET:
            field_dict["percent"] = percent
        if fixed is not UNSET:
            field_dict["fixed"] = fixed
        if installments is not UNSET:
            field_dict["installments"] = installments
        if release_days is not UNSET:
            field_dict["releaseDays"] = release_days

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_marketplace_plan_body_credit_installments_item import (
            CreateMarketplacePlanBodyCreditInstallmentsItem,
        )

        d = dict(src_dict)
        percent = d.pop("percent", UNSET)

        fixed = d.pop("fixed", UNSET)

        _installments = d.pop("installments", UNSET)
        installments: list[CreateMarketplacePlanBodyCreditInstallmentsItem] | Unset = (
            UNSET
        )
        if _installments is not UNSET:
            installments = []
            for installments_item_data in _installments:
                installments_item = (
                    CreateMarketplacePlanBodyCreditInstallmentsItem.from_dict(
                        installments_item_data
                    )
                )

                installments.append(installments_item)

        release_days = d.pop("releaseDays", UNSET)

        create_marketplace_plan_body_credit = cls(
            percent=percent,
            fixed=fixed,
            installments=installments,
            release_days=release_days,
        )

        create_marketplace_plan_body_credit.additional_properties = d
        return create_marketplace_plan_body_credit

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

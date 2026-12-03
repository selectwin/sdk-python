from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_sub_account_body_platform_fee import (
        CreateSubAccountBodyPlatformFee,
    )


T = TypeVar("T", bound="CreateSubAccountBody")


@_attrs_define
class CreateSubAccountBody:
    """
    Attributes:
        company_name (str): Name of the seller.
        platform_fee (CreateSubAccountBodyPlatformFee | Unset): The platform fee you take on the sales of the sub-
            account: a percentage or a flat amount.
        plan_id (str | Unset): A fee plan of yours (`rate_…`), instead of `platformFee`. Omit both to leave the sub-
            account fee-less.
    """

    company_name: str
    platform_fee: CreateSubAccountBodyPlatformFee | Unset = UNSET
    plan_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        company_name = self.company_name

        platform_fee: dict[str, Any] | Unset = UNSET
        if not isinstance(self.platform_fee, Unset):
            platform_fee = self.platform_fee.to_dict()

        plan_id = self.plan_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "companyName": company_name,
            }
        )
        if platform_fee is not UNSET:
            field_dict["platformFee"] = platform_fee
        if plan_id is not UNSET:
            field_dict["planId"] = plan_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_sub_account_body_platform_fee import (
            CreateSubAccountBodyPlatformFee,
        )

        d = dict(src_dict)
        company_name = d.pop("companyName")

        _platform_fee = d.pop("platformFee", UNSET)
        platform_fee: CreateSubAccountBodyPlatformFee | Unset
        if isinstance(_platform_fee, Unset):
            platform_fee = UNSET
        else:
            platform_fee = CreateSubAccountBodyPlatformFee.from_dict(_platform_fee)

        plan_id = d.pop("planId", UNSET)

        create_sub_account_body = cls(
            company_name=company_name,
            platform_fee=platform_fee,
            plan_id=plan_id,
        )

        create_sub_account_body.additional_properties = d
        return create_sub_account_body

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

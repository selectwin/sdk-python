from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.list_sub_accounts_response_200_data_item_platform_fee_type_0_type import (
    ListSubAccountsResponse200DataItemPlatformFeeType0Type,
)

T = TypeVar("T", bound="ListSubAccountsResponse200DataItemPlatformFeeType0")


@_attrs_define
class ListSubAccountsResponse200DataItemPlatformFeeType0:
    """
    Attributes:
        type_ (ListSubAccountsResponse200DataItemPlatformFeeType0Type): `percentage` or `flat`.
        value (float): The percentage (0–100) or the amount in cents, per `type`.
    """

    type_: ListSubAccountsResponse200DataItemPlatformFeeType0Type
    value: float

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        value = self.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
                "value": value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = ListSubAccountsResponse200DataItemPlatformFeeType0Type(d.pop("type"))

        value = d.pop("value")

        list_sub_accounts_response_200_data_item_platform_fee_type_0 = cls(
            type_=type_,
            value=value,
        )

        return list_sub_accounts_response_200_data_item_platform_fee_type_0

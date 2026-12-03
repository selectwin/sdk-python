from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.update_sub_account_response_200_platform_fee_type_0_type import (
    UpdateSubAccountResponse200PlatformFeeType0Type,
)

T = TypeVar("T", bound="UpdateSubAccountResponse200PlatformFeeType0")


@_attrs_define
class UpdateSubAccountResponse200PlatformFeeType0:
    """
    Attributes:
        type_ (UpdateSubAccountResponse200PlatformFeeType0Type): `percentage` or `flat`.
        value (float): The percentage (0–100) or the amount in cents, per `type`.
    """

    type_: UpdateSubAccountResponse200PlatformFeeType0Type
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
        type_ = UpdateSubAccountResponse200PlatformFeeType0Type(d.pop("type"))

        value = d.pop("value")

        update_sub_account_response_200_platform_fee_type_0 = cls(
            type_=type_,
            value=value,
        )

        return update_sub_account_response_200_platform_fee_type_0

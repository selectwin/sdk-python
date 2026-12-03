from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.create_sub_account_response_201_platform_fee_type_0_type import (
    CreateSubAccountResponse201PlatformFeeType0Type,
)

T = TypeVar("T", bound="CreateSubAccountResponse201PlatformFeeType0")


@_attrs_define
class CreateSubAccountResponse201PlatformFeeType0:
    """
    Attributes:
        type_ (CreateSubAccountResponse201PlatformFeeType0Type): `percentage` or `flat`.
        value (float): The percentage (0–100) or the amount in cents, per `type`.
    """

    type_: CreateSubAccountResponse201PlatformFeeType0Type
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
        type_ = CreateSubAccountResponse201PlatformFeeType0Type(d.pop("type"))

        value = d.pop("value")

        create_sub_account_response_201_platform_fee_type_0 = cls(
            type_=type_,
            value=value,
        )

        return create_sub_account_response_201_platform_fee_type_0

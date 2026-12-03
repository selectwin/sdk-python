from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_sub_account_body_platform_fee_type_0 import (
        UpdateSubAccountBodyPlatformFeeType0,
    )


T = TypeVar("T", bound="UpdateSubAccountBody")


@_attrs_define
class UpdateSubAccountBody:
    """
    Attributes:
        platform_fee (None | Unset | UpdateSubAccountBodyPlatformFeeType0): The platform fee; `null` clears it.
        name (str | Unset): Name of the seller — only while its registration was not submitted yet.
    """

    platform_fee: None | Unset | UpdateSubAccountBodyPlatformFeeType0 = UNSET
    name: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.update_sub_account_body_platform_fee_type_0 import (
            UpdateSubAccountBodyPlatformFeeType0,
        )

        platform_fee: dict[str, Any] | None | Unset
        if isinstance(self.platform_fee, Unset):
            platform_fee = UNSET
        elif isinstance(self.platform_fee, UpdateSubAccountBodyPlatformFeeType0):
            platform_fee = self.platform_fee.to_dict()
        else:
            platform_fee = self.platform_fee

        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if platform_fee is not UNSET:
            field_dict["platformFee"] = platform_fee
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_sub_account_body_platform_fee_type_0 import (
            UpdateSubAccountBodyPlatformFeeType0,
        )

        d = dict(src_dict)

        def _parse_platform_fee(
            data: object,
        ) -> None | Unset | UpdateSubAccountBodyPlatformFeeType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                platform_fee_type_0 = UpdateSubAccountBodyPlatformFeeType0.from_dict(
                    data
                )

                return platform_fee_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateSubAccountBodyPlatformFeeType0, data)

        platform_fee = _parse_platform_fee(d.pop("platformFee", UNSET))

        name = d.pop("name", UNSET)

        update_sub_account_body = cls(
            platform_fee=platform_fee,
            name=name,
        )

        return update_sub_account_body

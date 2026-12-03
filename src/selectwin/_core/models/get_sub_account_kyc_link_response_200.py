from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="GetSubAccountKycLinkResponse200")


@_attrs_define
class GetSubAccountKycLinkResponse200:
    """
    Attributes:
        active (bool): Whether there is an active link.
        id (None | str): The active link; `null` when none.
        expires_at (None | str): When it expires; `null` when none.
    """

    active: bool
    id: None | str
    expires_at: None | str

    def to_dict(self) -> dict[str, Any]:
        active = self.active

        id: None | str
        id = self.id

        expires_at: None | str
        expires_at = self.expires_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "active": active,
                "id": id,
                "expiresAt": expires_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        active = d.pop("active")

        def _parse_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        id = _parse_id(d.pop("id"))

        def _parse_expires_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        expires_at = _parse_expires_at(d.pop("expiresAt"))

        get_sub_account_kyc_link_response_200 = cls(
            active=active,
            id=id,
            expires_at=expires_at,
        )

        return get_sub_account_kyc_link_response_200

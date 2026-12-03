from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="PreviewKycLinkResponse200RequestedByType0")


@_attrs_define
class PreviewKycLinkResponse200RequestedByType0:
    """
    Attributes:
        name (str): Name of the platform.
    """

    name: str

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        preview_kyc_link_response_200_requested_by_type_0 = cls(
            name=name,
        )

        return preview_kyc_link_response_200_requested_by_type_0

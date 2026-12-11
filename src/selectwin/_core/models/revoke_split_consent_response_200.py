from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.revoke_split_consent_response_200_status import (
    RevokeSplitConsentResponse200Status,
)

T = TypeVar("T", bound="RevokeSplitConsentResponse200")


@_attrs_define
class RevokeSplitConsentResponse200:
    """
    Attributes:
        id (str): Public identifier (scc_…)
        status (RevokeSplitConsentResponse200Status):
    """

    id: str
    status: RevokeSplitConsentResponse200Status

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        status = self.status.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        status = RevokeSplitConsentResponse200Status(d.pop("status"))

        revoke_split_consent_response_200 = cls(
            id=id,
            status=status,
        )

        return revoke_split_consent_response_200

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.reinstate_sub_account_response_200_status import (
    ReinstateSubAccountResponse200Status,
)

T = TypeVar("T", bound="ReinstateSubAccountResponse200")


@_attrs_define
class ReinstateSubAccountResponse200:
    """
    Attributes:
        id (str): Public identifier (bus_…)
        status (ReinstateSubAccountResponse200Status): The sub-account is `active` again.
        reinstated (bool): Always `true`.
    """

    id: str
    status: ReinstateSubAccountResponse200Status
    reinstated: bool

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        status = self.status.value

        reinstated = self.reinstated

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "status": status,
                "reinstated": reinstated,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        status = ReinstateSubAccountResponse200Status(d.pop("status"))

        reinstated = d.pop("reinstated")

        reinstate_sub_account_response_200 = cls(
            id=id,
            status=status,
            reinstated=reinstated,
        )

        return reinstate_sub_account_response_200

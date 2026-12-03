from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.suspend_sub_account_response_200_status import (
    SuspendSubAccountResponse200Status,
)

T = TypeVar("T", bound="SuspendSubAccountResponse200")


@_attrs_define
class SuspendSubAccountResponse200:
    """
    Attributes:
        id (str): Public identifier (bus_…)
        status (SuspendSubAccountResponse200Status): The sub-account is now `disabled`: it stops charging and
            withdrawing.
        suspended (bool): Always `true`.
    """

    id: str
    status: SuspendSubAccountResponse200Status
    suspended: bool

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        status = self.status.value

        suspended = self.suspended

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "status": status,
                "suspended": suspended,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        status = SuspendSubAccountResponse200Status(d.pop("status"))

        suspended = d.pop("suspended")

        suspend_sub_account_response_200 = cls(
            id=id,
            status=status,
            suspended=suspended,
        )

        return suspend_sub_account_response_200

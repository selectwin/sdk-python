from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="AssignSubAccountPlanResponse200")


@_attrs_define
class AssignSubAccountPlanResponse200:
    """
    Attributes:
        id (str): The sub-account.
        plan_id (None | str): The fee plan now assigned; `null` when none.
    """

    id: str
    plan_id: None | str

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        plan_id: None | str
        plan_id = self.plan_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "planId": plan_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        def _parse_plan_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        plan_id = _parse_plan_id(d.pop("planId"))

        assign_sub_account_plan_response_200 = cls(
            id=id,
            plan_id=plan_id,
        )

        return assign_sub_account_plan_response_200

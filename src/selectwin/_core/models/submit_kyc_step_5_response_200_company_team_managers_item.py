from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.submit_kyc_step_5_response_200_company_team_managers_item_role import (
    SubmitKycStep5Response200CompanyTeamManagersItemRole,
)

T = TypeVar("T", bound="SubmitKycStep5Response200CompanyTeamManagersItem")


@_attrs_define
class SubmitKycStep5Response200CompanyTeamManagersItem:
    """
    Attributes:
        name (str): Display name of the person.
        role (SubmitKycStep5Response200CompanyTeamManagersItemRole): `owner` or `admin` of the company.
    """

    name: str
    role: SubmitKycStep5Response200CompanyTeamManagersItemRole

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        role = self.role.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "role": role,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        role = SubmitKycStep5Response200CompanyTeamManagersItemRole(d.pop("role"))

        submit_kyc_step_5_response_200_company_team_managers_item = cls(
            name=name,
            role=role,
        )

        return submit_kyc_step_5_response_200_company_team_managers_item

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.get_company_fees_response_200_priced_by_type_0_source import (
    GetCompanyFeesResponse200PricedByType0Source,
)

if TYPE_CHECKING:
    from ..models.get_company_fees_response_200_priced_by_type_0_platform import (
        GetCompanyFeesResponse200PricedByType0Platform,
    )


T = TypeVar("T", bound="GetCompanyFeesResponse200PricedByType0")


@_attrs_define
class GetCompanyFeesResponse200PricedByType0:
    """
    Attributes:
        platform (GetCompanyFeesResponse200PricedByType0Platform):
        source (GetCompanyFeesResponse200PricedByType0Source):
        plan_id (None | str):
    """

    platform: GetCompanyFeesResponse200PricedByType0Platform
    source: GetCompanyFeesResponse200PricedByType0Source
    plan_id: None | str

    def to_dict(self) -> dict[str, Any]:
        platform = self.platform.to_dict()

        source = self.source.value

        plan_id: None | str
        plan_id = self.plan_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "platform": platform,
                "source": source,
                "planId": plan_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_company_fees_response_200_priced_by_type_0_platform import (
            GetCompanyFeesResponse200PricedByType0Platform,
        )

        d = dict(src_dict)
        platform = GetCompanyFeesResponse200PricedByType0Platform.from_dict(
            d.pop("platform")
        )

        source = GetCompanyFeesResponse200PricedByType0Source(d.pop("source"))

        def _parse_plan_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        plan_id = _parse_plan_id(d.pop("planId"))

        get_company_fees_response_200_priced_by_type_0 = cls(
            platform=platform,
            source=source,
            plan_id=plan_id,
        )

        return get_company_fees_response_200_priced_by_type_0

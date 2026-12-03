from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="ListMarketplacePlansResponse200DataItemBoleto")


@_attrs_define
class ListMarketplacePlansResponse200DataItemBoleto:
    """The fee of one payment method.

    Attributes:
        percent (float): Fee as a percentage of the sale.
        fixed (float): Fixed fee per sale, in cents.
        release_days (float | None): Days until the funds are released to the sub-account; `null` = your own window.
    """

    percent: float
    fixed: float
    release_days: float | None

    def to_dict(self) -> dict[str, Any]:
        percent = self.percent

        fixed = self.fixed

        release_days: float | None
        release_days = self.release_days

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "percent": percent,
                "fixed": fixed,
                "releaseDays": release_days,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        percent = d.pop("percent")

        fixed = d.pop("fixed")

        def _parse_release_days(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        release_days = _parse_release_days(d.pop("releaseDays"))

        list_marketplace_plans_response_200_data_item_boleto = cls(
            percent=percent,
            fixed=fixed,
            release_days=release_days,
        )

        return list_marketplace_plans_response_200_data_item_boleto

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="UpdateMarketplacePlanResponse200CreditInstallmentsType0Item")


@_attrs_define
class UpdateMarketplacePlanResponse200CreditInstallmentsType0Item:
    """
    Attributes:
        n (int): Number of installments.
        percent (float): Fee for that number of installments.
    """

    n: int
    percent: float

    def to_dict(self) -> dict[str, Any]:
        n = self.n

        percent = self.percent

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "n": n,
                "percent": percent,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        n = d.pop("n")

        percent = d.pop("percent")

        update_marketplace_plan_response_200_credit_installments_type_0_item = cls(
            n=n,
            percent=percent,
        )

        return update_marketplace_plan_response_200_credit_installments_type_0_item

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="GetPublicPricingResponse200InstallmentInterest")


@_attrs_define
class GetPublicPricingResponse200InstallmentInterest:
    """The installment interest the buyer pays on a credit card sale while the store has not chosen its own (in the panel,
    the store turns it off or sets its own monthly rates). The same for every account: Selectwin's default, by the PRICE
    table, with the total rounded up to the cent.

        Attributes:
            default_monthly_rate (float): The interest the buyer pays, in percent a month (not a fraction), on each
                installment from `fromInstallment` on. 0 = no default interest.
            from_installment (int): The first installment that pays it (the single payment never does).
    """

    default_monthly_rate: float
    from_installment: int

    def to_dict(self) -> dict[str, Any]:
        default_monthly_rate = self.default_monthly_rate

        from_installment = self.from_installment

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "defaultMonthlyRate": default_monthly_rate,
                "fromInstallment": from_installment,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        default_monthly_rate = d.pop("defaultMonthlyRate")

        from_installment = d.pop("fromInstallment")

        get_public_pricing_response_200_installment_interest = cls(
            default_monthly_rate=default_monthly_rate,
            from_installment=from_installment,
        )

        return get_public_pricing_response_200_installment_interest

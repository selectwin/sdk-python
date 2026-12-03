from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.create_marketplace_plan_response_201_credit_installments_type_0_item import (
        CreateMarketplacePlanResponse201CreditInstallmentsType0Item,
    )


T = TypeVar("T", bound="CreateMarketplacePlanResponse201Credit")


@_attrs_define
class CreateMarketplacePlanResponse201Credit:
    """The fee of credit-card sales.

    Attributes:
        percent (float): Fee as a percentage of the sale.
        fixed (float): Fixed fee per sale, in cents.
        installments (list[CreateMarketplacePlanResponse201CreditInstallmentsType0Item] | None): Fee per number of
            installments; `null` when the same `percent` applies to all.
        release_days (float | None): Days until the funds are released to the sub-account; `null` = your own window.
    """

    percent: float
    fixed: float
    installments: (
        list[CreateMarketplacePlanResponse201CreditInstallmentsType0Item] | None
    )
    release_days: float | None

    def to_dict(self) -> dict[str, Any]:
        percent = self.percent

        fixed = self.fixed

        installments: list[dict[str, Any]] | None
        if isinstance(self.installments, list):
            installments = []
            for installments_type_0_item_data in self.installments:
                installments_type_0_item = installments_type_0_item_data.to_dict()
                installments.append(installments_type_0_item)

        else:
            installments = self.installments

        release_days: float | None
        release_days = self.release_days

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "percent": percent,
                "fixed": fixed,
                "installments": installments,
                "releaseDays": release_days,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_marketplace_plan_response_201_credit_installments_type_0_item import (
            CreateMarketplacePlanResponse201CreditInstallmentsType0Item,
        )

        d = dict(src_dict)
        percent = d.pop("percent")

        fixed = d.pop("fixed")

        def _parse_installments(
            data: object,
        ) -> list[CreateMarketplacePlanResponse201CreditInstallmentsType0Item] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                installments_type_0 = []
                _installments_type_0 = data
                for installments_type_0_item_data in _installments_type_0:
                    installments_type_0_item = CreateMarketplacePlanResponse201CreditInstallmentsType0Item.from_dict(
                        installments_type_0_item_data
                    )

                    installments_type_0.append(installments_type_0_item)

                return installments_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[CreateMarketplacePlanResponse201CreditInstallmentsType0Item]
                | None,
                data,
            )

        installments = _parse_installments(d.pop("installments"))

        def _parse_release_days(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        release_days = _parse_release_days(d.pop("releaseDays"))

        create_marketplace_plan_response_201_credit = cls(
            percent=percent,
            fixed=fixed,
            installments=installments,
            release_days=release_days,
        )

        return create_marketplace_plan_response_201_credit

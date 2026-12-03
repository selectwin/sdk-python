from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.receivables_schedule_response_200_environment import (
    ReceivablesScheduleResponse200Environment,
)

if TYPE_CHECKING:
    from ..models.receivables_schedule_response_200_days_item import (
        ReceivablesScheduleResponse200DaysItem,
    )
    from ..models.receivables_schedule_response_200_overdue import (
        ReceivablesScheduleResponse200Overdue,
    )
    from ..models.receivables_schedule_response_200_totals import (
        ReceivablesScheduleResponse200Totals,
    )


T = TypeVar("T", bound="ReceivablesScheduleResponse200")


@_attrs_define
class ReceivablesScheduleResponse200:
    """
    Attributes:
        environment (ReceivablesScheduleResponse200Environment): The environment of the schedule: `live` or `sandbox`.
        from_ (str): Start of the window (ISO 8601).
        to (str): End of the window (ISO 8601, exclusive).
        days (list[ReceivablesScheduleResponse200DaysItem]): The days of the window that have something to release, in
            order.
        totals (ReceivablesScheduleResponse200Totals): The sums over the window.
        overdue (ReceivablesScheduleResponse200Overdue): Receivables whose release date is already past and are still
            pending.
    """

    environment: ReceivablesScheduleResponse200Environment
    from_: str
    to: str
    days: list[ReceivablesScheduleResponse200DaysItem]
    totals: ReceivablesScheduleResponse200Totals
    overdue: ReceivablesScheduleResponse200Overdue

    def to_dict(self) -> dict[str, Any]:
        environment = self.environment.value

        from_ = self.from_

        to = self.to

        days = []
        for days_item_data in self.days:
            days_item = days_item_data.to_dict()
            days.append(days_item)

        totals = self.totals.to_dict()

        overdue = self.overdue.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "environment": environment,
                "from": from_,
                "to": to,
                "days": days,
                "totals": totals,
                "overdue": overdue,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.receivables_schedule_response_200_days_item import (
            ReceivablesScheduleResponse200DaysItem,
        )
        from ..models.receivables_schedule_response_200_overdue import (
            ReceivablesScheduleResponse200Overdue,
        )
        from ..models.receivables_schedule_response_200_totals import (
            ReceivablesScheduleResponse200Totals,
        )

        d = dict(src_dict)
        environment = ReceivablesScheduleResponse200Environment(d.pop("environment"))

        from_ = d.pop("from")

        to = d.pop("to")

        days = []
        _days = d.pop("days")
        for days_item_data in _days:
            days_item = ReceivablesScheduleResponse200DaysItem.from_dict(days_item_data)

            days.append(days_item)

        totals = ReceivablesScheduleResponse200Totals.from_dict(d.pop("totals"))

        overdue = ReceivablesScheduleResponse200Overdue.from_dict(d.pop("overdue"))

        receivables_schedule_response_200 = cls(
            environment=environment,
            from_=from_,
            to=to,
            days=days,
            totals=totals,
            overdue=overdue,
        )

        return receivables_schedule_response_200

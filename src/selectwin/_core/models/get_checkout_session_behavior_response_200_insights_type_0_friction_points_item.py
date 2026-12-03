from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.get_checkout_session_behavior_response_200_insights_type_0_friction_points_item_severity import (
    GetCheckoutSessionBehaviorResponse200InsightsType0FrictionPointsItemSeverity,
)

T = TypeVar(
    "T", bound="GetCheckoutSessionBehaviorResponse200InsightsType0FrictionPointsItem"
)


@_attrs_define
class GetCheckoutSessionBehaviorResponse200InsightsType0FrictionPointsItem:
    """
    Attributes:
        area (str): Where (a field, a step, the payment).
        severity (GetCheckoutSessionBehaviorResponse200InsightsType0FrictionPointsItemSeverity): `low`, `medium` or
            `high`.
        evidence (str): What was observed.
    """

    area: str
    severity: (
        GetCheckoutSessionBehaviorResponse200InsightsType0FrictionPointsItemSeverity
    )
    evidence: str

    def to_dict(self) -> dict[str, Any]:
        area = self.area

        severity = self.severity.value

        evidence = self.evidence

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "area": area,
                "severity": severity,
                "evidence": evidence,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        area = d.pop("area")

        severity = GetCheckoutSessionBehaviorResponse200InsightsType0FrictionPointsItemSeverity(
            d.pop("severity")
        )

        evidence = d.pop("evidence")

        get_checkout_session_behavior_response_200_insights_type_0_friction_points_item = cls(
            area=area,
            severity=severity,
            evidence=evidence,
        )

        return get_checkout_session_behavior_response_200_insights_type_0_friction_points_item

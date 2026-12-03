from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="GetCheckoutSessionBehaviorResponse200Engagement")


@_attrs_define
class GetCheckoutSessionBehaviorResponse200Engagement:
    """Cumulative engagement of the session.

    Attributes:
        total_time_spent_ms (int): Total time in the checkout, in milliseconds.
        active_time_ms (int): Time with the tab active, in milliseconds.
        max_step_reached (int): The furthest step of the funnel reached.
        visit_count (int): How many times the checkout was opened.
        event_count (int): How many interaction events were recorded.
        last_telemetry_at (None | str): When the last signal arrived; `null` when none.
    """

    total_time_spent_ms: int
    active_time_ms: int
    max_step_reached: int
    visit_count: int
    event_count: int
    last_telemetry_at: None | str

    def to_dict(self) -> dict[str, Any]:
        total_time_spent_ms = self.total_time_spent_ms

        active_time_ms = self.active_time_ms

        max_step_reached = self.max_step_reached

        visit_count = self.visit_count

        event_count = self.event_count

        last_telemetry_at: None | str
        last_telemetry_at = self.last_telemetry_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "totalTimeSpentMs": total_time_spent_ms,
                "activeTimeMs": active_time_ms,
                "maxStepReached": max_step_reached,
                "visitCount": visit_count,
                "eventCount": event_count,
                "lastTelemetryAt": last_telemetry_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total_time_spent_ms = d.pop("totalTimeSpentMs")

        active_time_ms = d.pop("activeTimeMs")

        max_step_reached = d.pop("maxStepReached")

        visit_count = d.pop("visitCount")

        event_count = d.pop("eventCount")

        def _parse_last_telemetry_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        last_telemetry_at = _parse_last_telemetry_at(d.pop("lastTelemetryAt"))

        get_checkout_session_behavior_response_200_engagement = cls(
            total_time_spent_ms=total_time_spent_ms,
            active_time_ms=active_time_ms,
            max_step_reached=max_step_reached,
            visit_count=visit_count,
            event_count=event_count,
            last_telemetry_at=last_telemetry_at,
        )

        return get_checkout_session_behavior_response_200_engagement

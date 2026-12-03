from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.get_checkout_session_behavior_response_200_object import (
    GetCheckoutSessionBehaviorResponse200Object,
)

if TYPE_CHECKING:
    from ..models.get_checkout_session_behavior_response_200_behavior_type_0 import (
        GetCheckoutSessionBehaviorResponse200BehaviorType0,
    )
    from ..models.get_checkout_session_behavior_response_200_engagement import (
        GetCheckoutSessionBehaviorResponse200Engagement,
    )
    from ..models.get_checkout_session_behavior_response_200_insights_type_0 import (
        GetCheckoutSessionBehaviorResponse200InsightsType0,
    )


T = TypeVar("T", bound="GetCheckoutSessionBehaviorResponse200")


@_attrs_define
class GetCheckoutSessionBehaviorResponse200:
    """
    Attributes:
        object_ (GetCheckoutSessionBehaviorResponse200Object): Always `checkout.session.behavior`.
        id (str): Public identifier (sess_/ckts_/ses_…)
        status (str): Status of the session.
        engagement (GetCheckoutSessionBehaviorResponse200Engagement): Cumulative engagement of the session.
        insights (GetCheckoutSessionBehaviorResponse200InsightsType0 | None): The diagnosis of the session; `null`
            without signals.
        behavior (GetCheckoutSessionBehaviorResponse200BehaviorType0 | None): The raw roll-up: counters, edits per
            field, time per step, payment attempts…; `null` without signals.
    """

    object_: GetCheckoutSessionBehaviorResponse200Object
    id: str
    status: str
    engagement: GetCheckoutSessionBehaviorResponse200Engagement
    insights: GetCheckoutSessionBehaviorResponse200InsightsType0 | None
    behavior: GetCheckoutSessionBehaviorResponse200BehaviorType0 | None

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_checkout_session_behavior_response_200_behavior_type_0 import (
            GetCheckoutSessionBehaviorResponse200BehaviorType0,
        )
        from ..models.get_checkout_session_behavior_response_200_insights_type_0 import (
            GetCheckoutSessionBehaviorResponse200InsightsType0,
        )

        object_ = self.object_.value

        id = self.id

        status = self.status

        engagement = self.engagement.to_dict()

        insights: dict[str, Any] | None
        if isinstance(
            self.insights, GetCheckoutSessionBehaviorResponse200InsightsType0
        ):
            insights = self.insights.to_dict()
        else:
            insights = self.insights

        behavior: dict[str, Any] | None
        if isinstance(
            self.behavior, GetCheckoutSessionBehaviorResponse200BehaviorType0
        ):
            behavior = self.behavior.to_dict()
        else:
            behavior = self.behavior

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "object": object_,
                "id": id,
                "status": status,
                "engagement": engagement,
                "insights": insights,
                "behavior": behavior,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_checkout_session_behavior_response_200_behavior_type_0 import (
            GetCheckoutSessionBehaviorResponse200BehaviorType0,
        )
        from ..models.get_checkout_session_behavior_response_200_engagement import (
            GetCheckoutSessionBehaviorResponse200Engagement,
        )
        from ..models.get_checkout_session_behavior_response_200_insights_type_0 import (
            GetCheckoutSessionBehaviorResponse200InsightsType0,
        )

        d = dict(src_dict)
        object_ = GetCheckoutSessionBehaviorResponse200Object(d.pop("object"))

        id = d.pop("id")

        status = d.pop("status")

        engagement = GetCheckoutSessionBehaviorResponse200Engagement.from_dict(
            d.pop("engagement")
        )

        def _parse_insights(
            data: object,
        ) -> GetCheckoutSessionBehaviorResponse200InsightsType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                insights_type_0 = (
                    GetCheckoutSessionBehaviorResponse200InsightsType0.from_dict(data)
                )

                return insights_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetCheckoutSessionBehaviorResponse200InsightsType0 | None, data)

        insights = _parse_insights(d.pop("insights"))

        def _parse_behavior(
            data: object,
        ) -> GetCheckoutSessionBehaviorResponse200BehaviorType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                behavior_type_0 = (
                    GetCheckoutSessionBehaviorResponse200BehaviorType0.from_dict(data)
                )

                return behavior_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetCheckoutSessionBehaviorResponse200BehaviorType0 | None, data)

        behavior = _parse_behavior(d.pop("behavior"))

        get_checkout_session_behavior_response_200 = cls(
            object_=object_,
            id=id,
            status=status,
            engagement=engagement,
            insights=insights,
            behavior=behavior,
        )

        return get_checkout_session_behavior_response_200

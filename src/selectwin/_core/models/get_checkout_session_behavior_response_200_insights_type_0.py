from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.get_checkout_session_behavior_response_200_insights_type_0_recommended_action import (
    GetCheckoutSessionBehaviorResponse200InsightsType0RecommendedAction,
)
from ..models.get_checkout_session_behavior_response_200_insights_type_0_stage import (
    GetCheckoutSessionBehaviorResponse200InsightsType0Stage,
)

if TYPE_CHECKING:
    from ..models.get_checkout_session_behavior_response_200_insights_type_0_friction_points_item import (
        GetCheckoutSessionBehaviorResponse200InsightsType0FrictionPointsItem,
    )


T = TypeVar("T", bound="GetCheckoutSessionBehaviorResponse200InsightsType0")


@_attrs_define
class GetCheckoutSessionBehaviorResponse200InsightsType0:
    """
    Attributes:
        intent_score (int): How close this buyer is to paying (0–100).
        abandonment_risk (int): How likely this session is to be lost (0–100) — the sort key of the recovery queue.
        automation_score (int): Automation/bot indication (0–100). Advisory: it never refuses a charge on its own.
        confidence (int): How much evidence the scores rest on (0–100): a session a few seconds old is a guess, not a
            diagnosis.
        stage (GetCheckoutSessionBehaviorResponse200InsightsType0Stage): Where the buyer is: `browsing`, `filling`,
            `paying`, `stuck`, `leaving` or `converted`.
        friction_points (list[GetCheckoutSessionBehaviorResponse200InsightsType0FrictionPointsItem]): Where it hurts,
            worst first.
        recommended_action (GetCheckoutSessionBehaviorResponse200InsightsType0RecommendedAction): What to do about it:
            `none`, `wait`, `offerHelp`, `offerDiscount`, `recoverByEmail`, `recoverByWhatsapp` or `manualReview`.
        reasons (list[str]): Why, in plain language — the narrative an operator reads.
        summary (str): One-paragraph read of the session.
        computed_at (str): When it was computed (ISO 8601); recomputed on every signal.
    """

    intent_score: int
    abandonment_risk: int
    automation_score: int
    confidence: int
    stage: GetCheckoutSessionBehaviorResponse200InsightsType0Stage
    friction_points: list[
        GetCheckoutSessionBehaviorResponse200InsightsType0FrictionPointsItem
    ]
    recommended_action: (
        GetCheckoutSessionBehaviorResponse200InsightsType0RecommendedAction
    )
    reasons: list[str]
    summary: str
    computed_at: str

    def to_dict(self) -> dict[str, Any]:
        intent_score = self.intent_score

        abandonment_risk = self.abandonment_risk

        automation_score = self.automation_score

        confidence = self.confidence

        stage = self.stage.value

        friction_points = []
        for friction_points_item_data in self.friction_points:
            friction_points_item = friction_points_item_data.to_dict()
            friction_points.append(friction_points_item)

        recommended_action = self.recommended_action.value

        reasons = self.reasons

        summary = self.summary

        computed_at = self.computed_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "intentScore": intent_score,
                "abandonmentRisk": abandonment_risk,
                "automationScore": automation_score,
                "confidence": confidence,
                "stage": stage,
                "frictionPoints": friction_points,
                "recommendedAction": recommended_action,
                "reasons": reasons,
                "summary": summary,
                "computedAt": computed_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_checkout_session_behavior_response_200_insights_type_0_friction_points_item import (
            GetCheckoutSessionBehaviorResponse200InsightsType0FrictionPointsItem,
        )

        d = dict(src_dict)
        intent_score = d.pop("intentScore")

        abandonment_risk = d.pop("abandonmentRisk")

        automation_score = d.pop("automationScore")

        confidence = d.pop("confidence")

        stage = GetCheckoutSessionBehaviorResponse200InsightsType0Stage(d.pop("stage"))

        friction_points = []
        _friction_points = d.pop("frictionPoints")
        for friction_points_item_data in _friction_points:
            friction_points_item = GetCheckoutSessionBehaviorResponse200InsightsType0FrictionPointsItem.from_dict(
                friction_points_item_data
            )

            friction_points.append(friction_points_item)

        recommended_action = (
            GetCheckoutSessionBehaviorResponse200InsightsType0RecommendedAction(
                d.pop("recommendedAction")
            )
        )

        reasons = cast(list[str], d.pop("reasons"))

        summary = d.pop("summary")

        computed_at = d.pop("computedAt")

        get_checkout_session_behavior_response_200_insights_type_0 = cls(
            intent_score=intent_score,
            abandonment_risk=abandonment_risk,
            automation_score=automation_score,
            confidence=confidence,
            stage=stage,
            friction_points=friction_points,
            recommended_action=recommended_action,
            reasons=reasons,
            summary=summary,
            computed_at=computed_at,
        )

        return get_checkout_session_behavior_response_200_insights_type_0

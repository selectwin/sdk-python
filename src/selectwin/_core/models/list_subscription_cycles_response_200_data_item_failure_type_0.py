from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.list_subscription_cycles_response_200_data_item_failure_type_0_stage import (
    ListSubscriptionCyclesResponse200DataItemFailureType0Stage,
)

T = TypeVar("T", bound="ListSubscriptionCyclesResponse200DataItemFailureType0")


@_attrs_define
class ListSubscriptionCyclesResponse200DataItemFailureType0:
    """Why the cycle failed.

    Attributes:
        stage (ListSubscriptionCyclesResponse200DataItemFailureType0Stage): `beforeCharge`: the charge was never
            attempted (no card, boleto without address, unpriceable item); `charge`: the payment was refused.
        code (None | str): Stable failure code (`noCard`, `noBillingAddress`, `unpriceableItems`, or the refusal code of
            the charge).
        message (None | str): The refusal message, when the charge was attempted.
        at (None | str): When it failed.
    """

    stage: ListSubscriptionCyclesResponse200DataItemFailureType0Stage
    code: None | str
    message: None | str
    at: None | str

    def to_dict(self) -> dict[str, Any]:
        stage = self.stage.value

        code: None | str
        code = self.code

        message: None | str
        message = self.message

        at: None | str
        at = self.at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "stage": stage,
                "code": code,
                "message": message,
                "at": at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        stage = ListSubscriptionCyclesResponse200DataItemFailureType0Stage(
            d.pop("stage")
        )

        def _parse_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        code = _parse_code(d.pop("code"))

        def _parse_message(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        message = _parse_message(d.pop("message"))

        def _parse_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        at = _parse_at(d.pop("at"))

        list_subscription_cycles_response_200_data_item_failure_type_0 = cls(
            stage=stage,
            code=code,
            message=message,
            at=at,
        )

        return list_subscription_cycles_response_200_data_item_failure_type_0

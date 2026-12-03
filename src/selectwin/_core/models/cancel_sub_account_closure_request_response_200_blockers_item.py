from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="CancelSubAccountClosureRequestResponse200BlockersItem")


@_attrs_define
class CancelSubAccountClosureRequestResponse200BlockersItem:
    """Something that must be resolved before the closure can run.

    Attributes:
        reason (str): What blocks the closure (e.g. a balance to settle, a charge in flight).
        detail (str): Details, in text.
    """

    reason: str
    detail: str

    def to_dict(self) -> dict[str, Any]:
        reason = self.reason

        detail = self.detail

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "reason": reason,
                "detail": detail,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        reason = d.pop("reason")

        detail = d.pop("detail")

        cancel_sub_account_closure_request_response_200_blockers_item = cls(
            reason=reason,
            detail=detail,
        )

        return cancel_sub_account_closure_request_response_200_blockers_item

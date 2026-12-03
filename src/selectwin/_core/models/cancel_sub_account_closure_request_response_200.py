from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.cancel_sub_account_closure_request_response_200_status import (
    CancelSubAccountClosureRequestResponse200Status,
)

if TYPE_CHECKING:
    from ..models.cancel_sub_account_closure_request_response_200_blockers_item import (
        CancelSubAccountClosureRequestResponse200BlockersItem,
    )


T = TypeVar("T", bound="CancelSubAccountClosureRequestResponse200")


@_attrs_define
class CancelSubAccountClosureRequestResponse200:
    """
    Attributes:
        id (str): Public identifier (clo_…)
        status (CancelSubAccountClosureRequestResponse200Status): `requested` (waiting for Selectwin), `running`,
            `completed`, `blocked`, `failed`, `rejected` or `canceled` (you gave up).
        reason (str): Why the closure was requested.
        blockers (list[CancelSubAccountClosureRequestResponse200BlockersItem]): What must be resolved before the closure
            can run — re-evaluated on every read.
        decision_note (None | str): Why Selectwin rejected it; `null` otherwise.
        decided_at (None | str): When Selectwin decided; `null` until then.
        created_at (None | str):
    """

    id: str
    status: CancelSubAccountClosureRequestResponse200Status
    reason: str
    blockers: list[CancelSubAccountClosureRequestResponse200BlockersItem]
    decision_note: None | str
    decided_at: None | str
    created_at: None | str

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        status = self.status.value

        reason = self.reason

        blockers = []
        for blockers_item_data in self.blockers:
            blockers_item = blockers_item_data.to_dict()
            blockers.append(blockers_item)

        decision_note: None | str
        decision_note = self.decision_note

        decided_at: None | str
        decided_at = self.decided_at

        created_at: None | str
        created_at = self.created_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "status": status,
                "reason": reason,
                "blockers": blockers,
                "decisionNote": decision_note,
                "decidedAt": decided_at,
                "createdAt": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cancel_sub_account_closure_request_response_200_blockers_item import (
            CancelSubAccountClosureRequestResponse200BlockersItem,
        )

        d = dict(src_dict)
        id = d.pop("id")

        status = CancelSubAccountClosureRequestResponse200Status(d.pop("status"))

        reason = d.pop("reason")

        blockers = []
        _blockers = d.pop("blockers")
        for blockers_item_data in _blockers:
            blockers_item = (
                CancelSubAccountClosureRequestResponse200BlockersItem.from_dict(
                    blockers_item_data
                )
            )

            blockers.append(blockers_item)

        def _parse_decision_note(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        decision_note = _parse_decision_note(d.pop("decisionNote"))

        def _parse_decided_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        decided_at = _parse_decided_at(d.pop("decidedAt"))

        def _parse_created_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        created_at = _parse_created_at(d.pop("createdAt"))

        cancel_sub_account_closure_request_response_200 = cls(
            id=id,
            status=status,
            reason=reason,
            blockers=blockers,
            decision_note=decision_note,
            decided_at=decided_at,
            created_at=created_at,
        )

        return cancel_sub_account_closure_request_response_200

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.list_transaction_refunds_response_200_refunds_item_status import (
    ListTransactionRefundsResponse200RefundsItemStatus,
)

T = TypeVar("T", bound="ListTransactionRefundsResponse200RefundsItem")


@_attrs_define
class ListTransactionRefundsResponse200RefundsItem:
    """
    Attributes:
        id (str): The refund id (the `refundId` of the 202 that opened it).
        amount (int): Refund amount, in cents.
        status (ListTransactionRefundsResponse200RefundsItemStatus): `processing` while the provider has not settled it;
            `completed` once the money went back; `failed` when the provider refused it (the `transaction.refund-failed`
            event).
        reason (None | str): The reason sent with the request.
        created_at (str):
        updated_at (None | str):
    """

    id: str
    amount: int
    status: ListTransactionRefundsResponse200RefundsItemStatus
    reason: None | str
    created_at: str
    updated_at: None | str

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        amount = self.amount

        status = self.status.value

        reason: None | str
        reason = self.reason

        created_at = self.created_at

        updated_at: None | str
        updated_at = self.updated_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "amount": amount,
                "status": status,
                "reason": reason,
                "createdAt": created_at,
                "updatedAt": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        amount = d.pop("amount")

        status = ListTransactionRefundsResponse200RefundsItemStatus(d.pop("status"))

        def _parse_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reason = _parse_reason(d.pop("reason"))

        created_at = d.pop("createdAt")

        def _parse_updated_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        updated_at = _parse_updated_at(d.pop("updatedAt"))

        list_transaction_refunds_response_200_refunds_item = cls(
            id=id,
            amount=amount,
            status=status,
            reason=reason,
            created_at=created_at,
            updated_at=updated_at,
        )

        return list_transaction_refunds_response_200_refunds_item

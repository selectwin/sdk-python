from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.capture_transaction_response_202_status import (
    CaptureTransactionResponse202Status,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CaptureTransactionResponse202")


@_attrs_define
class CaptureTransactionResponse202:
    """
    Attributes:
        transaction_id (str): Public identifier (tra_/trx_…)
        status (CaptureTransactionResponse202Status): Status of the charge after the action was accepted — the outcome
            arrives by webhook.
        accepted (bool): Always `true`: the action was accepted.
        refund_id (str | Unset): The refund this request opened (a refund only): find it in `GET
            /v1/transactions/{id}/refunds`.
    """

    transaction_id: str
    status: CaptureTransactionResponse202Status
    accepted: bool
    refund_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        transaction_id = self.transaction_id

        status = self.status.value

        accepted = self.accepted

        refund_id = self.refund_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "transactionId": transaction_id,
                "status": status,
                "accepted": accepted,
            }
        )
        if refund_id is not UNSET:
            field_dict["refundId"] = refund_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        transaction_id = d.pop("transactionId")

        status = CaptureTransactionResponse202Status(d.pop("status"))

        accepted = d.pop("accepted")

        refund_id = d.pop("refundId", UNSET)

        capture_transaction_response_202 = cls(
            transaction_id=transaction_id,
            status=status,
            accepted=accepted,
            refund_id=refund_id,
        )

        return capture_transaction_response_202

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.list_transaction_refunds_response_200_refunds_item import (
        ListTransactionRefundsResponse200RefundsItem,
    )


T = TypeVar("T", bound="ListTransactionRefundsResponse200")


@_attrs_define
class ListTransactionRefundsResponse200:
    """
    Attributes:
        transaction_id (str): Public identifier (tra_/trx_…)
        refunded_amount (int): How much of this charge was already refunded, in cents (the settled refunds).
        refundable_amount (int): How much can still be refunded now, in cents: the rest of the charge minus the settled
            refunds and the one in progress; 0 when the charge does not accept refunds.
        refunds (list[ListTransactionRefundsResponse200RefundsItem]): Every refund of the charge, oldest first.
    """

    transaction_id: str
    refunded_amount: int
    refundable_amount: int
    refunds: list[ListTransactionRefundsResponse200RefundsItem]

    def to_dict(self) -> dict[str, Any]:
        transaction_id = self.transaction_id

        refunded_amount = self.refunded_amount

        refundable_amount = self.refundable_amount

        refunds = []
        for refunds_item_data in self.refunds:
            refunds_item = refunds_item_data.to_dict()
            refunds.append(refunds_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "transactionId": transaction_id,
                "refundedAmount": refunded_amount,
                "refundableAmount": refundable_amount,
                "refunds": refunds,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_transaction_refunds_response_200_refunds_item import (
            ListTransactionRefundsResponse200RefundsItem,
        )

        d = dict(src_dict)
        transaction_id = d.pop("transactionId")

        refunded_amount = d.pop("refundedAmount")

        refundable_amount = d.pop("refundableAmount")

        refunds = []
        _refunds = d.pop("refunds")
        for refunds_item_data in _refunds:
            refunds_item = ListTransactionRefundsResponse200RefundsItem.from_dict(
                refunds_item_data
            )

            refunds.append(refunds_item)

        list_transaction_refunds_response_200 = cls(
            transaction_id=transaction_id,
            refunded_amount=refunded_amount,
            refundable_amount=refundable_amount,
            refunds=refunds,
        )

        return list_transaction_refunds_response_200

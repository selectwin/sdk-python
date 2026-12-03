from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.create_transaction_response_201_payment_group_type_0_method import (
    CreateTransactionResponse201PaymentGroupType0Method,
)
from ..models.create_transaction_response_201_payment_group_type_0_status import (
    CreateTransactionResponse201PaymentGroupType0Status,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateTransactionResponse201PaymentGroupType0")


@_attrs_define
class CreateTransactionResponse201PaymentGroupType0:
    """
    Attributes:
        id (str): Id of the order (the payment group).
        method (CreateTransactionResponse201PaymentGroupType0Method): `dualcredit` (two cards) or `creditpix` (card +
            Pix).
        status (CreateTransactionResponse201PaymentGroupType0Status): Status of the whole order — close the order by it,
            never by one part.
        leg_index (int): Position of this part in the order (0-based).
        leg_count (int): Number of parts in the order.
        is_primary (bool): Whether this is the primary part of the order.
        total_amount (int): Total of the order, in cents.
        transaction_ids (list[str] | Unset): The current charge of each part of the order, in part order (this one
            included).
    """

    id: str
    method: CreateTransactionResponse201PaymentGroupType0Method
    status: CreateTransactionResponse201PaymentGroupType0Status
    leg_index: int
    leg_count: int
    is_primary: bool
    total_amount: int
    transaction_ids: list[str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        method = self.method.value

        status = self.status.value

        leg_index = self.leg_index

        leg_count = self.leg_count

        is_primary = self.is_primary

        total_amount = self.total_amount

        transaction_ids: list[str] | Unset = UNSET
        if not isinstance(self.transaction_ids, Unset):
            transaction_ids = self.transaction_ids

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "method": method,
                "status": status,
                "legIndex": leg_index,
                "legCount": leg_count,
                "isPrimary": is_primary,
                "totalAmount": total_amount,
            }
        )
        if transaction_ids is not UNSET:
            field_dict["transactionIds"] = transaction_ids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        method = CreateTransactionResponse201PaymentGroupType0Method(d.pop("method"))

        status = CreateTransactionResponse201PaymentGroupType0Status(d.pop("status"))

        leg_index = d.pop("legIndex")

        leg_count = d.pop("legCount")

        is_primary = d.pop("isPrimary")

        total_amount = d.pop("totalAmount")

        transaction_ids = cast(list[str], d.pop("transactionIds", UNSET))

        create_transaction_response_201_payment_group_type_0 = cls(
            id=id,
            method=method,
            status=status,
            leg_index=leg_index,
            leg_count=leg_count,
            is_primary=is_primary,
            total_amount=total_amount,
            transaction_ids=transaction_ids,
        )

        return create_transaction_response_201_payment_group_type_0

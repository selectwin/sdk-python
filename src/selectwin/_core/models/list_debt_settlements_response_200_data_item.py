from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.list_debt_settlements_response_200_data_item_currency import (
    ListDebtSettlementsResponse200DataItemCurrency,
)
from ..models.list_debt_settlements_response_200_data_item_object import (
    ListDebtSettlementsResponse200DataItemObject,
)
from ..models.list_debt_settlements_response_200_data_item_status import (
    ListDebtSettlementsResponse200DataItemStatus,
)

if TYPE_CHECKING:
    from ..models.list_debt_settlements_response_200_data_item_pix_type_0 import (
        ListDebtSettlementsResponse200DataItemPixType0,
    )


T = TypeVar("T", bound="ListDebtSettlementsResponse200DataItem")


@_attrs_define
class ListDebtSettlementsResponse200DataItem:
    """
    Attributes:
        object_ (ListDebtSettlementsResponse200DataItemObject): Always `debt_settlement`.
        id (str): Public id of the settlement.
        status (ListDebtSettlementsResponse200DataItemStatus): `pending` (Pix open), `paid`, `expired` (unpaid) or
            `refunded`.
        owed_at_issuance (int): What was owed when the Pix was issued, in cents.
        amount (int): Amount of the Pix, in cents.
        paid_amount (int | None): What was paid, in cents; `null` until paid. What exceeds the debt becomes available
            balance.
        refunded_amount (int): What was refunded of it, in cents.
        currency (ListDebtSettlementsResponse200DataItemCurrency): Always `BRL`.
        pix (ListDebtSettlementsResponse200DataItemPixType0 | None): The Pix to pay — only while `pending`.
        expires_at (None | str): When the Pix expires.
        paid_at (None | str): When it was paid; `null` until then.
        created_at (str): When the resource was created (ISO 8601, UTC).
    """

    object_: ListDebtSettlementsResponse200DataItemObject
    id: str
    status: ListDebtSettlementsResponse200DataItemStatus
    owed_at_issuance: int
    amount: int
    paid_amount: int | None
    refunded_amount: int
    currency: ListDebtSettlementsResponse200DataItemCurrency
    pix: ListDebtSettlementsResponse200DataItemPixType0 | None
    expires_at: None | str
    paid_at: None | str
    created_at: str

    def to_dict(self) -> dict[str, Any]:
        from ..models.list_debt_settlements_response_200_data_item_pix_type_0 import (
            ListDebtSettlementsResponse200DataItemPixType0,
        )

        object_ = self.object_.value

        id = self.id

        status = self.status.value

        owed_at_issuance = self.owed_at_issuance

        amount = self.amount

        paid_amount: int | None
        paid_amount = self.paid_amount

        refunded_amount = self.refunded_amount

        currency = self.currency.value

        pix: dict[str, Any] | None
        if isinstance(self.pix, ListDebtSettlementsResponse200DataItemPixType0):
            pix = self.pix.to_dict()
        else:
            pix = self.pix

        expires_at: None | str
        expires_at = self.expires_at

        paid_at: None | str
        paid_at = self.paid_at

        created_at = self.created_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "object": object_,
                "id": id,
                "status": status,
                "owedAtIssuance": owed_at_issuance,
                "amount": amount,
                "paidAmount": paid_amount,
                "refundedAmount": refunded_amount,
                "currency": currency,
                "pix": pix,
                "expiresAt": expires_at,
                "paidAt": paid_at,
                "createdAt": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_debt_settlements_response_200_data_item_pix_type_0 import (
            ListDebtSettlementsResponse200DataItemPixType0,
        )

        d = dict(src_dict)
        object_ = ListDebtSettlementsResponse200DataItemObject(d.pop("object"))

        id = d.pop("id")

        status = ListDebtSettlementsResponse200DataItemStatus(d.pop("status"))

        owed_at_issuance = d.pop("owedAtIssuance")

        amount = d.pop("amount")

        def _parse_paid_amount(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        paid_amount = _parse_paid_amount(d.pop("paidAmount"))

        refunded_amount = d.pop("refundedAmount")

        currency = ListDebtSettlementsResponse200DataItemCurrency(d.pop("currency"))

        def _parse_pix(
            data: object,
        ) -> ListDebtSettlementsResponse200DataItemPixType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                pix_type_0 = ListDebtSettlementsResponse200DataItemPixType0.from_dict(
                    data
                )

                return pix_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ListDebtSettlementsResponse200DataItemPixType0 | None, data)

        pix = _parse_pix(d.pop("pix"))

        def _parse_expires_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        expires_at = _parse_expires_at(d.pop("expiresAt"))

        def _parse_paid_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        paid_at = _parse_paid_at(d.pop("paidAt"))

        created_at = d.pop("createdAt")

        list_debt_settlements_response_200_data_item = cls(
            object_=object_,
            id=id,
            status=status,
            owed_at_issuance=owed_at_issuance,
            amount=amount,
            paid_amount=paid_amount,
            refunded_amount=refunded_amount,
            currency=currency,
            pix=pix,
            expires_at=expires_at,
            paid_at=paid_at,
            created_at=created_at,
        )

        return list_debt_settlements_response_200_data_item

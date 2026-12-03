from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_transaction_body_payment_billet_billing_instructions_discounts_item_mode import (
    CreateTransactionBodyPaymentBilletBillingInstructionsDiscountsItemMode,
)
from ..types import UNSET, Unset

T = TypeVar(
    "T", bound="CreateTransactionBodyPaymentBilletBillingInstructionsDiscountsItem"
)


@_attrs_define
class CreateTransactionBodyPaymentBilletBillingInstructionsDiscountsItem:
    """Early-payment discount (desconto).

    Attributes:
        mode (CreateTransactionBodyPaymentBilletBillingInstructionsDiscountsItemMode | Unset): `fixed` (an amount) or
            `percentage` (of the boleto). Default:
            CreateTransactionBodyPaymentBilletBillingInstructionsDiscountsItemMode.FIXED.
        amount (int | Unset): The discount, in cents (`mode=fixed`). Must be below the charge amount.
        percentage (float | Unset): The discount, as a percentage of the boleto (`mode=percentage`), below 100.
        days_before_due (int | Unset): Days before the due date until which the discount applies (0 = until the due
            date). Default: 0.
    """

    mode: (
        CreateTransactionBodyPaymentBilletBillingInstructionsDiscountsItemMode | Unset
    ) = CreateTransactionBodyPaymentBilletBillingInstructionsDiscountsItemMode.FIXED
    amount: int | Unset = UNSET
    percentage: float | Unset = UNSET
    days_before_due: int | Unset = 0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        mode: str | Unset = UNSET
        if not isinstance(self.mode, Unset):
            mode = self.mode.value

        amount = self.amount

        percentage = self.percentage

        days_before_due = self.days_before_due

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if mode is not UNSET:
            field_dict["mode"] = mode
        if amount is not UNSET:
            field_dict["amount"] = amount
        if percentage is not UNSET:
            field_dict["percentage"] = percentage
        if days_before_due is not UNSET:
            field_dict["daysBeforeDue"] = days_before_due

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _mode = d.pop("mode", UNSET)
        mode: (
            CreateTransactionBodyPaymentBilletBillingInstructionsDiscountsItemMode
            | Unset
        )
        if isinstance(_mode, Unset):
            mode = UNSET
        else:
            mode = (
                CreateTransactionBodyPaymentBilletBillingInstructionsDiscountsItemMode(
                    _mode
                )
            )

        amount = d.pop("amount", UNSET)

        percentage = d.pop("percentage", UNSET)

        days_before_due = d.pop("daysBeforeDue", UNSET)

        create_transaction_body_payment_billet_billing_instructions_discounts_item = (
            cls(
                mode=mode,
                amount=amount,
                percentage=percentage,
                days_before_due=days_before_due,
            )
        )

        create_transaction_body_payment_billet_billing_instructions_discounts_item.additional_properties = d
        return (
            create_transaction_body_payment_billet_billing_instructions_discounts_item
        )

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties

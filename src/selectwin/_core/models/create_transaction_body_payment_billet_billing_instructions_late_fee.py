from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_transaction_body_payment_billet_billing_instructions_late_fee_mode import (
    CreateTransactionBodyPaymentBilletBillingInstructionsLateFeeMode,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateTransactionBodyPaymentBilletBillingInstructionsLateFee")


@_attrs_define
class CreateTransactionBodyPaymentBilletBillingInstructionsLateFee:
    """Late fee (multa) after the due date.

    Attributes:
        mode (CreateTransactionBodyPaymentBilletBillingInstructionsLateFeeMode | Unset): `fixed` (an amount) or
            `percentage` (of the boleto). Default: CreateTransactionBodyPaymentBilletBillingInstructionsLateFeeMode.FIXED.
        amount (int | Unset): The late fee, in cents (`mode=fixed`).
        percentage (float | Unset): The late fee, as a percentage of the boleto (`mode=percentage`).
        start_days (int | Unset): Days after the due date before the fee applies (0 = from the due date).
    """

    mode: CreateTransactionBodyPaymentBilletBillingInstructionsLateFeeMode | Unset = (
        CreateTransactionBodyPaymentBilletBillingInstructionsLateFeeMode.FIXED
    )
    amount: int | Unset = UNSET
    percentage: float | Unset = UNSET
    start_days: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        mode: str | Unset = UNSET
        if not isinstance(self.mode, Unset):
            mode = self.mode.value

        amount = self.amount

        percentage = self.percentage

        start_days = self.start_days

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if mode is not UNSET:
            field_dict["mode"] = mode
        if amount is not UNSET:
            field_dict["amount"] = amount
        if percentage is not UNSET:
            field_dict["percentage"] = percentage
        if start_days is not UNSET:
            field_dict["startDays"] = start_days

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _mode = d.pop("mode", UNSET)
        mode: CreateTransactionBodyPaymentBilletBillingInstructionsLateFeeMode | Unset
        if isinstance(_mode, Unset):
            mode = UNSET
        else:
            mode = CreateTransactionBodyPaymentBilletBillingInstructionsLateFeeMode(
                _mode
            )

        amount = d.pop("amount", UNSET)

        percentage = d.pop("percentage", UNSET)

        start_days = d.pop("startDays", UNSET)

        create_transaction_body_payment_billet_billing_instructions_late_fee = cls(
            mode=mode,
            amount=amount,
            percentage=percentage,
            start_days=start_days,
        )

        create_transaction_body_payment_billet_billing_instructions_late_fee.additional_properties = d
        return create_transaction_body_payment_billet_billing_instructions_late_fee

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

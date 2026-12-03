from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_transaction_body_payment_billet_billing_instructions import (
        CreateTransactionBodyPaymentBilletBillingInstructions,
    )


T = TypeVar("T", bound="CreateTransactionBodyPaymentBillet")


@_attrs_define
class CreateTransactionBodyPaymentBillet:
    """Boleto options.

    Attributes:
        expires_in_days (int | Unset): Days until the boleto is due (default from your account settings).
        billing_instructions (CreateTransactionBodyPaymentBilletBillingInstructions | Unset): Late fee, interest and
            early-payment discounts of the boleto.
    """

    expires_in_days: int | Unset = UNSET
    billing_instructions: (
        CreateTransactionBodyPaymentBilletBillingInstructions | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        expires_in_days = self.expires_in_days

        billing_instructions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.billing_instructions, Unset):
            billing_instructions = self.billing_instructions.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if expires_in_days is not UNSET:
            field_dict["expiresInDays"] = expires_in_days
        if billing_instructions is not UNSET:
            field_dict["billingInstructions"] = billing_instructions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_transaction_body_payment_billet_billing_instructions import (
            CreateTransactionBodyPaymentBilletBillingInstructions,
        )

        d = dict(src_dict)
        expires_in_days = d.pop("expiresInDays", UNSET)

        _billing_instructions = d.pop("billingInstructions", UNSET)
        billing_instructions: (
            CreateTransactionBodyPaymentBilletBillingInstructions | Unset
        )
        if isinstance(_billing_instructions, Unset):
            billing_instructions = UNSET
        else:
            billing_instructions = (
                CreateTransactionBodyPaymentBilletBillingInstructions.from_dict(
                    _billing_instructions
                )
            )

        create_transaction_body_payment_billet = cls(
            expires_in_days=expires_in_days,
            billing_instructions=billing_instructions,
        )

        create_transaction_body_payment_billet.additional_properties = d
        return create_transaction_body_payment_billet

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

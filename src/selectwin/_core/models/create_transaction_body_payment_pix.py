from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_transaction_body_payment_pix_billing_instructions import (
        CreateTransactionBodyPaymentPixBillingInstructions,
    )


T = TypeVar("T", bound="CreateTransactionBodyPaymentPix")


@_attrs_define
class CreateTransactionBodyPaymentPix:
    """Pix options.

    Attributes:
        expires_in_minutes (int | Unset): How long the QR code stays payable, in minutes (default from your account
            settings).
        expires_in_days (int | Unset): Present = a dated Pix (due in this many days, like a boleto) instead of the
            immediate QR code.
        billing_instructions (CreateTransactionBodyPaymentPixBillingInstructions | Unset): Not available on a dated Pix:
            early-payment discounts are refused (422 billingDiscountNotAvailable). Late fee and interest are not supported
            on Pix.
    """

    expires_in_minutes: int | Unset = UNSET
    expires_in_days: int | Unset = UNSET
    billing_instructions: CreateTransactionBodyPaymentPixBillingInstructions | Unset = (
        UNSET
    )
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        expires_in_minutes = self.expires_in_minutes

        expires_in_days = self.expires_in_days

        billing_instructions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.billing_instructions, Unset):
            billing_instructions = self.billing_instructions.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if expires_in_minutes is not UNSET:
            field_dict["expiresInMinutes"] = expires_in_minutes
        if expires_in_days is not UNSET:
            field_dict["expiresInDays"] = expires_in_days
        if billing_instructions is not UNSET:
            field_dict["billingInstructions"] = billing_instructions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_transaction_body_payment_pix_billing_instructions import (
            CreateTransactionBodyPaymentPixBillingInstructions,
        )

        d = dict(src_dict)
        expires_in_minutes = d.pop("expiresInMinutes", UNSET)

        expires_in_days = d.pop("expiresInDays", UNSET)

        _billing_instructions = d.pop("billingInstructions", UNSET)
        billing_instructions: CreateTransactionBodyPaymentPixBillingInstructions | Unset
        if isinstance(_billing_instructions, Unset):
            billing_instructions = UNSET
        else:
            billing_instructions = (
                CreateTransactionBodyPaymentPixBillingInstructions.from_dict(
                    _billing_instructions
                )
            )

        create_transaction_body_payment_pix = cls(
            expires_in_minutes=expires_in_minutes,
            expires_in_days=expires_in_days,
            billing_instructions=billing_instructions,
        )

        create_transaction_body_payment_pix.additional_properties = d
        return create_transaction_body_payment_pix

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

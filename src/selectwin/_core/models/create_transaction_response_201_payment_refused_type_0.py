from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.create_transaction_response_201_payment_refused_type_0_category import (
    CreateTransactionResponse201PaymentRefusedType0Category,
)
from ..models.create_transaction_response_201_payment_refused_type_0_code import (
    CreateTransactionResponse201PaymentRefusedType0Code,
)
from ..models.create_transaction_response_201_payment_refused_type_0_type import (
    CreateTransactionResponse201PaymentRefusedType0Type,
)

T = TypeVar("T", bound="CreateTransactionResponse201PaymentRefusedType0")


@_attrs_define
class CreateTransactionResponse201PaymentRefusedType0:
    """Why the charge was refused, in the Selectwin vocabulary — never the payment provider text.

    Attributes:
        code (CreateTransactionResponse201PaymentRefusedType0Code): Stable refusal code — the value to key on.
        type_ (CreateTransactionResponse201PaymentRefusedType0Type): Error family: `cardError`, `invalidRequestError` or
            `processingError`.
        category (CreateTransactionResponse201PaymentRefusedType0Category): `payment`, `validation`, `businessRule` or
            `processing`.
        message (str): Technical message (English).
        display_message (str): Message safe to show the buyer (pt-BR).
        reversible (bool): Whether the buyer can try again (e.g. with another card).
    """

    code: CreateTransactionResponse201PaymentRefusedType0Code
    type_: CreateTransactionResponse201PaymentRefusedType0Type
    category: CreateTransactionResponse201PaymentRefusedType0Category
    message: str
    display_message: str
    reversible: bool

    def to_dict(self) -> dict[str, Any]:
        code = self.code.value

        type_ = self.type_.value

        category = self.category.value

        message = self.message

        display_message = self.display_message

        reversible = self.reversible

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "code": code,
                "type": type_,
                "category": category,
                "message": message,
                "displayMessage": display_message,
                "reversible": reversible,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = CreateTransactionResponse201PaymentRefusedType0Code(d.pop("code"))

        type_ = CreateTransactionResponse201PaymentRefusedType0Type(d.pop("type"))

        category = CreateTransactionResponse201PaymentRefusedType0Category(
            d.pop("category")
        )

        message = d.pop("message")

        display_message = d.pop("displayMessage")

        reversible = d.pop("reversible")

        create_transaction_response_201_payment_refused_type_0 = cls(
            code=code,
            type_=type_,
            category=category,
            message=message,
            display_message=display_message,
            reversible=reversible,
        )

        return create_transaction_response_201_payment_refused_type_0

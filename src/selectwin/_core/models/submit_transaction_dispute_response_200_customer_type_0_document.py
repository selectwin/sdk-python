from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="SubmitTransactionDisputeResponse200CustomerType0Document")


@_attrs_define
class SubmitTransactionDisputeResponse200CustomerType0Document:
    """Buyer document.

    Attributes:
        type_ (None | str): Document type; `null` when none.
        number (None | str): Document number (digits for CPF/CNPJ); `null` when none.
    """

    type_: None | str
    number: None | str

    def to_dict(self) -> dict[str, Any]:
        type_: None | str
        type_ = self.type_

        number: None | str
        number = self.number

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
                "number": number,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_type_(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        type_ = _parse_type_(d.pop("type"))

        def _parse_number(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        number = _parse_number(d.pop("number"))

        submit_transaction_dispute_response_200_customer_type_0_document = cls(
            type_=type_,
            number=number,
        )

        return submit_transaction_dispute_response_200_customer_type_0_document

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.create_customer_response_201_document_type_0_type_type_0 import (
    CreateCustomerResponse201DocumentType0TypeType0,
)

T = TypeVar("T", bound="CreateCustomerResponse201DocumentType0")


@_attrs_define
class CreateCustomerResponse201DocumentType0:
    """
    Attributes:
        type_ (CreateCustomerResponse201DocumentType0TypeType0 | None): Document type; `null` when none.
        number (None | str): Document number (digits for CPF/CNPJ); `null` when none.
    """

    type_: CreateCustomerResponse201DocumentType0TypeType0 | None
    number: None | str

    def to_dict(self) -> dict[str, Any]:
        type_: None | str
        if isinstance(self.type_, CreateCustomerResponse201DocumentType0TypeType0):
            type_ = self.type_.value
        else:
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

        def _parse_type_(
            data: object,
        ) -> CreateCustomerResponse201DocumentType0TypeType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                type_type_0 = CreateCustomerResponse201DocumentType0TypeType0(data)

                return type_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateCustomerResponse201DocumentType0TypeType0 | None, data)

        type_ = _parse_type_(d.pop("type"))

        def _parse_number(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        number = _parse_number(d.pop("number"))

        create_customer_response_201_document_type_0 = cls(
            type_=type_,
            number=number,
        )

        return create_customer_response_201_document_type_0

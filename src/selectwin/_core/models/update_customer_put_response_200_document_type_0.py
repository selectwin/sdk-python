from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.update_customer_put_response_200_document_type_0_type_type_0 import (
    UpdateCustomerPutResponse200DocumentType0TypeType0,
)

T = TypeVar("T", bound="UpdateCustomerPutResponse200DocumentType0")


@_attrs_define
class UpdateCustomerPutResponse200DocumentType0:
    """
    Attributes:
        type_ (None | UpdateCustomerPutResponse200DocumentType0TypeType0): Document type; `null` when none.
        number (None | str): Document number (digits for CPF/CNPJ); `null` when none.
    """

    type_: None | UpdateCustomerPutResponse200DocumentType0TypeType0
    number: None | str

    def to_dict(self) -> dict[str, Any]:
        type_: None | str
        if isinstance(self.type_, UpdateCustomerPutResponse200DocumentType0TypeType0):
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
        ) -> None | UpdateCustomerPutResponse200DocumentType0TypeType0:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                type_type_0 = UpdateCustomerPutResponse200DocumentType0TypeType0(data)

                return type_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UpdateCustomerPutResponse200DocumentType0TypeType0, data)

        type_ = _parse_type_(d.pop("type"))

        def _parse_number(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        number = _parse_number(d.pop("number"))

        update_customer_put_response_200_document_type_0 = cls(
            type_=type_,
            number=number,
        )

        return update_customer_put_response_200_document_type_0

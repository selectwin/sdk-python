from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="ListDebtSettlementsResponse200DataItemPixType0")


@_attrs_define
class ListDebtSettlementsResponse200DataItemPixType0:
    """
    Attributes:
        qr_code_emv (None | str): Pix copy-and-paste code.
    """

    qr_code_emv: None | str

    def to_dict(self) -> dict[str, Any]:
        qr_code_emv: None | str
        qr_code_emv = self.qr_code_emv

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "qrCodeEmv": qr_code_emv,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_qr_code_emv(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        qr_code_emv = _parse_qr_code_emv(d.pop("qrCodeEmv"))

        list_debt_settlements_response_200_data_item_pix_type_0 = cls(
            qr_code_emv=qr_code_emv,
        )

        return list_debt_settlements_response_200_data_item_pix_type_0

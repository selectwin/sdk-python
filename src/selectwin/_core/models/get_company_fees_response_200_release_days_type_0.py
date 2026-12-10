from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="GetCompanyFeesResponse200ReleaseDaysType0")


@_attrs_define
class GetCompanyFeesResponse200ReleaseDaysType0:
    """
    Attributes:
        pix (float):
        credit (float):
        boleto (float):
        debit (float):
    """

    pix: float
    credit: float
    boleto: float
    debit: float

    def to_dict(self) -> dict[str, Any]:
        pix = self.pix

        credit = self.credit

        boleto = self.boleto

        debit = self.debit

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "pix": pix,
                "credit": credit,
                "boleto": boleto,
                "debit": debit,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        pix = d.pop("pix")

        credit = d.pop("credit")

        boleto = d.pop("boleto")

        debit = d.pop("debit")

        get_company_fees_response_200_release_days_type_0 = cls(
            pix=pix,
            credit=credit,
            boleto=boleto,
            debit=debit,
        )

        return get_company_fees_response_200_release_days_type_0

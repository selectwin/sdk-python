from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="SubmitKycStep5Response200CompanyLegalRepresentativeType0")


@_attrs_define
class SubmitKycStep5Response200CompanyLegalRepresentativeType0:
    """
    Attributes:
        first_name (None | str): First name.
        last_name (None | str): Last name.
        document (None | str): CPF, masked unless revealed.
        birth_year (int | None): Year of birth.
        birth_date (None | str): Date of birth (`YYYY-MM-DD`); `null` when masked.
        redacted (bool): Whether the fields are masked.
    """

    first_name: None | str
    last_name: None | str
    document: None | str
    birth_year: int | None
    birth_date: None | str
    redacted: bool

    def to_dict(self) -> dict[str, Any]:
        first_name: None | str
        first_name = self.first_name

        last_name: None | str
        last_name = self.last_name

        document: None | str
        document = self.document

        birth_year: int | None
        birth_year = self.birth_year

        birth_date: None | str
        birth_date = self.birth_date

        redacted = self.redacted

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "firstName": first_name,
                "lastName": last_name,
                "document": document,
                "birthYear": birth_year,
                "birthDate": birth_date,
                "redacted": redacted,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_first_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        first_name = _parse_first_name(d.pop("firstName"))

        def _parse_last_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        last_name = _parse_last_name(d.pop("lastName"))

        def _parse_document(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        document = _parse_document(d.pop("document"))

        def _parse_birth_year(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        birth_year = _parse_birth_year(d.pop("birthYear"))

        def _parse_birth_date(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        birth_date = _parse_birth_date(d.pop("birthDate"))

        redacted = d.pop("redacted")

        submit_kyc_step_5_response_200_company_legal_representative_type_0 = cls(
            first_name=first_name,
            last_name=last_name,
            document=document,
            birth_year=birth_year,
            birth_date=birth_date,
            redacted=redacted,
        )

        return submit_kyc_step_5_response_200_company_legal_representative_type_0

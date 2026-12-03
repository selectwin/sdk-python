from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.submit_transaction_dispute_response_200_customer_type_0_document import (
        SubmitTransactionDisputeResponse200CustomerType0Document,
    )
    from ..models.submit_transaction_dispute_response_200_customer_type_0_telephone import (
        SubmitTransactionDisputeResponse200CustomerType0Telephone,
    )


T = TypeVar("T", bound="SubmitTransactionDisputeResponse200CustomerType0")


@_attrs_define
class SubmitTransactionDisputeResponse200CustomerType0:
    """
    Attributes:
        id (str): Public identifier (cus_…)
        first_name (None | str): First name.
        last_name (None | str): Last name.
        email (None | str): E-mail address; `null` when none.
        birthdate (None | str): Birth date (`YYYY-MM-DD`); `null` when unknown.
        gender (None | str): Gender (`male`, `female`, `other`); `null` when unknown.
        document (SubmitTransactionDisputeResponse200CustomerType0Document): Buyer document.
        telephone (SubmitTransactionDisputeResponse200CustomerType0Telephone): Buyer phone, in parts.
        available (bool | None): Whether the customer is active and can be charged.
        delinquent (bool | None): Whether the customer has overdue payments.
        external_reference (None | str): Your own identifier for this customer; `null` when none.
        updated_at (None | str):
        created_at (None | str):
        additional_emails (Any | None | Unset): Other e-mail addresses of the buyer; `null` when none.
        metadata (Any | None | Unset): Your key-value metadata; `null` when none.
    """

    id: str
    first_name: None | str
    last_name: None | str
    email: None | str
    birthdate: None | str
    gender: None | str
    document: SubmitTransactionDisputeResponse200CustomerType0Document
    telephone: SubmitTransactionDisputeResponse200CustomerType0Telephone
    available: bool | None
    delinquent: bool | None
    external_reference: None | str
    updated_at: None | str
    created_at: None | str
    additional_emails: Any | None | Unset = UNSET
    metadata: Any | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        first_name: None | str
        first_name = self.first_name

        last_name: None | str
        last_name = self.last_name

        email: None | str
        email = self.email

        birthdate: None | str
        birthdate = self.birthdate

        gender: None | str
        gender = self.gender

        document = self.document.to_dict()

        telephone = self.telephone.to_dict()

        available: bool | None
        available = self.available

        delinquent: bool | None
        delinquent = self.delinquent

        external_reference: None | str
        external_reference = self.external_reference

        updated_at: None | str
        updated_at = self.updated_at

        created_at: None | str
        created_at = self.created_at

        additional_emails: Any | None | Unset
        if isinstance(self.additional_emails, Unset):
            additional_emails = UNSET
        else:
            additional_emails = self.additional_emails

        metadata: Any | None | Unset
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        else:
            metadata = self.metadata

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "firstName": first_name,
                "lastName": last_name,
                "email": email,
                "birthdate": birthdate,
                "gender": gender,
                "document": document,
                "telephone": telephone,
                "available": available,
                "delinquent": delinquent,
                "externalReference": external_reference,
                "updatedAt": updated_at,
                "createdAt": created_at,
            }
        )
        if additional_emails is not UNSET:
            field_dict["additionalEmails"] = additional_emails
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.submit_transaction_dispute_response_200_customer_type_0_document import (
            SubmitTransactionDisputeResponse200CustomerType0Document,
        )
        from ..models.submit_transaction_dispute_response_200_customer_type_0_telephone import (
            SubmitTransactionDisputeResponse200CustomerType0Telephone,
        )

        d = dict(src_dict)
        id = d.pop("id")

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

        def _parse_email(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        email = _parse_email(d.pop("email"))

        def _parse_birthdate(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        birthdate = _parse_birthdate(d.pop("birthdate"))

        def _parse_gender(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        gender = _parse_gender(d.pop("gender"))

        document = SubmitTransactionDisputeResponse200CustomerType0Document.from_dict(
            d.pop("document")
        )

        telephone = SubmitTransactionDisputeResponse200CustomerType0Telephone.from_dict(
            d.pop("telephone")
        )

        def _parse_available(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        available = _parse_available(d.pop("available"))

        def _parse_delinquent(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        delinquent = _parse_delinquent(d.pop("delinquent"))

        def _parse_external_reference(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_reference = _parse_external_reference(d.pop("externalReference"))

        def _parse_updated_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        updated_at = _parse_updated_at(d.pop("updatedAt"))

        def _parse_created_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        created_at = _parse_created_at(d.pop("createdAt"))

        def _parse_additional_emails(data: object) -> Any | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Any | None | Unset, data)

        additional_emails = _parse_additional_emails(d.pop("additionalEmails", UNSET))

        def _parse_metadata(data: object) -> Any | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Any | None | Unset, data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))

        submit_transaction_dispute_response_200_customer_type_0 = cls(
            id=id,
            first_name=first_name,
            last_name=last_name,
            email=email,
            birthdate=birthdate,
            gender=gender,
            document=document,
            telephone=telephone,
            available=available,
            delinquent=delinquent,
            external_reference=external_reference,
            updated_at=updated_at,
            created_at=created_at,
            additional_emails=additional_emails,
            metadata=metadata,
        )

        return submit_transaction_dispute_response_200_customer_type_0

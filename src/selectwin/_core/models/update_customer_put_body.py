from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.update_customer_put_body_gender import UpdateCustomerPutBodyGender
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_customer_put_body_document import UpdateCustomerPutBodyDocument
    from ..models.update_customer_put_body_metadata import UpdateCustomerPutBodyMetadata
    from ..models.update_customer_put_body_telephone import (
        UpdateCustomerPutBodyTelephone,
    )


T = TypeVar("T", bound="UpdateCustomerPutBody")


@_attrs_define
class UpdateCustomerPutBody:
    """
    Attributes:
        first_name (str | Unset): First name.
        last_name (str | Unset): Last name.
        email (str | Unset): E-mail address of the buyer.
        document (UpdateCustomerPutBodyDocument | Unset): Buyer document (CPF, CNPJ or passport). Both parts are
            optional: it can be sent later, or with the charge.
        telephone (UpdateCustomerPutBodyTelephone | Unset): Buyer phone, in parts. Each part is optional; `line` is the
            whole number.
        external_reference (str | Unset): Your own identifier for this customer (free text, echoed back).
        gender (UpdateCustomerPutBodyGender | Unset): Gender: `male`, `female` or `other`.
        birthdate (str | Unset): Birth date, `YYYY-MM-DD`.
        additional_emails (list[str] | Unset): Other e-mail addresses of the buyer (up to 20).
        metadata (UpdateCustomerPutBodyMetadata | Unset): Free JSON object — at most 50 keys, keys up to 40 characters,
            each value up to 500 characters (its JSON, when not a string), the whole object up to 8192 bytes as JSON.
    """

    first_name: str | Unset = UNSET
    last_name: str | Unset = UNSET
    email: str | Unset = UNSET
    document: UpdateCustomerPutBodyDocument | Unset = UNSET
    telephone: UpdateCustomerPutBodyTelephone | Unset = UNSET
    external_reference: str | Unset = UNSET
    gender: UpdateCustomerPutBodyGender | Unset = UNSET
    birthdate: str | Unset = UNSET
    additional_emails: list[str] | Unset = UNSET
    metadata: UpdateCustomerPutBodyMetadata | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        first_name = self.first_name

        last_name = self.last_name

        email = self.email

        document: dict[str, Any] | Unset = UNSET
        if not isinstance(self.document, Unset):
            document = self.document.to_dict()

        telephone: dict[str, Any] | Unset = UNSET
        if not isinstance(self.telephone, Unset):
            telephone = self.telephone.to_dict()

        external_reference = self.external_reference

        gender: str | Unset = UNSET
        if not isinstance(self.gender, Unset):
            gender = self.gender.value

        birthdate = self.birthdate

        additional_emails: list[str] | Unset = UNSET
        if not isinstance(self.additional_emails, Unset):
            additional_emails = self.additional_emails

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if first_name is not UNSET:
            field_dict["firstName"] = first_name
        if last_name is not UNSET:
            field_dict["lastName"] = last_name
        if email is not UNSET:
            field_dict["email"] = email
        if document is not UNSET:
            field_dict["document"] = document
        if telephone is not UNSET:
            field_dict["telephone"] = telephone
        if external_reference is not UNSET:
            field_dict["externalReference"] = external_reference
        if gender is not UNSET:
            field_dict["gender"] = gender
        if birthdate is not UNSET:
            field_dict["birthdate"] = birthdate
        if additional_emails is not UNSET:
            field_dict["additionalEmails"] = additional_emails
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_customer_put_body_document import (
            UpdateCustomerPutBodyDocument,
        )
        from ..models.update_customer_put_body_metadata import (
            UpdateCustomerPutBodyMetadata,
        )
        from ..models.update_customer_put_body_telephone import (
            UpdateCustomerPutBodyTelephone,
        )

        d = dict(src_dict)
        first_name = d.pop("firstName", UNSET)

        last_name = d.pop("lastName", UNSET)

        email = d.pop("email", UNSET)

        _document = d.pop("document", UNSET)
        document: UpdateCustomerPutBodyDocument | Unset
        if isinstance(_document, Unset):
            document = UNSET
        else:
            document = UpdateCustomerPutBodyDocument.from_dict(_document)

        _telephone = d.pop("telephone", UNSET)
        telephone: UpdateCustomerPutBodyTelephone | Unset
        if isinstance(_telephone, Unset):
            telephone = UNSET
        else:
            telephone = UpdateCustomerPutBodyTelephone.from_dict(_telephone)

        external_reference = d.pop("externalReference", UNSET)

        _gender = d.pop("gender", UNSET)
        gender: UpdateCustomerPutBodyGender | Unset
        if isinstance(_gender, Unset):
            gender = UNSET
        else:
            gender = UpdateCustomerPutBodyGender(_gender)

        birthdate = d.pop("birthdate", UNSET)

        additional_emails = cast(list[str], d.pop("additionalEmails", UNSET))

        _metadata = d.pop("metadata", UNSET)
        metadata: UpdateCustomerPutBodyMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = UpdateCustomerPutBodyMetadata.from_dict(_metadata)

        update_customer_put_body = cls(
            first_name=first_name,
            last_name=last_name,
            email=email,
            document=document,
            telephone=telephone,
            external_reference=external_reference,
            gender=gender,
            birthdate=birthdate,
            additional_emails=additional_emails,
            metadata=metadata,
        )

        update_customer_put_body.additional_properties = d
        return update_customer_put_body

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

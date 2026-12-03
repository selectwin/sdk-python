from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.get_sub_account_onboarding_response_200_documents_document_type_type_0 import (
    GetSubAccountOnboardingResponse200DocumentsDocumentTypeType0,
)

if TYPE_CHECKING:
    from ..models.get_sub_account_onboarding_response_200_documents_requirements_item import (
        GetSubAccountOnboardingResponse200DocumentsRequirementsItem,
    )


T = TypeVar("T", bound="GetSubAccountOnboardingResponse200Documents")


@_attrs_define
class GetSubAccountOnboardingResponse200Documents:
    """The KYC documents of the sub-account.

    Attributes:
        document_type (GetSubAccountOnboardingResponse200DocumentsDocumentTypeType0 | None): Whether the seller
            registers as a person (`cpf`) or a company (`cnpj`); `null` before step 1.
        complete (bool): Whether every required document was accepted.
        requirements (list[GetSubAccountOnboardingResponse200DocumentsRequirementsItem]): What step 3 must deliver, and
            where each requirement stands.
    """

    document_type: GetSubAccountOnboardingResponse200DocumentsDocumentTypeType0 | None
    complete: bool
    requirements: list[GetSubAccountOnboardingResponse200DocumentsRequirementsItem]

    def to_dict(self) -> dict[str, Any]:
        document_type: None | str
        if isinstance(
            self.document_type,
            GetSubAccountOnboardingResponse200DocumentsDocumentTypeType0,
        ):
            document_type = self.document_type.value
        else:
            document_type = self.document_type

        complete = self.complete

        requirements = []
        for requirements_item_data in self.requirements:
            requirements_item = requirements_item_data.to_dict()
            requirements.append(requirements_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "documentType": document_type,
                "complete": complete,
                "requirements": requirements,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_sub_account_onboarding_response_200_documents_requirements_item import (
            GetSubAccountOnboardingResponse200DocumentsRequirementsItem,
        )

        d = dict(src_dict)

        def _parse_document_type(
            data: object,
        ) -> GetSubAccountOnboardingResponse200DocumentsDocumentTypeType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                document_type_type_0 = (
                    GetSubAccountOnboardingResponse200DocumentsDocumentTypeType0(data)
                )

                return document_type_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetSubAccountOnboardingResponse200DocumentsDocumentTypeType0 | None,
                data,
            )

        document_type = _parse_document_type(d.pop("documentType"))

        complete = d.pop("complete")

        requirements = []
        _requirements = d.pop("requirements")
        for requirements_item_data in _requirements:
            requirements_item = (
                GetSubAccountOnboardingResponse200DocumentsRequirementsItem.from_dict(
                    requirements_item_data
                )
            )

            requirements.append(requirements_item)

        get_sub_account_onboarding_response_200_documents = cls(
            document_type=document_type,
            complete=complete,
            requirements=requirements,
        )

        return get_sub_account_onboarding_response_200_documents

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.get_kyc_document_requirements_response_200_document_type_type_0 import (
    GetKycDocumentRequirementsResponse200DocumentTypeType0,
)

if TYPE_CHECKING:
    from ..models.get_kyc_document_requirements_response_200_capture_quality import (
        GetKycDocumentRequirementsResponse200CaptureQuality,
    )
    from ..models.get_kyc_document_requirements_response_200_requirements_item import (
        GetKycDocumentRequirementsResponse200RequirementsItem,
    )
    from ..models.get_kyc_document_requirements_response_200_unclassified_item import (
        GetKycDocumentRequirementsResponse200UnclassifiedItem,
    )


T = TypeVar("T", bound="GetKycDocumentRequirementsResponse200")


@_attrs_define
class GetKycDocumentRequirementsResponse200:
    """
    Attributes:
        document_type (GetKycDocumentRequirementsResponse200DocumentTypeType0 | None): `cpf` or `cnpj` (step 1); `null`
            before it, when only the holder documents are listed.
        complete (bool): Whether every required requirement has an alternative sent or approved.
        requirements (list[GetKycDocumentRequirementsResponse200RequirementsItem]): What must be sent, and the state of
            each requirement.
        unclassified (list[GetKycDocumentRequirementsResponse200UnclassifiedItem]): Documents sent under a legacy type
            that does not say what they are; they satisfy no requirement until classified on approval.
        capture_quality (GetKycDocumentRequirementsResponse200CaptureQuality): The bar a photo of a document should
            clear — so the screen can warn while the person can still take it again. Advisory: a photo below it is still
            accepted.
    """

    document_type: GetKycDocumentRequirementsResponse200DocumentTypeType0 | None
    complete: bool
    requirements: list[GetKycDocumentRequirementsResponse200RequirementsItem]
    unclassified: list[GetKycDocumentRequirementsResponse200UnclassifiedItem]
    capture_quality: GetKycDocumentRequirementsResponse200CaptureQuality

    def to_dict(self) -> dict[str, Any]:
        document_type: None | str
        if isinstance(
            self.document_type, GetKycDocumentRequirementsResponse200DocumentTypeType0
        ):
            document_type = self.document_type.value
        else:
            document_type = self.document_type

        complete = self.complete

        requirements = []
        for requirements_item_data in self.requirements:
            requirements_item = requirements_item_data.to_dict()
            requirements.append(requirements_item)

        unclassified = []
        for unclassified_item_data in self.unclassified:
            unclassified_item = unclassified_item_data.to_dict()
            unclassified.append(unclassified_item)

        capture_quality = self.capture_quality.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "documentType": document_type,
                "complete": complete,
                "requirements": requirements,
                "unclassified": unclassified,
                "captureQuality": capture_quality,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_kyc_document_requirements_response_200_capture_quality import (
            GetKycDocumentRequirementsResponse200CaptureQuality,
        )
        from ..models.get_kyc_document_requirements_response_200_requirements_item import (
            GetKycDocumentRequirementsResponse200RequirementsItem,
        )
        from ..models.get_kyc_document_requirements_response_200_unclassified_item import (
            GetKycDocumentRequirementsResponse200UnclassifiedItem,
        )

        d = dict(src_dict)

        def _parse_document_type(
            data: object,
        ) -> GetKycDocumentRequirementsResponse200DocumentTypeType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                document_type_type_0 = (
                    GetKycDocumentRequirementsResponse200DocumentTypeType0(data)
                )

                return document_type_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetKycDocumentRequirementsResponse200DocumentTypeType0 | None, data
            )

        document_type = _parse_document_type(d.pop("documentType"))

        complete = d.pop("complete")

        requirements = []
        _requirements = d.pop("requirements")
        for requirements_item_data in _requirements:
            requirements_item = (
                GetKycDocumentRequirementsResponse200RequirementsItem.from_dict(
                    requirements_item_data
                )
            )

            requirements.append(requirements_item)

        unclassified = []
        _unclassified = d.pop("unclassified")
        for unclassified_item_data in _unclassified:
            unclassified_item = (
                GetKycDocumentRequirementsResponse200UnclassifiedItem.from_dict(
                    unclassified_item_data
                )
            )

            unclassified.append(unclassified_item)

        capture_quality = GetKycDocumentRequirementsResponse200CaptureQuality.from_dict(
            d.pop("captureQuality")
        )

        get_kyc_document_requirements_response_200 = cls(
            document_type=document_type,
            complete=complete,
            requirements=requirements,
            unclassified=unclassified,
            capture_quality=capture_quality,
        )

        return get_kyc_document_requirements_response_200

from enum import Enum


class GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemDocumentsItemStatus(
    str, Enum
):
    APPROVED = "approved"
    MISSING = "missing"
    PENDING = "pending"
    REJECTED = "rejected"

    def __str__(self) -> str:
        return str(self.value)

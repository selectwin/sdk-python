from enum import Enum


class GetKycDocumentRequirementsResponse200UnclassifiedItemStatus(str, Enum):
    APPROVED = "approved"
    PENDING = "pending"
    REJECTED = "rejected"

    def __str__(self) -> str:
        return str(self.value)

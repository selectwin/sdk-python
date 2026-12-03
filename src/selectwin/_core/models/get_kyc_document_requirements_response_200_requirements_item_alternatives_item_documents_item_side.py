from enum import Enum


class GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemDocumentsItemSide(
    str, Enum
):
    BACK = "back"
    FRONT = "front"
    FULL = "full"

    def __str__(self) -> str:
        return str(self.value)

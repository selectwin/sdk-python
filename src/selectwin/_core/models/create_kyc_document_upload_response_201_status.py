from enum import Enum


class CreateKycDocumentUploadResponse201Status(str, Enum):
    PENDING = "pending"

    def __str__(self) -> str:
        return str(self.value)

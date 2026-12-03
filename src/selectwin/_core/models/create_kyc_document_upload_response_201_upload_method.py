from enum import Enum


class CreateKycDocumentUploadResponse201UploadMethod(str, Enum):
    PUT = "PUT"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum


class ValidateKycInviteCodeResponse200ReasonType0(str, Enum):
    EXHAUSTED = "exhausted"
    EXPIRED = "expired"
    NOTFORDOCUMENTTYPE = "notForDocumentType"
    REVOKED = "revoked"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum


class RevokeSplitConsentResponse200Status(str, Enum):
    REVOKED = "revoked"

    def __str__(self) -> str:
        return str(self.value)

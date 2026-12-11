from enum import Enum


class RequestSplitConsentResponse201RevokedByType0(str, Enum):
    PAYER = "payer"
    RECIPIENT = "recipient"

    def __str__(self) -> str:
        return str(self.value)

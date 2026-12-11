from enum import Enum


class ListSplitConsentsSide(str, Enum):
    PAYER = "payer"
    RECIPIENT = "recipient"

    def __str__(self) -> str:
        return str(self.value)

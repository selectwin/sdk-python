from enum import Enum


class ReplaceSubscriptionCardResponse200DuePayment(str, Enum):
    NONE = "none"
    PROCESSING = "processing"

    def __str__(self) -> str:
        return str(self.value)

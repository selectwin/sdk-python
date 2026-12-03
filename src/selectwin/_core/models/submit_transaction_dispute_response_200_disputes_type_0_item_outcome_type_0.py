from enum import Enum


class SubmitTransactionDisputeResponse200DisputesType0ItemOutcomeType0(str, Enum):
    LOST = "lost"
    WON = "won"

    def __str__(self) -> str:
        return str(self.value)

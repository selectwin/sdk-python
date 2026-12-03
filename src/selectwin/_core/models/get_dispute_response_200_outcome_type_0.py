from enum import Enum


class GetDisputeResponse200OutcomeType0(str, Enum):
    LOST = "lost"
    WON = "won"

    def __str__(self) -> str:
        return str(self.value)

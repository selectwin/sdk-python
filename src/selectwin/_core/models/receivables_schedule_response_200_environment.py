from enum import Enum


class ReceivablesScheduleResponse200Environment(str, Enum):
    LIVE = "live"
    SANDBOX = "sandbox"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum


class SuspendSubAccountResponse200Status(str, Enum):
    DISABLED = "disabled"

    def __str__(self) -> str:
        return str(self.value)

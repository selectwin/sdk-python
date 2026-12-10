from enum import Enum


class GetSubAccountResponse200Environment(str, Enum):
    LIVE = "live"
    SANDBOX = "sandbox"

    def __str__(self) -> str:
        return str(self.value)

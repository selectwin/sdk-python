from enum import Enum


class ListBalanceHistoryBucket(str, Enum):
    AVAILABLE = "available"

    def __str__(self) -> str:
        return str(self.value)

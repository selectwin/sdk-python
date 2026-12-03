from enum import Enum


class ListTransactionRefundsResponse200RefundsItemStatus(str, Enum):
    COMPLETED = "completed"
    FAILED = "failed"
    PROCESSING = "processing"

    def __str__(self) -> str:
        return str(self.value)

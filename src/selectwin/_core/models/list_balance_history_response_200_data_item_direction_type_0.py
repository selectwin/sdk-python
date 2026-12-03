from enum import Enum


class ListBalanceHistoryResponse200DataItemDirectionType0(str, Enum):
    CREDIT = "credit"
    DEBIT = "debit"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum


class ListBalanceHistoryResponse200DataItemSourceType0Object(str, Enum):
    ANTICIPATION = "anticipation"
    DEBTSETTLEMENT = "debtSettlement"
    INVOICE = "invoice"
    RECEIVABLE = "receivable"
    TRANSACTION = "transaction"
    WITHDRAWAL = "withdrawal"

    def __str__(self) -> str:
        return str(self.value)

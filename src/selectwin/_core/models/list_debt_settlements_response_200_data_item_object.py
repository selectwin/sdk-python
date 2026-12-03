from enum import Enum


class ListDebtSettlementsResponse200DataItemObject(str, Enum):
    DEBT_SETTLEMENT = "debt_settlement"

    def __str__(self) -> str:
        return str(self.value)

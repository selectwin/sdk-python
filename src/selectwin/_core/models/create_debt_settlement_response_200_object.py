from enum import Enum


class CreateDebtSettlementResponse200Object(str, Enum):
    DEBT_SETTLEMENT = "debt_settlement"

    def __str__(self) -> str:
        return str(self.value)

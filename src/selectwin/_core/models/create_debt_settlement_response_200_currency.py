from enum import Enum


class CreateDebtSettlementResponse200Currency(str, Enum):
    BRL = "BRL"

    def __str__(self) -> str:
        return str(self.value)

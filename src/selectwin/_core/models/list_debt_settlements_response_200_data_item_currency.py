from enum import Enum


class ListDebtSettlementsResponse200DataItemCurrency(str, Enum):
    BRL = "BRL"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum


class CreateDebtSettlementResponse200Status(str, Enum):
    EXPIRED = "expired"
    PAID = "paid"
    PENDING = "pending"
    REFUNDED = "refunded"

    def __str__(self) -> str:
        return str(self.value)

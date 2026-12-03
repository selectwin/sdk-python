from enum import Enum


class SearchTransactionsResponse200DataItemDeliveryType0State(str, Enum):
    LATE = "late"
    PENDING = "pending"
    SHIPPED = "shipped"

    def __str__(self) -> str:
        return str(self.value)

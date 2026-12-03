from enum import Enum


class GetCustomerResponse200TransactionsItemDeliveryType0State(str, Enum):
    LATE = "late"
    PENDING = "pending"
    SHIPPED = "shipped"

    def __str__(self) -> str:
        return str(self.value)

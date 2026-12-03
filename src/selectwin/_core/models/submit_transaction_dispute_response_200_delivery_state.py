from enum import Enum


class SubmitTransactionDisputeResponse200DeliveryState(str, Enum):
    LATE = "late"
    NOT_REQUIRED = "not_required"
    PENDING = "pending"
    SHIPPED = "shipped"

    def __str__(self) -> str:
        return str(self.value)

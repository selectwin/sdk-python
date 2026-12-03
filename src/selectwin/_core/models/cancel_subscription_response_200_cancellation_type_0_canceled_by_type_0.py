from enum import Enum


class CancelSubscriptionResponse200CancellationType0CanceledByType0(str, Enum):
    CUSTOMER = "customer"
    PLATFORM = "platform"
    SELLER = "seller"

    def __str__(self) -> str:
        return str(self.value)

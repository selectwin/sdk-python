from enum import Enum


class CreateSubscriptionResponse201CancellationType0CanceledByType0(str, Enum):
    CUSTOMER = "customer"
    PLATFORM = "platform"
    SELLER = "seller"

    def __str__(self) -> str:
        return str(self.value)

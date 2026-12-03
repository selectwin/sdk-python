from enum import Enum


class GetCustomerResponse200SubscriptionsItemPauseType0PausedByType0(str, Enum):
    CUSTOMER = "customer"
    PLATFORM = "platform"
    SELLER = "seller"

    def __str__(self) -> str:
        return str(self.value)

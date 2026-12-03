from enum import Enum


class ListSubscriptionsResponse200DataItemPauseType0PausedByType0(str, Enum):
    CUSTOMER = "customer"
    PLATFORM = "platform"
    SELLER = "seller"

    def __str__(self) -> str:
        return str(self.value)

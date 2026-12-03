from enum import Enum


class GetCustomerResponse200SubscriptionsItemCancellationType0CanceledByType0(
    str, Enum
):
    CUSTOMER = "customer"
    PLATFORM = "platform"
    SELLER = "seller"

    def __str__(self) -> str:
        return str(self.value)

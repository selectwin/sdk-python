from enum import Enum


class GetCustomerResponse200SubscriptionsItemPauseType0ReasonCodeType0(str, Enum):
    PRODUCTTAKENDOWN = "productTakenDown"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum


class ListSubscriptionsResponse200DataItemPauseType0ReasonCodeType0(str, Enum):
    PRODUCTTAKENDOWN = "productTakenDown"

    def __str__(self) -> str:
        return str(self.value)

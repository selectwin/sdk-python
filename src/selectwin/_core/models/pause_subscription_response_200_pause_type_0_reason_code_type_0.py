from enum import Enum


class PauseSubscriptionResponse200PauseType0ReasonCodeType0(str, Enum):
    PRODUCTTAKENDOWN = "productTakenDown"

    def __str__(self) -> str:
        return str(self.value)

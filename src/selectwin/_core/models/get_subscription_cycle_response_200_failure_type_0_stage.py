from enum import Enum


class GetSubscriptionCycleResponse200FailureType0Stage(str, Enum):
    BEFORECHARGE = "beforeCharge"
    CHARGE = "charge"

    def __str__(self) -> str:
        return str(self.value)

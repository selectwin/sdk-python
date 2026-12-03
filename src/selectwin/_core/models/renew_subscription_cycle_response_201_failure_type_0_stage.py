from enum import Enum


class RenewSubscriptionCycleResponse201FailureType0Stage(str, Enum):
    BEFORECHARGE = "beforeCharge"
    CHARGE = "charge"

    def __str__(self) -> str:
        return str(self.value)

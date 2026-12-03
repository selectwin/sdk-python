from enum import Enum


class ListSubscriptionCyclesResponse200DataItemFailureType0Stage(str, Enum):
    BEFORECHARGE = "beforeCharge"
    CHARGE = "charge"

    def __str__(self) -> str:
        return str(self.value)

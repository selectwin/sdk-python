from enum import Enum


class GetCheckoutSessionBehaviorResponse200InsightsType0Stage(str, Enum):
    BROWSING = "browsing"
    CONVERTED = "converted"
    FILLING = "filling"
    LEAVING = "leaving"
    PAYING = "paying"
    STUCK = "stuck"

    def __str__(self) -> str:
        return str(self.value)

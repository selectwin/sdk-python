from enum import Enum


class GetCheckoutSessionBehaviorResponse200Object(str, Enum):
    CHECKOUT_SESSION_BEHAVIOR = "checkout.session.behavior"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum


class CreateCheckoutTelemetryTokenResponse200Object(str, Enum):
    CHECKOUT_SESSION_TELEMETRYTOKEN = "checkout.session.telemetryToken"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum


class CreateWebhookEndpointResponse201DisabledReasonType0(str, Enum):
    APPREVOKED = "appRevoked"
    CIRCUITBREAKER = "circuitBreaker"
    SELLER = "seller"
    STAFF = "staff"

    def __str__(self) -> str:
        return str(self.value)

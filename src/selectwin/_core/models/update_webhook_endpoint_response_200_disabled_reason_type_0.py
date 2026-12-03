from enum import Enum


class UpdateWebhookEndpointResponse200DisabledReasonType0(str, Enum):
    APPREVOKED = "appRevoked"
    CIRCUITBREAKER = "circuitBreaker"
    SELLER = "seller"
    STAFF = "staff"

    def __str__(self) -> str:
        return str(self.value)

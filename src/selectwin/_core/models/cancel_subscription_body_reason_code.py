from enum import Enum


class CancelSubscriptionBodyReasonCode(str, Enum):
    NOT_USING = "not_using"
    OTHER = "other"
    PRICE = "price"
    SWITCHED_PROVIDER = "switched_provider"
    TECHNICAL_ISSUE = "technical_issue"

    def __str__(self) -> str:
        return str(self.value)

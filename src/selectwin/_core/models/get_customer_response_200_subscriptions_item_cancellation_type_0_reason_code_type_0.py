from enum import Enum


class GetCustomerResponse200SubscriptionsItemCancellationType0ReasonCodeType0(
    str, Enum
):
    NOT_USING = "not_using"
    OTHER = "other"
    PRICE = "price"
    SWITCHED_PROVIDER = "switched_provider"
    TECHNICAL_ISSUE = "technical_issue"

    def __str__(self) -> str:
        return str(self.value)

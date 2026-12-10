from enum import Enum


class GetCompanyFeesResponse200PricedByType0Source(str, Enum):
    PLAN = "plan"
    PLATFORM = "platform"
    PLATFORMFEE = "platformFee"

    def __str__(self) -> str:
        return str(self.value)

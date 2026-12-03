from enum import Enum


class GetSubAccountOnboardingResponse200LastStatusChangeType0By(str, Enum):
    PLATFORM = "platform"
    PROVIDER = "provider"
    SELLER = "seller"
    STAFF = "staff"
    SYSTEM = "system"

    def __str__(self) -> str:
        return str(self.value)

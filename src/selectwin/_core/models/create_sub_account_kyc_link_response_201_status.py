from enum import Enum


class CreateSubAccountKycLinkResponse201Status(str, Enum):
    ACTIVE = "active"

    def __str__(self) -> str:
        return str(self.value)

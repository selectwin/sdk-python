from enum import Enum


class CreateSubAccountBodyPlatformFeeType(str, Enum):
    FLAT = "flat"
    PERCENTAGE = "percentage"

    def __str__(self) -> str:
        return str(self.value)

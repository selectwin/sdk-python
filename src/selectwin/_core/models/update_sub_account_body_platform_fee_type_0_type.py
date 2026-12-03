from enum import Enum


class UpdateSubAccountBodyPlatformFeeType0Type(str, Enum):
    FLAT = "flat"
    PERCENTAGE = "percentage"

    def __str__(self) -> str:
        return str(self.value)

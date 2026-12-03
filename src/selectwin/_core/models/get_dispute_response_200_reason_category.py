from enum import Enum


class GetDisputeResponse200ReasonCategory(str, Enum):
    COMMERCIAL = "commercial"
    FRAUD = "fraud"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)

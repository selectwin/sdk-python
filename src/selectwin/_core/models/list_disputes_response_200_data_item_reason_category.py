from enum import Enum


class ListDisputesResponse200DataItemReasonCategory(str, Enum):
    COMMERCIAL = "commercial"
    FRAUD = "fraud"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)

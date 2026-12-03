from enum import Enum


class GetMarketplaceStatusResponse200ApprovalStatusType0(str, Enum):
    APPROVED = "approved"
    PENDING = "pending"
    REJECTED = "rejected"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum


class ListSplitConsentsResponse200DataItemRevokedByType0(str, Enum):
    PAYER = "payer"
    RECIPIENT = "recipient"

    def __str__(self) -> str:
        return str(self.value)

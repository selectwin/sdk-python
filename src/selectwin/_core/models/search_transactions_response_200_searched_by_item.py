from enum import Enum


class SearchTransactionsResponse200SearchedByItem(str, Enum):
    DOCUMENT = "document"
    EMAIL = "email"
    PHONE = "phone"

    def __str__(self) -> str:
        return str(self.value)

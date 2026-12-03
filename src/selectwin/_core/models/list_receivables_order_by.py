from enum import Enum


class ListReceivablesOrderBy(str, Enum):
    CREATEDAT = "createdAt"
    EXPECTEDON = "expectedOn"

    def __str__(self) -> str:
        return str(self.value)

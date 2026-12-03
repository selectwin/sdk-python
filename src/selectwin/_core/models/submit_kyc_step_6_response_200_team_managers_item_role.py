from enum import Enum


class SubmitKycStep6Response200TeamManagersItemRole(str, Enum):
    ADMIN = "admin"
    OWNER = "owner"

    def __str__(self) -> str:
        return str(self.value)

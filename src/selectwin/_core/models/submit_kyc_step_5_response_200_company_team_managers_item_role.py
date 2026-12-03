from enum import Enum


class SubmitKycStep5Response200CompanyTeamManagersItemRole(str, Enum):
    ADMIN = "admin"
    OWNER = "owner"

    def __str__(self) -> str:
        return str(self.value)

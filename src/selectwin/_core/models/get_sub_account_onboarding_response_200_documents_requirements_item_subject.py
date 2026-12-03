from enum import Enum


class GetSubAccountOnboardingResponse200DocumentsRequirementsItemSubject(str, Enum):
    COMPANY = "company"
    HOLDER = "holder"

    def __str__(self) -> str:
        return str(self.value)

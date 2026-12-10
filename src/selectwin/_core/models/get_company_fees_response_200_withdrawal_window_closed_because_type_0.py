from enum import Enum


class GetCompanyFeesResponse200WithdrawalWindowClosedBecauseType0(str, Enum):
    AFTERCUTOFF = "afterCutoff"
    HOLIDAY = "holiday"
    WEEKEND = "weekend"

    def __str__(self) -> str:
        return str(self.value)

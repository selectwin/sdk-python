from enum import Enum


class GetPublicPricingResponse200ProductsItemPlansItemInterval(str, Enum):
    MONTH = "month"

    def __str__(self) -> str:
        return str(self.value)

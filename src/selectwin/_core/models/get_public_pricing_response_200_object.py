from enum import Enum


class GetPublicPricingResponse200Object(str, Enum):
    PUBLICPRICING = "publicPricing"

    def __str__(self) -> str:
        return str(self.value)

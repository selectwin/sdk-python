from enum import Enum


class GetPublicPricingResponse200ProductsItemPlansItemItemsItemMetersItemOveragePolicy(
    str, Enum
):
    BLOCK = "block"
    CHARGE = "charge"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum


class GetPublicPricingResponse200ProductsItemPlansItemItemsItemMetersItemUnit(
    str, Enum
):
    BYTES = "bytes"
    COUNT = "count"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum


class GetPublicPricingResponse200ProductsItemPlansItemMetersItemUnit(str, Enum):
    BYTES = "bytes"
    COUNT = "count"

    def __str__(self) -> str:
        return str(self.value)

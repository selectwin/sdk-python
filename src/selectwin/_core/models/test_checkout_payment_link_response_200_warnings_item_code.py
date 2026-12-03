from enum import Enum


class TestCheckoutPaymentLinkResponse200WarningsItemCode(str, Enum):
    COUPONSNOTINSANDBOX = "couponsNotInSandbox"
    INTEGRATIONNOTCARRIED = "integrationNotCarried"
    TEMPLATENOTCARRIED = "templateNotCarried"
    VARIANTSNOTONSALE = "variantsNotOnSale"

    def __str__(self) -> str:
        return str(self.value)

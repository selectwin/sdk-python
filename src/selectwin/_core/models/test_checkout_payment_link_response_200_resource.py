from enum import Enum


class TestCheckoutPaymentLinkResponse200Resource(str, Enum):
    CHECKOUT_PAYMENTLINKTEST = "checkout-paymentLinkTest"

    def __str__(self) -> str:
        return str(self.value)

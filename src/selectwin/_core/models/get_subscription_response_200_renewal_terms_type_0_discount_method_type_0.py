from enum import Enum


class GetSubscriptionResponse200RenewalTermsType0DiscountMethodType0(str, Enum):
    BILLET = "billet"
    CREDIT = "credit"
    PIX = "pix"

    def __str__(self) -> str:
        return str(self.value)

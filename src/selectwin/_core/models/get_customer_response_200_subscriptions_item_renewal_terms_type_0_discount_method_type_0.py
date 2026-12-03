from enum import Enum


class GetCustomerResponse200SubscriptionsItemRenewalTermsType0DiscountMethodType0(
    str, Enum
):
    BILLET = "billet"
    CREDIT = "credit"
    PIX = "pix"

    def __str__(self) -> str:
        return str(self.value)

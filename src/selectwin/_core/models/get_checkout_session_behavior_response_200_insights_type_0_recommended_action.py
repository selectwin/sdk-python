from enum import Enum


class GetCheckoutSessionBehaviorResponse200InsightsType0RecommendedAction(str, Enum):
    MANUALREVIEW = "manualReview"
    NONE = "none"
    OFFERDISCOUNT = "offerDiscount"
    OFFERHELP = "offerHelp"
    RECOVERBYEMAIL = "recoverByEmail"
    RECOVERBYWHATSAPP = "recoverByWhatsapp"
    WAIT = "wait"

    def __str__(self) -> str:
        return str(self.value)

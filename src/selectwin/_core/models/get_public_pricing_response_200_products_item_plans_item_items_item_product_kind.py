from enum import Enum


class GetPublicPricingResponse200ProductsItemPlansItemItemsItemProductKind(str, Enum):
    BUNDLE = "bundle"
    CUSTOM_DOMAIN = "custom-domain"
    INSIGHTS = "insights"
    INTEGRATION_APP = "integration-app"
    MEMBERS_AREA = "members-area"

    def __str__(self) -> str:
        return str(self.value)

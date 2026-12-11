"""Contains all the data models used in inputs/outputs"""

from .add_dispute_evidence_body import AddDisputeEvidenceBody
from .add_dispute_evidence_body_documents_item import (
    AddDisputeEvidenceBodyDocumentsItem,
)
from .add_dispute_evidence_body_documents_item_authentication import (
    AddDisputeEvidenceBodyDocumentsItemAuthentication,
)
from .add_dispute_evidence_body_documents_item_type import (
    AddDisputeEvidenceBodyDocumentsItemType,
)
from .add_dispute_evidence_response_200 import AddDisputeEvidenceResponse200
from .add_dispute_evidence_response_200_deadline import (
    AddDisputeEvidenceResponse200Deadline,
)
from .add_dispute_evidence_response_200_evidence import (
    AddDisputeEvidenceResponse200Evidence,
)
from .add_dispute_evidence_response_200_outcome_type_0 import (
    AddDisputeEvidenceResponse200OutcomeType0,
)
from .add_dispute_evidence_response_200_reason_category import (
    AddDisputeEvidenceResponse200ReasonCategory,
)
from .add_dispute_evidence_response_200_status import (
    AddDisputeEvidenceResponse200Status,
)
from .add_subscription_item_body import AddSubscriptionItemBody
from .add_subscription_item_body_metadata import AddSubscriptionItemBodyMetadata
from .add_subscription_item_response_201 import AddSubscriptionItemResponse201
from .add_subscription_item_response_201_images_type_0_item_type_1 import (
    AddSubscriptionItemResponse201ImagesType0ItemType1,
)
from .add_subscription_item_response_201_links import (
    AddSubscriptionItemResponse201Links,
)
from .add_subscription_item_response_201_links_additional_property import (
    AddSubscriptionItemResponse201LinksAdditionalProperty,
)
from .add_subscription_item_response_201_merchant import (
    AddSubscriptionItemResponse201Merchant,
)
from .add_subscription_item_response_201_metadata_type_0 import (
    AddSubscriptionItemResponse201MetadataType0,
)
from .add_subscription_split_body import AddSubscriptionSplitBody
from .add_subscription_split_body_type import AddSubscriptionSplitBodyType
from .add_subscription_split_response_201 import AddSubscriptionSplitResponse201
from .add_subscription_split_response_201_links import (
    AddSubscriptionSplitResponse201Links,
)
from .add_subscription_split_response_201_links_additional_property import (
    AddSubscriptionSplitResponse201LinksAdditionalProperty,
)
from .add_subscription_split_response_201_merchant import (
    AddSubscriptionSplitResponse201Merchant,
)
from .add_subscription_split_response_201_splits_item import (
    AddSubscriptionSplitResponse201SplitsItem,
)
from .add_subscription_split_response_201_splits_item_links import (
    AddSubscriptionSplitResponse201SplitsItemLinks,
)
from .add_subscription_split_response_201_splits_item_links_additional_property import (
    AddSubscriptionSplitResponse201SplitsItemLinksAdditionalProperty,
)
from .add_subscription_split_response_201_splits_item_merchant import (
    AddSubscriptionSplitResponse201SplitsItemMerchant,
)
from .add_subscription_threshold_body import AddSubscriptionThresholdBody
from .add_subscription_threshold_body_kind import AddSubscriptionThresholdBodyKind
from .add_subscription_threshold_response_201 import AddSubscriptionThresholdResponse201
from .add_subscription_threshold_response_201_kind import (
    AddSubscriptionThresholdResponse201Kind,
)
from .assign_sub_account_plan_body import AssignSubAccountPlanBody
from .assign_sub_account_plan_response_200 import AssignSubAccountPlanResponse200
from .cancel_sub_account_closure_request_response_200 import (
    CancelSubAccountClosureRequestResponse200,
)
from .cancel_sub_account_closure_request_response_200_blockers_item import (
    CancelSubAccountClosureRequestResponse200BlockersItem,
)
from .cancel_sub_account_closure_request_response_200_status import (
    CancelSubAccountClosureRequestResponse200Status,
)
from .cancel_subscription_body import CancelSubscriptionBody
from .cancel_subscription_body_reason_code import CancelSubscriptionBodyReasonCode
from .cancel_subscription_response_200 import CancelSubscriptionResponse200
from .cancel_subscription_response_200_billing import (
    CancelSubscriptionResponse200Billing,
)
from .cancel_subscription_response_200_billing_address import (
    CancelSubscriptionResponse200BillingAddress,
)
from .cancel_subscription_response_200_callback_type_0 import (
    CancelSubscriptionResponse200CallbackType0,
)
from .cancel_subscription_response_200_cancellation_type_0 import (
    CancelSubscriptionResponse200CancellationType0,
)
from .cancel_subscription_response_200_cancellation_type_0_canceled_by_type_0 import (
    CancelSubscriptionResponse200CancellationType0CanceledByType0,
)
from .cancel_subscription_response_200_cancellation_type_0_reason_code_type_0 import (
    CancelSubscriptionResponse200CancellationType0ReasonCodeType0,
)
from .cancel_subscription_response_200_current_cycle_type_0 import (
    CancelSubscriptionResponse200CurrentCycleType0,
)
from .cancel_subscription_response_200_customer import (
    CancelSubscriptionResponse200Customer,
)
from .cancel_subscription_response_200_customer_document_type_0 import (
    CancelSubscriptionResponse200CustomerDocumentType0,
)
from .cancel_subscription_response_200_customer_metadata_type_0 import (
    CancelSubscriptionResponse200CustomerMetadataType0,
)
from .cancel_subscription_response_200_customer_telephone_type_0 import (
    CancelSubscriptionResponse200CustomerTelephoneType0,
)
from .cancel_subscription_response_200_discount_type_0 import (
    CancelSubscriptionResponse200DiscountType0,
)
from .cancel_subscription_response_200_geolocation_type_0 import (
    CancelSubscriptionResponse200GeolocationType0,
)
from .cancel_subscription_response_200_items_item import (
    CancelSubscriptionResponse200ItemsItem,
)
from .cancel_subscription_response_200_items_item_images_type_0_item_type_1 import (
    CancelSubscriptionResponse200ItemsItemImagesType0ItemType1,
)
from .cancel_subscription_response_200_items_item_metadata_type_0 import (
    CancelSubscriptionResponse200ItemsItemMetadataType0,
)
from .cancel_subscription_response_200_links import CancelSubscriptionResponse200Links
from .cancel_subscription_response_200_links_additional_property import (
    CancelSubscriptionResponse200LinksAdditionalProperty,
)
from .cancel_subscription_response_200_merchant import (
    CancelSubscriptionResponse200Merchant,
)
from .cancel_subscription_response_200_metadata_type_0 import (
    CancelSubscriptionResponse200MetadataType0,
)
from .cancel_subscription_response_200_pause_type_0 import (
    CancelSubscriptionResponse200PauseType0,
)
from .cancel_subscription_response_200_pause_type_0_paused_by_type_0 import (
    CancelSubscriptionResponse200PauseType0PausedByType0,
)
from .cancel_subscription_response_200_pause_type_0_reason_code_type_0 import (
    CancelSubscriptionResponse200PauseType0ReasonCodeType0,
)
from .cancel_subscription_response_200_renewal_terms_type_0 import (
    CancelSubscriptionResponse200RenewalTermsType0,
)
from .cancel_subscription_response_200_renewal_terms_type_0_discount_method_type_0 import (
    CancelSubscriptionResponse200RenewalTermsType0DiscountMethodType0,
)
from .cancel_subscription_response_200_shipping_type_0 import (
    CancelSubscriptionResponse200ShippingType0,
)
from .cancel_subscription_response_200_splits_type_0_item import (
    CancelSubscriptionResponse200SplitsType0Item,
)
from .cancel_subscription_response_200_status import CancelSubscriptionResponse200Status
from .cancel_transaction_body import CancelTransactionBody
from .cancel_transaction_response_202 import CancelTransactionResponse202
from .cancel_transaction_response_202_status import CancelTransactionResponse202Status
from .capture_transaction_body import CaptureTransactionBody
from .capture_transaction_response_202 import CaptureTransactionResponse202
from .capture_transaction_response_202_status import CaptureTransactionResponse202Status
from .confirm_kyc_document_upload_response_200 import (
    ConfirmKycDocumentUploadResponse200,
)
from .confirm_kyc_document_upload_response_200_status import (
    ConfirmKycDocumentUploadResponse200Status,
)
from .create_address_body import CreateAddressBody
from .create_address_body_metadata import CreateAddressBodyMetadata
from .create_address_response_201 import CreateAddressResponse201
from .create_address_response_201_links import CreateAddressResponse201Links
from .create_address_response_201_links_additional_property import (
    CreateAddressResponse201LinksAdditionalProperty,
)
from .create_address_response_201_merchant import CreateAddressResponse201Merchant
from .create_address_response_201_metadata_type_0 import (
    CreateAddressResponse201MetadataType0,
)
from .create_address_response_201_owner_type import CreateAddressResponse201OwnerType
from .create_card_body import CreateCardBody
from .create_card_response_201 import CreateCardResponse201
from .create_card_response_201_links import CreateCardResponse201Links
from .create_card_response_201_links_additional_property import (
    CreateCardResponse201LinksAdditionalProperty,
)
from .create_card_response_201_merchant import CreateCardResponse201Merchant
from .create_checkout_payment_link_body import CreateCheckoutPaymentLinkBody
from .create_checkout_payment_link_body_custom_inputs_item import (
    CreateCheckoutPaymentLinkBodyCustomInputsItem,
)
from .create_checkout_payment_link_body_items_item import (
    CreateCheckoutPaymentLinkBodyItemsItem,
)
from .create_checkout_payment_link_body_metadata import (
    CreateCheckoutPaymentLinkBodyMetadata,
)
from .create_checkout_payment_link_response_201 import (
    CreateCheckoutPaymentLinkResponse201,
)
from .create_checkout_payment_link_response_201_custom_inputs_type_0_item import (
    CreateCheckoutPaymentLinkResponse201CustomInputsType0Item,
)
from .create_checkout_payment_link_response_201_items_item import (
    CreateCheckoutPaymentLinkResponse201ItemsItem,
)
from .create_checkout_payment_link_response_201_metadata_type_0 import (
    CreateCheckoutPaymentLinkResponse201MetadataType0,
)
from .create_checkout_session_body import CreateCheckoutSessionBody
from .create_checkout_session_body_address import CreateCheckoutSessionBodyAddress
from .create_checkout_session_body_ambient import CreateCheckoutSessionBodyAmbient
from .create_checkout_session_body_client import CreateCheckoutSessionBodyClient
from .create_checkout_session_body_cookies import CreateCheckoutSessionBodyCookies
from .create_checkout_session_body_coupons_item_type_1 import (
    CreateCheckoutSessionBodyCouponsItemType1,
)
from .create_checkout_session_body_customer import CreateCheckoutSessionBodyCustomer
from .create_checkout_session_body_installments import (
    CreateCheckoutSessionBodyInstallments,
)
from .create_checkout_session_body_items_item import CreateCheckoutSessionBodyItemsItem
from .create_checkout_session_body_line_items_item import (
    CreateCheckoutSessionBodyLineItemsItem,
)
from .create_checkout_session_body_metadata import CreateCheckoutSessionBodyMetadata
from .create_checkout_session_body_payment_methods_item_type_1 import (
    CreateCheckoutSessionBodyPaymentMethodsItemType1,
)
from .create_checkout_session_body_redirect_urls import (
    CreateCheckoutSessionBodyRedirectUrls,
)
from .create_checkout_session_body_redirect_urls_additional_property_type_1 import (
    CreateCheckoutSessionBodyRedirectUrlsAdditionalPropertyType1,
)
from .create_checkout_session_body_shipping_delivery import (
    CreateCheckoutSessionBodyShippingDelivery,
)
from .create_checkout_session_body_utm import CreateCheckoutSessionBodyUtm
from .create_checkout_session_response_201 import CreateCheckoutSessionResponse201
from .create_checkout_session_response_201_address_type_0 import (
    CreateCheckoutSessionResponse201AddressType0,
)
from .create_checkout_session_response_201_cookies_type_0 import (
    CreateCheckoutSessionResponse201CookiesType0,
)
from .create_checkout_session_response_201_coupons_item import (
    CreateCheckoutSessionResponse201CouponsItem,
)
from .create_checkout_session_response_201_currency import (
    CreateCheckoutSessionResponse201Currency,
)
from .create_checkout_session_response_201_custom_fields_type_0 import (
    CreateCheckoutSessionResponse201CustomFieldsType0,
)
from .create_checkout_session_response_201_customer_type_0 import (
    CreateCheckoutSessionResponse201CustomerType0,
)
from .create_checkout_session_response_201_installments_type_0 import (
    CreateCheckoutSessionResponse201InstallmentsType0,
)
from .create_checkout_session_response_201_line_items_item import (
    CreateCheckoutSessionResponse201LineItemsItem,
)
from .create_checkout_session_response_201_line_items_item_metadata_type_0 import (
    CreateCheckoutSessionResponse201LineItemsItemMetadataType0,
)
from .create_checkout_session_response_201_metadata_type_0 import (
    CreateCheckoutSessionResponse201MetadataType0,
)
from .create_checkout_session_response_201_object import (
    CreateCheckoutSessionResponse201Object,
)
from .create_checkout_session_response_201_payment_methods_item_type_1 import (
    CreateCheckoutSessionResponse201PaymentMethodsItemType1,
)
from .create_checkout_session_response_201_payment_selection_type_0 import (
    CreateCheckoutSessionResponse201PaymentSelectionType0,
)
from .create_checkout_session_response_201_redirect_urls import (
    CreateCheckoutSessionResponse201RedirectUrls,
)
from .create_checkout_session_response_201_status import (
    CreateCheckoutSessionResponse201Status,
)
from .create_checkout_session_response_201_totals import (
    CreateCheckoutSessionResponse201Totals,
)
from .create_checkout_session_response_201_utm_type_0 import (
    CreateCheckoutSessionResponse201UtmType0,
)
from .create_checkout_telemetry_token_response_200 import (
    CreateCheckoutTelemetryTokenResponse200,
)
from .create_checkout_telemetry_token_response_200_object import (
    CreateCheckoutTelemetryTokenResponse200Object,
)
from .create_coupon_body import CreateCouponBody
from .create_coupon_body_scope import CreateCouponBodyScope
from .create_coupon_body_type import CreateCouponBodyType
from .create_coupon_response_201 import CreateCouponResponse201
from .create_coupon_response_201_scope import CreateCouponResponse201Scope
from .create_coupon_response_201_type import CreateCouponResponse201Type
from .create_customer_body import CreateCustomerBody
from .create_customer_body_document import CreateCustomerBodyDocument
from .create_customer_body_document_type import CreateCustomerBodyDocumentType
from .create_customer_body_gender import CreateCustomerBodyGender
from .create_customer_body_metadata import CreateCustomerBodyMetadata
from .create_customer_body_telephone import CreateCustomerBodyTelephone
from .create_customer_response_201 import CreateCustomerResponse201
from .create_customer_response_201_document_type_0 import (
    CreateCustomerResponse201DocumentType0,
)
from .create_customer_response_201_document_type_0_type_type_0 import (
    CreateCustomerResponse201DocumentType0TypeType0,
)
from .create_customer_response_201_links import CreateCustomerResponse201Links
from .create_customer_response_201_links_additional_property import (
    CreateCustomerResponse201LinksAdditionalProperty,
)
from .create_customer_response_201_merchant import CreateCustomerResponse201Merchant
from .create_customer_response_201_metadata_type_0 import (
    CreateCustomerResponse201MetadataType0,
)
from .create_customer_response_201_telephone_type_0 import (
    CreateCustomerResponse201TelephoneType0,
)
from .create_debt_settlement_response_200 import CreateDebtSettlementResponse200
from .create_debt_settlement_response_200_currency import (
    CreateDebtSettlementResponse200Currency,
)
from .create_debt_settlement_response_200_object import (
    CreateDebtSettlementResponse200Object,
)
from .create_debt_settlement_response_200_pix_type_0 import (
    CreateDebtSettlementResponse200PixType0,
)
from .create_debt_settlement_response_200_status import (
    CreateDebtSettlementResponse200Status,
)
from .create_kyc_document_upload_body import CreateKycDocumentUploadBody
from .create_kyc_document_upload_body_content_type import (
    CreateKycDocumentUploadBodyContentType,
)
from .create_kyc_document_upload_response_201 import CreateKycDocumentUploadResponse201
from .create_kyc_document_upload_response_201_status import (
    CreateKycDocumentUploadResponse201Status,
)
from .create_kyc_document_upload_response_201_upload import (
    CreateKycDocumentUploadResponse201Upload,
)
from .create_kyc_document_upload_response_201_upload_headers import (
    CreateKycDocumentUploadResponse201UploadHeaders,
)
from .create_kyc_document_upload_response_201_upload_method import (
    CreateKycDocumentUploadResponse201UploadMethod,
)
from .create_marketplace_plan_body import CreateMarketplacePlanBody
from .create_marketplace_plan_body_boleto import CreateMarketplacePlanBodyBoleto
from .create_marketplace_plan_body_card_brand_fees_item import (
    CreateMarketplacePlanBodyCardBrandFeesItem,
)
from .create_marketplace_plan_body_credit import CreateMarketplacePlanBodyCredit
from .create_marketplace_plan_body_credit_installments_item import (
    CreateMarketplacePlanBodyCreditInstallmentsItem,
)
from .create_marketplace_plan_body_debit import CreateMarketplacePlanBodyDebit
from .create_marketplace_plan_body_pix import CreateMarketplacePlanBodyPix
from .create_marketplace_plan_response_201 import CreateMarketplacePlanResponse201
from .create_marketplace_plan_response_201_boleto import (
    CreateMarketplacePlanResponse201Boleto,
)
from .create_marketplace_plan_response_201_card_brand_fees_type_0_item import (
    CreateMarketplacePlanResponse201CardBrandFeesType0Item,
)
from .create_marketplace_plan_response_201_credit import (
    CreateMarketplacePlanResponse201Credit,
)
from .create_marketplace_plan_response_201_credit_installments_type_0_item import (
    CreateMarketplacePlanResponse201CreditInstallmentsType0Item,
)
from .create_marketplace_plan_response_201_debit import (
    CreateMarketplacePlanResponse201Debit,
)
from .create_marketplace_plan_response_201_pix import (
    CreateMarketplacePlanResponse201Pix,
)
from .create_product_body import CreateProductBody
from .create_product_body_fiscal_type_0 import CreateProductBodyFiscalType0
from .create_product_body_fiscal_type_0_kind import CreateProductBodyFiscalType0Kind
from .create_product_body_type import CreateProductBodyType
from .create_product_body_variants_item import CreateProductBodyVariantsItem
from .create_product_body_variants_item_attributes import (
    CreateProductBodyVariantsItemAttributes,
)
from .create_product_body_variants_item_fiscal_type_0 import (
    CreateProductBodyVariantsItemFiscalType0,
)
from .create_product_body_variants_item_fiscal_type_0_kind import (
    CreateProductBodyVariantsItemFiscalType0Kind,
)
from .create_product_body_variants_item_metadata import (
    CreateProductBodyVariantsItemMetadata,
)
from .create_product_body_variants_item_pricing import (
    CreateProductBodyVariantsItemPricing,
)
from .create_product_body_variants_item_pricing_billing_frequency import (
    CreateProductBodyVariantsItemPricingBillingFrequency,
)
from .create_product_body_variants_item_pricing_billing_type import (
    CreateProductBodyVariantsItemPricingBillingType,
)
from .create_product_body_variants_item_pricing_schema import (
    CreateProductBodyVariantsItemPricingSchema,
)
from .create_product_body_variants_item_pricing_tiers_item import (
    CreateProductBodyVariantsItemPricingTiersItem,
)
from .create_product_body_variants_item_pricing_tiers_mode import (
    CreateProductBodyVariantsItemPricingTiersMode,
)
from .create_product_body_variants_item_pricing_transform_quantity import (
    CreateProductBodyVariantsItemPricingTransformQuantity,
)
from .create_product_body_variants_item_pricing_transform_quantity_round import (
    CreateProductBodyVariantsItemPricingTransformQuantityRound,
)
from .create_product_body_variants_item_pricing_trial_interval import (
    CreateProductBodyVariantsItemPricingTrialInterval,
)
from .create_product_body_variants_item_pricing_type import (
    CreateProductBodyVariantsItemPricingType,
)
from .create_product_body_variants_item_pricing_usage_aggregation import (
    CreateProductBodyVariantsItemPricingUsageAggregation,
)
from .create_product_body_variants_item_pricing_usage_type import (
    CreateProductBodyVariantsItemPricingUsageType,
)
from .create_product_response_201 import CreateProductResponse201
from .create_product_response_201_fiscal_type_0 import (
    CreateProductResponse201FiscalType0,
)
from .create_product_response_201_fiscal_type_0_kind import (
    CreateProductResponse201FiscalType0Kind,
)
from .create_product_response_201_images_type_0_item_type_1 import (
    CreateProductResponse201ImagesType0ItemType1,
)
from .create_product_response_201_type import CreateProductResponse201Type
from .create_product_response_201_variants_item import (
    CreateProductResponse201VariantsItem,
)
from .create_product_response_201_variants_item_attributes_type_0 import (
    CreateProductResponse201VariantsItemAttributesType0,
)
from .create_product_response_201_variants_item_fiscal_type_0 import (
    CreateProductResponse201VariantsItemFiscalType0,
)
from .create_product_response_201_variants_item_fiscal_type_0_kind import (
    CreateProductResponse201VariantsItemFiscalType0Kind,
)
from .create_product_response_201_variants_item_images_type_0_item_type_1 import (
    CreateProductResponse201VariantsItemImagesType0ItemType1,
)
from .create_product_response_201_variants_item_metadata_type_0 import (
    CreateProductResponse201VariantsItemMetadataType0,
)
from .create_product_response_201_variants_item_pricing import (
    CreateProductResponse201VariantsItemPricing,
)
from .create_product_response_201_variants_item_pricing_schema import (
    CreateProductResponse201VariantsItemPricingSchema,
)
from .create_product_response_201_variants_item_pricing_type import (
    CreateProductResponse201VariantsItemPricingType,
)
from .create_product_variant_body import CreateProductVariantBody
from .create_product_variant_body_attributes import CreateProductVariantBodyAttributes
from .create_product_variant_body_fiscal_type_0 import (
    CreateProductVariantBodyFiscalType0,
)
from .create_product_variant_body_fiscal_type_0_kind import (
    CreateProductVariantBodyFiscalType0Kind,
)
from .create_product_variant_body_metadata import CreateProductVariantBodyMetadata
from .create_product_variant_body_pricing import CreateProductVariantBodyPricing
from .create_product_variant_body_pricing_billing_frequency import (
    CreateProductVariantBodyPricingBillingFrequency,
)
from .create_product_variant_body_pricing_billing_type import (
    CreateProductVariantBodyPricingBillingType,
)
from .create_product_variant_body_pricing_schema import (
    CreateProductVariantBodyPricingSchema,
)
from .create_product_variant_body_pricing_tiers_item import (
    CreateProductVariantBodyPricingTiersItem,
)
from .create_product_variant_body_pricing_tiers_mode import (
    CreateProductVariantBodyPricingTiersMode,
)
from .create_product_variant_body_pricing_transform_quantity import (
    CreateProductVariantBodyPricingTransformQuantity,
)
from .create_product_variant_body_pricing_transform_quantity_round import (
    CreateProductVariantBodyPricingTransformQuantityRound,
)
from .create_product_variant_body_pricing_trial_interval import (
    CreateProductVariantBodyPricingTrialInterval,
)
from .create_product_variant_body_pricing_type import (
    CreateProductVariantBodyPricingType,
)
from .create_product_variant_body_pricing_usage_aggregation import (
    CreateProductVariantBodyPricingUsageAggregation,
)
from .create_product_variant_body_pricing_usage_type import (
    CreateProductVariantBodyPricingUsageType,
)
from .create_product_variant_response_201 import CreateProductVariantResponse201
from .create_product_variant_response_201_attributes_type_0 import (
    CreateProductVariantResponse201AttributesType0,
)
from .create_product_variant_response_201_fiscal_type_0 import (
    CreateProductVariantResponse201FiscalType0,
)
from .create_product_variant_response_201_fiscal_type_0_kind import (
    CreateProductVariantResponse201FiscalType0Kind,
)
from .create_product_variant_response_201_images_type_0_item_type_1 import (
    CreateProductVariantResponse201ImagesType0ItemType1,
)
from .create_product_variant_response_201_metadata_type_0 import (
    CreateProductVariantResponse201MetadataType0,
)
from .create_product_variant_response_201_pricing import (
    CreateProductVariantResponse201Pricing,
)
from .create_product_variant_response_201_pricing_schema import (
    CreateProductVariantResponse201PricingSchema,
)
from .create_product_variant_response_201_pricing_type import (
    CreateProductVariantResponse201PricingType,
)
from .create_sub_account_body import CreateSubAccountBody
from .create_sub_account_body_platform_fee import CreateSubAccountBodyPlatformFee
from .create_sub_account_body_platform_fee_type import (
    CreateSubAccountBodyPlatformFeeType,
)
from .create_sub_account_kyc_link_response_201 import CreateSubAccountKycLinkResponse201
from .create_sub_account_kyc_link_response_201_status import (
    CreateSubAccountKycLinkResponse201Status,
)
from .create_sub_account_response_201 import CreateSubAccountResponse201
from .create_sub_account_response_201_environment import (
    CreateSubAccountResponse201Environment,
)
from .create_sub_account_response_201_platform_fee_type_0 import (
    CreateSubAccountResponse201PlatformFeeType0,
)
from .create_sub_account_response_201_platform_fee_type_0_type import (
    CreateSubAccountResponse201PlatformFeeType0Type,
)
from .create_subscription_body import CreateSubscriptionBody
from .create_subscription_body_billing import CreateSubscriptionBodyBilling
from .create_subscription_body_billing_address import (
    CreateSubscriptionBodyBillingAddress,
)
from .create_subscription_body_billing_free_trial import (
    CreateSubscriptionBodyBillingFreeTrial,
)
from .create_subscription_body_billing_frequency import (
    CreateSubscriptionBodyBillingFrequency,
)
from .create_subscription_body_callback import CreateSubscriptionBodyCallback
from .create_subscription_body_customer import CreateSubscriptionBodyCustomer
from .create_subscription_body_customer_document import (
    CreateSubscriptionBodyCustomerDocument,
)
from .create_subscription_body_customer_document_type import (
    CreateSubscriptionBodyCustomerDocumentType,
)
from .create_subscription_body_customer_gender import (
    CreateSubscriptionBodyCustomerGender,
)
from .create_subscription_body_customer_metadata import (
    CreateSubscriptionBodyCustomerMetadata,
)
from .create_subscription_body_customer_telephone import (
    CreateSubscriptionBodyCustomerTelephone,
)
from .create_subscription_body_discounts_item import CreateSubscriptionBodyDiscountsItem
from .create_subscription_body_geolocation import CreateSubscriptionBodyGeolocation
from .create_subscription_body_items_item import CreateSubscriptionBodyItemsItem
from .create_subscription_body_items_item_metadata import (
    CreateSubscriptionBodyItemsItemMetadata,
)
from .create_subscription_body_metadata import CreateSubscriptionBodyMetadata
from .create_subscription_body_payment import CreateSubscriptionBodyPayment
from .create_subscription_body_payment_billet import CreateSubscriptionBodyPaymentBillet
from .create_subscription_body_payment_card import CreateSubscriptionBodyPaymentCard
from .create_subscription_body_payment_method import CreateSubscriptionBodyPaymentMethod
from .create_subscription_body_payment_pix import CreateSubscriptionBodyPaymentPix
from .create_subscription_body_shipping import CreateSubscriptionBodyShipping
from .create_subscription_body_splits_item import CreateSubscriptionBodySplitsItem
from .create_subscription_body_splits_item_type import (
    CreateSubscriptionBodySplitsItemType,
)
from .create_subscription_response_201 import CreateSubscriptionResponse201
from .create_subscription_response_201_billing import (
    CreateSubscriptionResponse201Billing,
)
from .create_subscription_response_201_billing_address import (
    CreateSubscriptionResponse201BillingAddress,
)
from .create_subscription_response_201_callback_type_0 import (
    CreateSubscriptionResponse201CallbackType0,
)
from .create_subscription_response_201_cancellation_type_0 import (
    CreateSubscriptionResponse201CancellationType0,
)
from .create_subscription_response_201_cancellation_type_0_canceled_by_type_0 import (
    CreateSubscriptionResponse201CancellationType0CanceledByType0,
)
from .create_subscription_response_201_cancellation_type_0_reason_code_type_0 import (
    CreateSubscriptionResponse201CancellationType0ReasonCodeType0,
)
from .create_subscription_response_201_current_cycle_type_0 import (
    CreateSubscriptionResponse201CurrentCycleType0,
)
from .create_subscription_response_201_customer import (
    CreateSubscriptionResponse201Customer,
)
from .create_subscription_response_201_customer_document_type_0 import (
    CreateSubscriptionResponse201CustomerDocumentType0,
)
from .create_subscription_response_201_customer_metadata_type_0 import (
    CreateSubscriptionResponse201CustomerMetadataType0,
)
from .create_subscription_response_201_customer_telephone_type_0 import (
    CreateSubscriptionResponse201CustomerTelephoneType0,
)
from .create_subscription_response_201_discount_type_0 import (
    CreateSubscriptionResponse201DiscountType0,
)
from .create_subscription_response_201_geolocation_type_0 import (
    CreateSubscriptionResponse201GeolocationType0,
)
from .create_subscription_response_201_items_item import (
    CreateSubscriptionResponse201ItemsItem,
)
from .create_subscription_response_201_items_item_images_type_0_item_type_1 import (
    CreateSubscriptionResponse201ItemsItemImagesType0ItemType1,
)
from .create_subscription_response_201_items_item_metadata_type_0 import (
    CreateSubscriptionResponse201ItemsItemMetadataType0,
)
from .create_subscription_response_201_links import CreateSubscriptionResponse201Links
from .create_subscription_response_201_links_additional_property import (
    CreateSubscriptionResponse201LinksAdditionalProperty,
)
from .create_subscription_response_201_merchant import (
    CreateSubscriptionResponse201Merchant,
)
from .create_subscription_response_201_metadata_type_0 import (
    CreateSubscriptionResponse201MetadataType0,
)
from .create_subscription_response_201_pause_type_0 import (
    CreateSubscriptionResponse201PauseType0,
)
from .create_subscription_response_201_pause_type_0_paused_by_type_0 import (
    CreateSubscriptionResponse201PauseType0PausedByType0,
)
from .create_subscription_response_201_pause_type_0_reason_code_type_0 import (
    CreateSubscriptionResponse201PauseType0ReasonCodeType0,
)
from .create_subscription_response_201_renewal_terms_type_0 import (
    CreateSubscriptionResponse201RenewalTermsType0,
)
from .create_subscription_response_201_renewal_terms_type_0_discount_method_type_0 import (
    CreateSubscriptionResponse201RenewalTermsType0DiscountMethodType0,
)
from .create_subscription_response_201_shipping_type_0 import (
    CreateSubscriptionResponse201ShippingType0,
)
from .create_subscription_response_201_splits_type_0_item import (
    CreateSubscriptionResponse201SplitsType0Item,
)
from .create_subscription_response_201_status import CreateSubscriptionResponse201Status
from .create_transaction_body import CreateTransactionBody
from .create_transaction_body_billing import CreateTransactionBodyBilling
from .create_transaction_body_billing_address import CreateTransactionBodyBillingAddress
from .create_transaction_body_callback import CreateTransactionBodyCallback
from .create_transaction_body_customer import CreateTransactionBodyCustomer
from .create_transaction_body_customer_document import (
    CreateTransactionBodyCustomerDocument,
)
from .create_transaction_body_customer_document_type import (
    CreateTransactionBodyCustomerDocumentType,
)
from .create_transaction_body_customer_gender import CreateTransactionBodyCustomerGender
from .create_transaction_body_customer_metadata import (
    CreateTransactionBodyCustomerMetadata,
)
from .create_transaction_body_customer_telephone import (
    CreateTransactionBodyCustomerTelephone,
)
from .create_transaction_body_discounts_item import CreateTransactionBodyDiscountsItem
from .create_transaction_body_geolocation import CreateTransactionBodyGeolocation
from .create_transaction_body_items_item import CreateTransactionBodyItemsItem
from .create_transaction_body_items_item_metadata import (
    CreateTransactionBodyItemsItemMetadata,
)
from .create_transaction_body_items_item_pricing import (
    CreateTransactionBodyItemsItemPricing,
)
from .create_transaction_body_metadata import CreateTransactionBodyMetadata
from .create_transaction_body_payment import CreateTransactionBodyPayment
from .create_transaction_body_payment_billet import CreateTransactionBodyPaymentBillet
from .create_transaction_body_payment_billet_billing_instructions import (
    CreateTransactionBodyPaymentBilletBillingInstructions,
)
from .create_transaction_body_payment_billet_billing_instructions_discounts_item import (
    CreateTransactionBodyPaymentBilletBillingInstructionsDiscountsItem,
)
from .create_transaction_body_payment_billet_billing_instructions_discounts_item_mode import (
    CreateTransactionBodyPaymentBilletBillingInstructionsDiscountsItemMode,
)
from .create_transaction_body_payment_billet_billing_instructions_interest import (
    CreateTransactionBodyPaymentBilletBillingInstructionsInterest,
)
from .create_transaction_body_payment_billet_billing_instructions_interest_mode import (
    CreateTransactionBodyPaymentBilletBillingInstructionsInterestMode,
)
from .create_transaction_body_payment_billet_billing_instructions_late_fee import (
    CreateTransactionBodyPaymentBilletBillingInstructionsLateFee,
)
from .create_transaction_body_payment_billet_billing_instructions_late_fee_mode import (
    CreateTransactionBodyPaymentBilletBillingInstructionsLateFeeMode,
)
from .create_transaction_body_payment_card import CreateTransactionBodyPaymentCard
from .create_transaction_body_payment_method import CreateTransactionBodyPaymentMethod
from .create_transaction_body_payment_nupay import CreateTransactionBodyPaymentNupay
from .create_transaction_body_payment_pix import CreateTransactionBodyPaymentPix
from .create_transaction_body_payment_pix_billing_instructions import (
    CreateTransactionBodyPaymentPixBillingInstructions,
)
from .create_transaction_body_payment_pix_billing_instructions_discounts_item import (
    CreateTransactionBodyPaymentPixBillingInstructionsDiscountsItem,
)
from .create_transaction_body_payment_pix_billing_instructions_discounts_item_mode import (
    CreateTransactionBodyPaymentPixBillingInstructionsDiscountsItemMode,
)
from .create_transaction_body_payment_pix_billing_instructions_interest import (
    CreateTransactionBodyPaymentPixBillingInstructionsInterest,
)
from .create_transaction_body_payment_pix_billing_instructions_interest_mode import (
    CreateTransactionBodyPaymentPixBillingInstructionsInterestMode,
)
from .create_transaction_body_payment_pix_billing_instructions_late_fee import (
    CreateTransactionBodyPaymentPixBillingInstructionsLateFee,
)
from .create_transaction_body_payment_pix_billing_instructions_late_fee_mode import (
    CreateTransactionBodyPaymentPixBillingInstructionsLateFeeMode,
)
from .create_transaction_body_shipping import CreateTransactionBodyShipping
from .create_transaction_body_splits_item import CreateTransactionBodySplitsItem
from .create_transaction_body_splits_item_type import (
    CreateTransactionBodySplitsItemType,
)
from .create_transaction_body_utm import CreateTransactionBodyUtm
from .create_transaction_response_201 import CreateTransactionResponse201
from .create_transaction_response_201_billing import CreateTransactionResponse201Billing
from .create_transaction_response_201_billing_address import (
    CreateTransactionResponse201BillingAddress,
)
from .create_transaction_response_201_callback_type_0 import (
    CreateTransactionResponse201CallbackType0,
)
from .create_transaction_response_201_customer_type_0 import (
    CreateTransactionResponse201CustomerType0,
)
from .create_transaction_response_201_customer_type_0_document import (
    CreateTransactionResponse201CustomerType0Document,
)
from .create_transaction_response_201_customer_type_0_telephone import (
    CreateTransactionResponse201CustomerType0Telephone,
)
from .create_transaction_response_201_delivery import (
    CreateTransactionResponse201Delivery,
)
from .create_transaction_response_201_delivery_state import (
    CreateTransactionResponse201DeliveryState,
)
from .create_transaction_response_201_discount_type_0 import (
    CreateTransactionResponse201DiscountType0,
)
from .create_transaction_response_201_disputes_type_0_item import (
    CreateTransactionResponse201DisputesType0Item,
)
from .create_transaction_response_201_disputes_type_0_item_deadline_type_0 import (
    CreateTransactionResponse201DisputesType0ItemDeadlineType0,
)
from .create_transaction_response_201_disputes_type_0_item_outcome_type_0 import (
    CreateTransactionResponse201DisputesType0ItemOutcomeType0,
)
from .create_transaction_response_201_items_type_0_item import (
    CreateTransactionResponse201ItemsType0Item,
)
from .create_transaction_response_201_links import CreateTransactionResponse201Links
from .create_transaction_response_201_links_additional_property import (
    CreateTransactionResponse201LinksAdditionalProperty,
)
from .create_transaction_response_201_merchant import (
    CreateTransactionResponse201Merchant,
)
from .create_transaction_response_201_method import CreateTransactionResponse201Method
from .create_transaction_response_201_payment import CreateTransactionResponse201Payment
from .create_transaction_response_201_payment_group_type_0 import (
    CreateTransactionResponse201PaymentGroupType0,
)
from .create_transaction_response_201_payment_group_type_0_method import (
    CreateTransactionResponse201PaymentGroupType0Method,
)
from .create_transaction_response_201_payment_group_type_0_status import (
    CreateTransactionResponse201PaymentGroupType0Status,
)
from .create_transaction_response_201_payment_provider import (
    CreateTransactionResponse201PaymentProvider,
)
from .create_transaction_response_201_payment_refused_type_0 import (
    CreateTransactionResponse201PaymentRefusedType0,
)
from .create_transaction_response_201_payment_refused_type_0_category import (
    CreateTransactionResponse201PaymentRefusedType0Category,
)
from .create_transaction_response_201_payment_refused_type_0_code import (
    CreateTransactionResponse201PaymentRefusedType0Code,
)
from .create_transaction_response_201_payment_refused_type_0_type import (
    CreateTransactionResponse201PaymentRefusedType0Type,
)
from .create_transaction_response_201_payment_version import (
    CreateTransactionResponse201PaymentVersion,
)
from .create_transaction_response_201_receivables_type_0_item import (
    CreateTransactionResponse201ReceivablesType0Item,
)
from .create_transaction_response_201_refunds_type_0_item import (
    CreateTransactionResponse201RefundsType0Item,
)
from .create_transaction_response_201_splits_type_0_item import (
    CreateTransactionResponse201SplitsType0Item,
)
from .create_transaction_response_201_status import CreateTransactionResponse201Status
from .create_transaction_response_201_timeline_item import (
    CreateTransactionResponse201TimelineItem,
)
from .create_transaction_response_201_utm_type_0 import (
    CreateTransactionResponse201UtmType0,
)
from .create_wallet_body import CreateWalletBody
from .create_wallet_response_201 import CreateWalletResponse201
from .create_wallet_response_201_links import CreateWalletResponse201Links
from .create_wallet_response_201_links_additional_property import (
    CreateWalletResponse201LinksAdditionalProperty,
)
from .create_wallet_response_201_merchant import CreateWalletResponse201Merchant
from .create_webhook_endpoint_body import CreateWebhookEndpointBody
from .create_webhook_endpoint_body_events_item import (
    CreateWebhookEndpointBodyEventsItem,
)
from .create_webhook_endpoint_body_metadata import CreateWebhookEndpointBodyMetadata
from .create_webhook_endpoint_response_201 import CreateWebhookEndpointResponse201
from .create_webhook_endpoint_response_201_created_by_app_type_0 import (
    CreateWebhookEndpointResponse201CreatedByAppType0,
)
from .create_webhook_endpoint_response_201_disabled_reason_type_0 import (
    CreateWebhookEndpointResponse201DisabledReasonType0,
)
from .create_webhook_endpoint_response_201_links import (
    CreateWebhookEndpointResponse201Links,
)
from .create_webhook_endpoint_response_201_links_additional_property import (
    CreateWebhookEndpointResponse201LinksAdditionalProperty,
)
from .create_webhook_endpoint_response_201_merchant import (
    CreateWebhookEndpointResponse201Merchant,
)
from .create_webhook_endpoint_response_201_metadata_type_0 import (
    CreateWebhookEndpointResponse201MetadataType0,
)
from .create_withdrawal_body import CreateWithdrawalBody
from .create_withdrawal_response_201 import CreateWithdrawalResponse201
from .create_withdrawal_response_201_links import CreateWithdrawalResponse201Links
from .create_withdrawal_response_201_links_additional_property import (
    CreateWithdrawalResponse201LinksAdditionalProperty,
)
from .create_withdrawal_response_201_merchant import CreateWithdrawalResponse201Merchant
from .create_withdrawal_response_201_receiving_bank_account_type_0 import (
    CreateWithdrawalResponse201ReceivingBankAccountType0,
)
from .delete_address_response_200 import DeleteAddressResponse200
from .delete_address_response_200_links import DeleteAddressResponse200Links
from .delete_address_response_200_links_additional_property import (
    DeleteAddressResponse200LinksAdditionalProperty,
)
from .delete_address_response_200_merchant import DeleteAddressResponse200Merchant
from .delete_card_response_200 import DeleteCardResponse200
from .delete_card_response_200_links import DeleteCardResponse200Links
from .delete_card_response_200_links_additional_property import (
    DeleteCardResponse200LinksAdditionalProperty,
)
from .delete_card_response_200_merchant import DeleteCardResponse200Merchant
from .delete_checkout_payment_link_response_200 import (
    DeleteCheckoutPaymentLinkResponse200,
)
from .delete_checkout_payment_link_response_200_resource import (
    DeleteCheckoutPaymentLinkResponse200Resource,
)
from .delete_checkout_session_response_200 import DeleteCheckoutSessionResponse200
from .delete_checkout_session_response_200_resource import (
    DeleteCheckoutSessionResponse200Resource,
)
from .delete_coupon_response_200 import DeleteCouponResponse200
from .delete_coupon_response_200_resource import DeleteCouponResponse200Resource
from .delete_customer_response_200 import DeleteCustomerResponse200
from .delete_customer_response_200_links import DeleteCustomerResponse200Links
from .delete_customer_response_200_links_additional_property import (
    DeleteCustomerResponse200LinksAdditionalProperty,
)
from .delete_customer_response_200_merchant import DeleteCustomerResponse200Merchant
from .delete_marketplace_plan_response_200 import DeleteMarketplacePlanResponse200
from .delete_product_response_200 import DeleteProductResponse200
from .delete_product_response_200_resource import DeleteProductResponse200Resource
from .delete_product_variant_response_200 import DeleteProductVariantResponse200
from .delete_product_variant_response_200_resource import (
    DeleteProductVariantResponse200Resource,
)
from .delete_variant_response_200 import DeleteVariantResponse200
from .delete_variant_response_200_resource import DeleteVariantResponse200Resource
from .delete_wallet_response_200 import DeleteWalletResponse200
from .delete_wallet_response_200_links import DeleteWalletResponse200Links
from .delete_wallet_response_200_links_additional_property import (
    DeleteWalletResponse200LinksAdditionalProperty,
)
from .delete_wallet_response_200_merchant import DeleteWalletResponse200Merchant
from .delete_webhook_endpoint_response_200 import DeleteWebhookEndpointResponse200
from .delete_webhook_endpoint_response_200_links import (
    DeleteWebhookEndpointResponse200Links,
)
from .delete_webhook_endpoint_response_200_links_additional_property import (
    DeleteWebhookEndpointResponse200LinksAdditionalProperty,
)
from .delete_webhook_endpoint_response_200_merchant import (
    DeleteWebhookEndpointResponse200Merchant,
)
from .get_address_response_200 import GetAddressResponse200
from .get_address_response_200_links import GetAddressResponse200Links
from .get_address_response_200_links_additional_property import (
    GetAddressResponse200LinksAdditionalProperty,
)
from .get_address_response_200_merchant import GetAddressResponse200Merchant
from .get_address_response_200_metadata_type_0 import GetAddressResponse200MetadataType0
from .get_address_response_200_owner_type import GetAddressResponse200OwnerType
from .get_balance_response_200 import GetBalanceResponse200
from .get_balance_response_200_merchant import GetBalanceResponse200Merchant
from .get_card_response_200 import GetCardResponse200
from .get_card_response_200_links import GetCardResponse200Links
from .get_card_response_200_links_additional_property import (
    GetCardResponse200LinksAdditionalProperty,
)
from .get_card_response_200_merchant import GetCardResponse200Merchant
from .get_checkout_payment_link_response_200 import GetCheckoutPaymentLinkResponse200
from .get_checkout_payment_link_response_200_custom_inputs_type_0_item import (
    GetCheckoutPaymentLinkResponse200CustomInputsType0Item,
)
from .get_checkout_payment_link_response_200_items_item import (
    GetCheckoutPaymentLinkResponse200ItemsItem,
)
from .get_checkout_payment_link_response_200_metadata_type_0 import (
    GetCheckoutPaymentLinkResponse200MetadataType0,
)
from .get_checkout_session_behavior_response_200 import (
    GetCheckoutSessionBehaviorResponse200,
)
from .get_checkout_session_behavior_response_200_behavior_type_0 import (
    GetCheckoutSessionBehaviorResponse200BehaviorType0,
)
from .get_checkout_session_behavior_response_200_engagement import (
    GetCheckoutSessionBehaviorResponse200Engagement,
)
from .get_checkout_session_behavior_response_200_insights_type_0 import (
    GetCheckoutSessionBehaviorResponse200InsightsType0,
)
from .get_checkout_session_behavior_response_200_insights_type_0_friction_points_item import (
    GetCheckoutSessionBehaviorResponse200InsightsType0FrictionPointsItem,
)
from .get_checkout_session_behavior_response_200_insights_type_0_friction_points_item_severity import (
    GetCheckoutSessionBehaviorResponse200InsightsType0FrictionPointsItemSeverity,
)
from .get_checkout_session_behavior_response_200_insights_type_0_recommended_action import (
    GetCheckoutSessionBehaviorResponse200InsightsType0RecommendedAction,
)
from .get_checkout_session_behavior_response_200_insights_type_0_stage import (
    GetCheckoutSessionBehaviorResponse200InsightsType0Stage,
)
from .get_checkout_session_behavior_response_200_object import (
    GetCheckoutSessionBehaviorResponse200Object,
)
from .get_checkout_session_response_200 import GetCheckoutSessionResponse200
from .get_checkout_session_response_200_address_type_0 import (
    GetCheckoutSessionResponse200AddressType0,
)
from .get_checkout_session_response_200_cookies_type_0 import (
    GetCheckoutSessionResponse200CookiesType0,
)
from .get_checkout_session_response_200_coupons_item import (
    GetCheckoutSessionResponse200CouponsItem,
)
from .get_checkout_session_response_200_currency import (
    GetCheckoutSessionResponse200Currency,
)
from .get_checkout_session_response_200_custom_field_answers_type_0_item import (
    GetCheckoutSessionResponse200CustomFieldAnswersType0Item,
)
from .get_checkout_session_response_200_custom_fields_type_0 import (
    GetCheckoutSessionResponse200CustomFieldsType0,
)
from .get_checkout_session_response_200_customer_type_0 import (
    GetCheckoutSessionResponse200CustomerType0,
)
from .get_checkout_session_response_200_installments_type_0 import (
    GetCheckoutSessionResponse200InstallmentsType0,
)
from .get_checkout_session_response_200_line_items_item import (
    GetCheckoutSessionResponse200LineItemsItem,
)
from .get_checkout_session_response_200_line_items_item_metadata_type_0 import (
    GetCheckoutSessionResponse200LineItemsItemMetadataType0,
)
from .get_checkout_session_response_200_metadata_type_0 import (
    GetCheckoutSessionResponse200MetadataType0,
)
from .get_checkout_session_response_200_object import (
    GetCheckoutSessionResponse200Object,
)
from .get_checkout_session_response_200_payment_methods_item_type_1 import (
    GetCheckoutSessionResponse200PaymentMethodsItemType1,
)
from .get_checkout_session_response_200_payment_selection_type_0 import (
    GetCheckoutSessionResponse200PaymentSelectionType0,
)
from .get_checkout_session_response_200_redirect_urls import (
    GetCheckoutSessionResponse200RedirectUrls,
)
from .get_checkout_session_response_200_status import (
    GetCheckoutSessionResponse200Status,
)
from .get_checkout_session_response_200_totals import (
    GetCheckoutSessionResponse200Totals,
)
from .get_checkout_session_response_200_utm_type_0 import (
    GetCheckoutSessionResponse200UtmType0,
)
from .get_company_fees_response_200 import GetCompanyFeesResponse200
from .get_company_fees_response_200_priced_by_type_0 import (
    GetCompanyFeesResponse200PricedByType0,
)
from .get_company_fees_response_200_priced_by_type_0_platform import (
    GetCompanyFeesResponse200PricedByType0Platform,
)
from .get_company_fees_response_200_priced_by_type_0_source import (
    GetCompanyFeesResponse200PricedByType0Source,
)
from .get_company_fees_response_200_release_days_type_0 import (
    GetCompanyFeesResponse200ReleaseDaysType0,
)
from .get_company_fees_response_200_withdrawal import (
    GetCompanyFeesResponse200Withdrawal,
)
from .get_company_fees_response_200_withdrawal_window import (
    GetCompanyFeesResponse200WithdrawalWindow,
)
from .get_company_fees_response_200_withdrawal_window_closed_because_type_0 import (
    GetCompanyFeesResponse200WithdrawalWindowClosedBecauseType0,
)
from .get_coupon_response_200 import GetCouponResponse200
from .get_coupon_response_200_scope import GetCouponResponse200Scope
from .get_coupon_response_200_type import GetCouponResponse200Type
from .get_customer_response_200 import GetCustomerResponse200
from .get_customer_response_200_addresses_item import (
    GetCustomerResponse200AddressesItem,
)
from .get_customer_response_200_addresses_item_links import (
    GetCustomerResponse200AddressesItemLinks,
)
from .get_customer_response_200_addresses_item_links_additional_property import (
    GetCustomerResponse200AddressesItemLinksAdditionalProperty,
)
from .get_customer_response_200_addresses_item_merchant import (
    GetCustomerResponse200AddressesItemMerchant,
)
from .get_customer_response_200_addresses_item_metadata_type_0 import (
    GetCustomerResponse200AddressesItemMetadataType0,
)
from .get_customer_response_200_addresses_item_owner_type import (
    GetCustomerResponse200AddressesItemOwnerType,
)
from .get_customer_response_200_cards_item import GetCustomerResponse200CardsItem
from .get_customer_response_200_cards_item_links import (
    GetCustomerResponse200CardsItemLinks,
)
from .get_customer_response_200_cards_item_links_additional_property import (
    GetCustomerResponse200CardsItemLinksAdditionalProperty,
)
from .get_customer_response_200_cards_item_merchant import (
    GetCustomerResponse200CardsItemMerchant,
)
from .get_customer_response_200_document_type_0 import (
    GetCustomerResponse200DocumentType0,
)
from .get_customer_response_200_document_type_0_type_type_0 import (
    GetCustomerResponse200DocumentType0TypeType0,
)
from .get_customer_response_200_links import GetCustomerResponse200Links
from .get_customer_response_200_links_additional_property import (
    GetCustomerResponse200LinksAdditionalProperty,
)
from .get_customer_response_200_merchant import GetCustomerResponse200Merchant
from .get_customer_response_200_metadata_type_0 import (
    GetCustomerResponse200MetadataType0,
)
from .get_customer_response_200_subscriptions_item import (
    GetCustomerResponse200SubscriptionsItem,
)
from .get_customer_response_200_subscriptions_item_billing import (
    GetCustomerResponse200SubscriptionsItemBilling,
)
from .get_customer_response_200_subscriptions_item_billing_address import (
    GetCustomerResponse200SubscriptionsItemBillingAddress,
)
from .get_customer_response_200_subscriptions_item_callback_type_0 import (
    GetCustomerResponse200SubscriptionsItemCallbackType0,
)
from .get_customer_response_200_subscriptions_item_cancellation_type_0 import (
    GetCustomerResponse200SubscriptionsItemCancellationType0,
)
from .get_customer_response_200_subscriptions_item_cancellation_type_0_canceled_by_type_0 import (
    GetCustomerResponse200SubscriptionsItemCancellationType0CanceledByType0,
)
from .get_customer_response_200_subscriptions_item_cancellation_type_0_reason_code_type_0 import (
    GetCustomerResponse200SubscriptionsItemCancellationType0ReasonCodeType0,
)
from .get_customer_response_200_subscriptions_item_current_cycle_type_0 import (
    GetCustomerResponse200SubscriptionsItemCurrentCycleType0,
)
from .get_customer_response_200_subscriptions_item_customer import (
    GetCustomerResponse200SubscriptionsItemCustomer,
)
from .get_customer_response_200_subscriptions_item_customer_document_type_0 import (
    GetCustomerResponse200SubscriptionsItemCustomerDocumentType0,
)
from .get_customer_response_200_subscriptions_item_customer_metadata_type_0 import (
    GetCustomerResponse200SubscriptionsItemCustomerMetadataType0,
)
from .get_customer_response_200_subscriptions_item_customer_telephone_type_0 import (
    GetCustomerResponse200SubscriptionsItemCustomerTelephoneType0,
)
from .get_customer_response_200_subscriptions_item_discount_type_0 import (
    GetCustomerResponse200SubscriptionsItemDiscountType0,
)
from .get_customer_response_200_subscriptions_item_geolocation_type_0 import (
    GetCustomerResponse200SubscriptionsItemGeolocationType0,
)
from .get_customer_response_200_subscriptions_item_items_item import (
    GetCustomerResponse200SubscriptionsItemItemsItem,
)
from .get_customer_response_200_subscriptions_item_items_item_images_type_0_item_type_1 import (
    GetCustomerResponse200SubscriptionsItemItemsItemImagesType0ItemType1,
)
from .get_customer_response_200_subscriptions_item_items_item_metadata_type_0 import (
    GetCustomerResponse200SubscriptionsItemItemsItemMetadataType0,
)
from .get_customer_response_200_subscriptions_item_links import (
    GetCustomerResponse200SubscriptionsItemLinks,
)
from .get_customer_response_200_subscriptions_item_links_additional_property import (
    GetCustomerResponse200SubscriptionsItemLinksAdditionalProperty,
)
from .get_customer_response_200_subscriptions_item_merchant import (
    GetCustomerResponse200SubscriptionsItemMerchant,
)
from .get_customer_response_200_subscriptions_item_metadata_type_0 import (
    GetCustomerResponse200SubscriptionsItemMetadataType0,
)
from .get_customer_response_200_subscriptions_item_pause_type_0 import (
    GetCustomerResponse200SubscriptionsItemPauseType0,
)
from .get_customer_response_200_subscriptions_item_pause_type_0_paused_by_type_0 import (
    GetCustomerResponse200SubscriptionsItemPauseType0PausedByType0,
)
from .get_customer_response_200_subscriptions_item_pause_type_0_reason_code_type_0 import (
    GetCustomerResponse200SubscriptionsItemPauseType0ReasonCodeType0,
)
from .get_customer_response_200_subscriptions_item_renewal_terms_type_0 import (
    GetCustomerResponse200SubscriptionsItemRenewalTermsType0,
)
from .get_customer_response_200_subscriptions_item_renewal_terms_type_0_discount_method_type_0 import (
    GetCustomerResponse200SubscriptionsItemRenewalTermsType0DiscountMethodType0,
)
from .get_customer_response_200_subscriptions_item_shipping_type_0 import (
    GetCustomerResponse200SubscriptionsItemShippingType0,
)
from .get_customer_response_200_subscriptions_item_splits_type_0_item import (
    GetCustomerResponse200SubscriptionsItemSplitsType0Item,
)
from .get_customer_response_200_subscriptions_item_status import (
    GetCustomerResponse200SubscriptionsItemStatus,
)
from .get_customer_response_200_telephone_type_0 import (
    GetCustomerResponse200TelephoneType0,
)
from .get_customer_response_200_transactions_item import (
    GetCustomerResponse200TransactionsItem,
)
from .get_customer_response_200_transactions_item_customer_type_0 import (
    GetCustomerResponse200TransactionsItemCustomerType0,
)
from .get_customer_response_200_transactions_item_delivery_type_0 import (
    GetCustomerResponse200TransactionsItemDeliveryType0,
)
from .get_customer_response_200_transactions_item_delivery_type_0_state import (
    GetCustomerResponse200TransactionsItemDeliveryType0State,
)
from .get_customer_response_200_transactions_item_items_summary_type_0 import (
    GetCustomerResponse200TransactionsItemItemsSummaryType0,
)
from .get_dispute_response_200 import GetDisputeResponse200
from .get_dispute_response_200_deadline import GetDisputeResponse200Deadline
from .get_dispute_response_200_evidence import GetDisputeResponse200Evidence
from .get_dispute_response_200_outcome_type_0 import GetDisputeResponse200OutcomeType0
from .get_dispute_response_200_reason_category import (
    GetDisputeResponse200ReasonCategory,
)
from .get_dispute_response_200_status import GetDisputeResponse200Status
from .get_kyc_document_requirements_response_200 import (
    GetKycDocumentRequirementsResponse200,
)
from .get_kyc_document_requirements_response_200_capture_quality import (
    GetKycDocumentRequirementsResponse200CaptureQuality,
)
from .get_kyc_document_requirements_response_200_document_type_type_0 import (
    GetKycDocumentRequirementsResponse200DocumentTypeType0,
)
from .get_kyc_document_requirements_response_200_requirements_item import (
    GetKycDocumentRequirementsResponse200RequirementsItem,
)
from .get_kyc_document_requirements_response_200_requirements_item_alternatives_item import (
    GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItem,
)
from .get_kyc_document_requirements_response_200_requirements_item_alternatives_item_documents_item import (
    GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemDocumentsItem,
)
from .get_kyc_document_requirements_response_200_requirements_item_alternatives_item_documents_item_file import (
    GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemDocumentsItemFile,
)
from .get_kyc_document_requirements_response_200_requirements_item_alternatives_item_documents_item_side import (
    GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemDocumentsItemSide,
)
from .get_kyc_document_requirements_response_200_requirements_item_alternatives_item_documents_item_status import (
    GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemDocumentsItemStatus,
)
from .get_kyc_document_requirements_response_200_requirements_item_alternatives_item_status import (
    GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemStatus,
)
from .get_kyc_document_requirements_response_200_requirements_item_status import (
    GetKycDocumentRequirementsResponse200RequirementsItemStatus,
)
from .get_kyc_document_requirements_response_200_requirements_item_subject import (
    GetKycDocumentRequirementsResponse200RequirementsItemSubject,
)
from .get_kyc_document_requirements_response_200_unclassified_item import (
    GetKycDocumentRequirementsResponse200UnclassifiedItem,
)
from .get_kyc_document_requirements_response_200_unclassified_item_status import (
    GetKycDocumentRequirementsResponse200UnclassifiedItemStatus,
)
from .get_kyc_document_types_response_200 import GetKycDocumentTypesResponse200
from .get_kyc_document_types_response_200_accepted_item import (
    GetKycDocumentTypesResponse200AcceptedItem,
)
from .get_kyc_document_types_response_200_allowed_item import (
    GetKycDocumentTypesResponse200AllowedItem,
)
from .get_kyc_document_types_response_200_invite_unlockable_item import (
    GetKycDocumentTypesResponse200InviteUnlockableItem,
)
from .get_kyc_document_types_response_200_redeemed_invite_type_0 import (
    GetKycDocumentTypesResponse200RedeemedInviteType0,
)
from .get_kyc_document_types_response_200_redeemed_invite_type_0_document_type import (
    GetKycDocumentTypesResponse200RedeemedInviteType0DocumentType,
)
from .get_kyc_document_types_response_200_redeemed_invite_type_0_unlocks_item import (
    GetKycDocumentTypesResponse200RedeemedInviteType0UnlocksItem,
)
from .get_marketplace_plan_response_200 import GetMarketplacePlanResponse200
from .get_marketplace_plan_response_200_boleto import (
    GetMarketplacePlanResponse200Boleto,
)
from .get_marketplace_plan_response_200_card_brand_fees_type_0_item import (
    GetMarketplacePlanResponse200CardBrandFeesType0Item,
)
from .get_marketplace_plan_response_200_credit import (
    GetMarketplacePlanResponse200Credit,
)
from .get_marketplace_plan_response_200_credit_installments_type_0_item import (
    GetMarketplacePlanResponse200CreditInstallmentsType0Item,
)
from .get_marketplace_plan_response_200_debit import GetMarketplacePlanResponse200Debit
from .get_marketplace_plan_response_200_pix import GetMarketplacePlanResponse200Pix
from .get_marketplace_status_response_200 import GetMarketplaceStatusResponse200
from .get_marketplace_status_response_200_approval_status_type_0 import (
    GetMarketplaceStatusResponse200ApprovalStatusType0,
)
from .get_product_response_200 import GetProductResponse200
from .get_product_response_200_fiscal_type_0 import GetProductResponse200FiscalType0
from .get_product_response_200_fiscal_type_0_kind import (
    GetProductResponse200FiscalType0Kind,
)
from .get_product_response_200_images_type_0_item_type_1 import (
    GetProductResponse200ImagesType0ItemType1,
)
from .get_product_response_200_type import GetProductResponse200Type
from .get_product_response_200_variants_item import GetProductResponse200VariantsItem
from .get_product_response_200_variants_item_attributes_type_0 import (
    GetProductResponse200VariantsItemAttributesType0,
)
from .get_product_response_200_variants_item_fiscal_type_0 import (
    GetProductResponse200VariantsItemFiscalType0,
)
from .get_product_response_200_variants_item_fiscal_type_0_kind import (
    GetProductResponse200VariantsItemFiscalType0Kind,
)
from .get_product_response_200_variants_item_images_type_0_item_type_1 import (
    GetProductResponse200VariantsItemImagesType0ItemType1,
)
from .get_product_response_200_variants_item_metadata_type_0 import (
    GetProductResponse200VariantsItemMetadataType0,
)
from .get_product_response_200_variants_item_pricing import (
    GetProductResponse200VariantsItemPricing,
)
from .get_product_response_200_variants_item_pricing_schema import (
    GetProductResponse200VariantsItemPricingSchema,
)
from .get_product_response_200_variants_item_pricing_type import (
    GetProductResponse200VariantsItemPricingType,
)
from .get_product_variant_response_200 import GetProductVariantResponse200
from .get_product_variant_response_200_attributes_type_0 import (
    GetProductVariantResponse200AttributesType0,
)
from .get_product_variant_response_200_fiscal_type_0 import (
    GetProductVariantResponse200FiscalType0,
)
from .get_product_variant_response_200_fiscal_type_0_kind import (
    GetProductVariantResponse200FiscalType0Kind,
)
from .get_product_variant_response_200_images_type_0_item_type_1 import (
    GetProductVariantResponse200ImagesType0ItemType1,
)
from .get_product_variant_response_200_metadata_type_0 import (
    GetProductVariantResponse200MetadataType0,
)
from .get_product_variant_response_200_pricing import (
    GetProductVariantResponse200Pricing,
)
from .get_product_variant_response_200_pricing_schema import (
    GetProductVariantResponse200PricingSchema,
)
from .get_product_variant_response_200_pricing_type import (
    GetProductVariantResponse200PricingType,
)
from .get_public_pricing_response_200 import GetPublicPricingResponse200
from .get_public_pricing_response_200_currency import (
    GetPublicPricingResponse200Currency,
)
from .get_public_pricing_response_200_fees_type_0 import (
    GetPublicPricingResponse200FeesType0,
)
from .get_public_pricing_response_200_fees_type_0_withdrawal import (
    GetPublicPricingResponse200FeesType0Withdrawal,
)
from .get_public_pricing_response_200_installment_interest import (
    GetPublicPricingResponse200InstallmentInterest,
)
from .get_public_pricing_response_200_object import GetPublicPricingResponse200Object
from .get_public_pricing_response_200_products_item import (
    GetPublicPricingResponse200ProductsItem,
)
from .get_public_pricing_response_200_products_item_kind import (
    GetPublicPricingResponse200ProductsItemKind,
)
from .get_public_pricing_response_200_products_item_plans_item import (
    GetPublicPricingResponse200ProductsItemPlansItem,
)
from .get_public_pricing_response_200_products_item_plans_item_features import (
    GetPublicPricingResponse200ProductsItemPlansItemFeatures,
)
from .get_public_pricing_response_200_products_item_plans_item_interval import (
    GetPublicPricingResponse200ProductsItemPlansItemInterval,
)
from .get_public_pricing_response_200_products_item_plans_item_items_item import (
    GetPublicPricingResponse200ProductsItemPlansItemItemsItem,
)
from .get_public_pricing_response_200_products_item_plans_item_items_item_meters_item import (
    GetPublicPricingResponse200ProductsItemPlansItemItemsItemMetersItem,
)
from .get_public_pricing_response_200_products_item_plans_item_items_item_meters_item_overage_policy import (
    GetPublicPricingResponse200ProductsItemPlansItemItemsItemMetersItemOveragePolicy,
)
from .get_public_pricing_response_200_products_item_plans_item_items_item_meters_item_unit import (
    GetPublicPricingResponse200ProductsItemPlansItemItemsItemMetersItemUnit,
)
from .get_public_pricing_response_200_products_item_plans_item_items_item_plan import (
    GetPublicPricingResponse200ProductsItemPlansItemItemsItemPlan,
)
from .get_public_pricing_response_200_products_item_plans_item_items_item_product import (
    GetPublicPricingResponse200ProductsItemPlansItemItemsItemProduct,
)
from .get_public_pricing_response_200_products_item_plans_item_items_item_product_kind import (
    GetPublicPricingResponse200ProductsItemPlansItemItemsItemProductKind,
)
from .get_public_pricing_response_200_products_item_plans_item_meters_item import (
    GetPublicPricingResponse200ProductsItemPlansItemMetersItem,
)
from .get_public_pricing_response_200_products_item_plans_item_meters_item_overage_policy import (
    GetPublicPricingResponse200ProductsItemPlansItemMetersItemOveragePolicy,
)
from .get_public_pricing_response_200_products_item_plans_item_meters_item_unit import (
    GetPublicPricingResponse200ProductsItemPlansItemMetersItemUnit,
)
from .get_public_pricing_response_200_usage import GetPublicPricingResponse200Usage
from .get_public_pricing_response_200_usage_domains import (
    GetPublicPricingResponse200UsageDomains,
)
from .get_public_pricing_response_200_usage_smartops import (
    GetPublicPricingResponse200UsageSmartops,
)
from .get_public_pricing_response_200_usage_smartops_whatsapp import (
    GetPublicPricingResponse200UsageSmartopsWhatsapp,
)
from .get_receivable_response_200 import GetReceivableResponse200
from .get_receivable_response_200_links import GetReceivableResponse200Links
from .get_receivable_response_200_links_additional_property import (
    GetReceivableResponse200LinksAdditionalProperty,
)
from .get_receivable_response_200_merchant import GetReceivableResponse200Merchant
from .get_sub_account_closure_request_response_200 import (
    GetSubAccountClosureRequestResponse200,
)
from .get_sub_account_closure_request_response_200_blockers_item import (
    GetSubAccountClosureRequestResponse200BlockersItem,
)
from .get_sub_account_closure_request_response_200_status import (
    GetSubAccountClosureRequestResponse200Status,
)
from .get_sub_account_kyc_link_response_200 import GetSubAccountKycLinkResponse200
from .get_sub_account_onboarding_response_200 import GetSubAccountOnboardingResponse200
from .get_sub_account_onboarding_response_200_documents import (
    GetSubAccountOnboardingResponse200Documents,
)
from .get_sub_account_onboarding_response_200_documents_document_type_type_0 import (
    GetSubAccountOnboardingResponse200DocumentsDocumentTypeType0,
)
from .get_sub_account_onboarding_response_200_documents_requirements_item import (
    GetSubAccountOnboardingResponse200DocumentsRequirementsItem,
)
from .get_sub_account_onboarding_response_200_documents_requirements_item_alternatives_item import (
    GetSubAccountOnboardingResponse200DocumentsRequirementsItemAlternativesItem,
)
from .get_sub_account_onboarding_response_200_documents_requirements_item_alternatives_item_documents_item import (
    GetSubAccountOnboardingResponse200DocumentsRequirementsItemAlternativesItemDocumentsItem,
)
from .get_sub_account_onboarding_response_200_documents_requirements_item_subject import (
    GetSubAccountOnboardingResponse200DocumentsRequirementsItemSubject,
)
from .get_sub_account_onboarding_response_200_last_status_change_type_0 import (
    GetSubAccountOnboardingResponse200LastStatusChangeType0,
)
from .get_sub_account_onboarding_response_200_last_status_change_type_0_by import (
    GetSubAccountOnboardingResponse200LastStatusChangeType0By,
)
from .get_sub_account_onboarding_response_200_onboarding import (
    GetSubAccountOnboardingResponse200Onboarding,
)
from .get_sub_account_response_200 import GetSubAccountResponse200
from .get_sub_account_response_200_environment import (
    GetSubAccountResponse200Environment,
)
from .get_sub_account_response_200_platform_fee_type_0 import (
    GetSubAccountResponse200PlatformFeeType0,
)
from .get_sub_account_response_200_platform_fee_type_0_type import (
    GetSubAccountResponse200PlatformFeeType0Type,
)
from .get_subscription_cycle_response_200 import GetSubscriptionCycleResponse200
from .get_subscription_cycle_response_200_failure_type_0 import (
    GetSubscriptionCycleResponse200FailureType0,
)
from .get_subscription_cycle_response_200_failure_type_0_stage import (
    GetSubscriptionCycleResponse200FailureType0Stage,
)
from .get_subscription_cycle_response_200_links import (
    GetSubscriptionCycleResponse200Links,
)
from .get_subscription_cycle_response_200_links_additional_property import (
    GetSubscriptionCycleResponse200LinksAdditionalProperty,
)
from .get_subscription_cycle_response_200_merchant import (
    GetSubscriptionCycleResponse200Merchant,
)
from .get_subscription_cycle_usage_response_200 import (
    GetSubscriptionCycleUsageResponse200,
)
from .get_subscription_cycle_usage_response_200_aggregated_by_item_item import (
    GetSubscriptionCycleUsageResponse200AggregatedByItemItem,
)
from .get_subscription_item_response_200 import GetSubscriptionItemResponse200
from .get_subscription_item_response_200_images_type_0_item_type_1 import (
    GetSubscriptionItemResponse200ImagesType0ItemType1,
)
from .get_subscription_item_response_200_links import (
    GetSubscriptionItemResponse200Links,
)
from .get_subscription_item_response_200_links_additional_property import (
    GetSubscriptionItemResponse200LinksAdditionalProperty,
)
from .get_subscription_item_response_200_merchant import (
    GetSubscriptionItemResponse200Merchant,
)
from .get_subscription_item_response_200_metadata_type_0 import (
    GetSubscriptionItemResponse200MetadataType0,
)
from .get_subscription_response_200 import GetSubscriptionResponse200
from .get_subscription_response_200_billing import GetSubscriptionResponse200Billing
from .get_subscription_response_200_billing_address import (
    GetSubscriptionResponse200BillingAddress,
)
from .get_subscription_response_200_callback_type_0 import (
    GetSubscriptionResponse200CallbackType0,
)
from .get_subscription_response_200_cancellation_type_0 import (
    GetSubscriptionResponse200CancellationType0,
)
from .get_subscription_response_200_cancellation_type_0_canceled_by_type_0 import (
    GetSubscriptionResponse200CancellationType0CanceledByType0,
)
from .get_subscription_response_200_cancellation_type_0_reason_code_type_0 import (
    GetSubscriptionResponse200CancellationType0ReasonCodeType0,
)
from .get_subscription_response_200_current_cycle_type_0 import (
    GetSubscriptionResponse200CurrentCycleType0,
)
from .get_subscription_response_200_customer import GetSubscriptionResponse200Customer
from .get_subscription_response_200_customer_document_type_0 import (
    GetSubscriptionResponse200CustomerDocumentType0,
)
from .get_subscription_response_200_customer_metadata_type_0 import (
    GetSubscriptionResponse200CustomerMetadataType0,
)
from .get_subscription_response_200_customer_telephone_type_0 import (
    GetSubscriptionResponse200CustomerTelephoneType0,
)
from .get_subscription_response_200_discount_type_0 import (
    GetSubscriptionResponse200DiscountType0,
)
from .get_subscription_response_200_geolocation_type_0 import (
    GetSubscriptionResponse200GeolocationType0,
)
from .get_subscription_response_200_items_item import (
    GetSubscriptionResponse200ItemsItem,
)
from .get_subscription_response_200_items_item_images_type_0_item_type_1 import (
    GetSubscriptionResponse200ItemsItemImagesType0ItemType1,
)
from .get_subscription_response_200_items_item_metadata_type_0 import (
    GetSubscriptionResponse200ItemsItemMetadataType0,
)
from .get_subscription_response_200_links import GetSubscriptionResponse200Links
from .get_subscription_response_200_links_additional_property import (
    GetSubscriptionResponse200LinksAdditionalProperty,
)
from .get_subscription_response_200_merchant import GetSubscriptionResponse200Merchant
from .get_subscription_response_200_metadata_type_0 import (
    GetSubscriptionResponse200MetadataType0,
)
from .get_subscription_response_200_pause_type_0 import (
    GetSubscriptionResponse200PauseType0,
)
from .get_subscription_response_200_pause_type_0_paused_by_type_0 import (
    GetSubscriptionResponse200PauseType0PausedByType0,
)
from .get_subscription_response_200_pause_type_0_reason_code_type_0 import (
    GetSubscriptionResponse200PauseType0ReasonCodeType0,
)
from .get_subscription_response_200_renewal_terms_type_0 import (
    GetSubscriptionResponse200RenewalTermsType0,
)
from .get_subscription_response_200_renewal_terms_type_0_discount_method_type_0 import (
    GetSubscriptionResponse200RenewalTermsType0DiscountMethodType0,
)
from .get_subscription_response_200_shipping_type_0 import (
    GetSubscriptionResponse200ShippingType0,
)
from .get_subscription_response_200_splits_type_0_item import (
    GetSubscriptionResponse200SplitsType0Item,
)
from .get_subscription_response_200_status import GetSubscriptionResponse200Status
from .get_subscription_split_response_200 import GetSubscriptionSplitResponse200
from .get_subscription_split_response_200_links import (
    GetSubscriptionSplitResponse200Links,
)
from .get_subscription_split_response_200_links_additional_property import (
    GetSubscriptionSplitResponse200LinksAdditionalProperty,
)
from .get_subscription_split_response_200_merchant import (
    GetSubscriptionSplitResponse200Merchant,
)
from .get_tokenization_config_response_200 import GetTokenizationConfigResponse200
from .get_tokenization_config_response_200_elements import (
    GetTokenizationConfigResponse200Elements,
)
from .get_tokenization_config_response_200_environment import (
    GetTokenizationConfigResponse200Environment,
)
from .get_tokenization_config_response_200_tokenization import (
    GetTokenizationConfigResponse200Tokenization,
)
from .get_tokenization_config_response_200_tokenization_fields import (
    GetTokenizationConfigResponse200TokenizationFields,
)
from .get_tokenization_config_response_200_tokenization_headers import (
    GetTokenizationConfigResponse200TokenizationHeaders,
)
from .get_tokenization_config_response_200_tokenization_method import (
    GetTokenizationConfigResponse200TokenizationMethod,
)
from .get_transaction_response_200 import GetTransactionResponse200
from .get_transaction_response_200_billing import GetTransactionResponse200Billing
from .get_transaction_response_200_billing_address import (
    GetTransactionResponse200BillingAddress,
)
from .get_transaction_response_200_callback_type_0 import (
    GetTransactionResponse200CallbackType0,
)
from .get_transaction_response_200_customer_type_0 import (
    GetTransactionResponse200CustomerType0,
)
from .get_transaction_response_200_customer_type_0_document import (
    GetTransactionResponse200CustomerType0Document,
)
from .get_transaction_response_200_customer_type_0_telephone import (
    GetTransactionResponse200CustomerType0Telephone,
)
from .get_transaction_response_200_delivery import GetTransactionResponse200Delivery
from .get_transaction_response_200_delivery_state import (
    GetTransactionResponse200DeliveryState,
)
from .get_transaction_response_200_discount_type_0 import (
    GetTransactionResponse200DiscountType0,
)
from .get_transaction_response_200_disputes_type_0_item import (
    GetTransactionResponse200DisputesType0Item,
)
from .get_transaction_response_200_disputes_type_0_item_deadline_type_0 import (
    GetTransactionResponse200DisputesType0ItemDeadlineType0,
)
from .get_transaction_response_200_disputes_type_0_item_outcome_type_0 import (
    GetTransactionResponse200DisputesType0ItemOutcomeType0,
)
from .get_transaction_response_200_items_type_0_item import (
    GetTransactionResponse200ItemsType0Item,
)
from .get_transaction_response_200_links import GetTransactionResponse200Links
from .get_transaction_response_200_links_additional_property import (
    GetTransactionResponse200LinksAdditionalProperty,
)
from .get_transaction_response_200_merchant import GetTransactionResponse200Merchant
from .get_transaction_response_200_method import GetTransactionResponse200Method
from .get_transaction_response_200_payment import GetTransactionResponse200Payment
from .get_transaction_response_200_payment_group_type_0 import (
    GetTransactionResponse200PaymentGroupType0,
)
from .get_transaction_response_200_payment_group_type_0_method import (
    GetTransactionResponse200PaymentGroupType0Method,
)
from .get_transaction_response_200_payment_group_type_0_status import (
    GetTransactionResponse200PaymentGroupType0Status,
)
from .get_transaction_response_200_payment_provider import (
    GetTransactionResponse200PaymentProvider,
)
from .get_transaction_response_200_payment_refused_type_0 import (
    GetTransactionResponse200PaymentRefusedType0,
)
from .get_transaction_response_200_payment_refused_type_0_category import (
    GetTransactionResponse200PaymentRefusedType0Category,
)
from .get_transaction_response_200_payment_refused_type_0_code import (
    GetTransactionResponse200PaymentRefusedType0Code,
)
from .get_transaction_response_200_payment_refused_type_0_type import (
    GetTransactionResponse200PaymentRefusedType0Type,
)
from .get_transaction_response_200_payment_version import (
    GetTransactionResponse200PaymentVersion,
)
from .get_transaction_response_200_receivables_type_0_item import (
    GetTransactionResponse200ReceivablesType0Item,
)
from .get_transaction_response_200_refunds_type_0_item import (
    GetTransactionResponse200RefundsType0Item,
)
from .get_transaction_response_200_splits_type_0_item import (
    GetTransactionResponse200SplitsType0Item,
)
from .get_transaction_response_200_status import GetTransactionResponse200Status
from .get_transaction_response_200_timeline_item import (
    GetTransactionResponse200TimelineItem,
)
from .get_transaction_response_200_utm_type_0 import GetTransactionResponse200UtmType0
from .get_variant_response_200 import GetVariantResponse200
from .get_variant_response_200_attributes_type_0 import (
    GetVariantResponse200AttributesType0,
)
from .get_variant_response_200_fiscal_type_0 import GetVariantResponse200FiscalType0
from .get_variant_response_200_fiscal_type_0_kind import (
    GetVariantResponse200FiscalType0Kind,
)
from .get_variant_response_200_images_type_0_item_type_1 import (
    GetVariantResponse200ImagesType0ItemType1,
)
from .get_variant_response_200_metadata_type_0 import GetVariantResponse200MetadataType0
from .get_variant_response_200_pricing import GetVariantResponse200Pricing
from .get_variant_response_200_pricing_schema import GetVariantResponse200PricingSchema
from .get_variant_response_200_pricing_type import GetVariantResponse200PricingType
from .get_wallet_response_200 import GetWalletResponse200
from .get_wallet_response_200_links import GetWalletResponse200Links
from .get_wallet_response_200_links_additional_property import (
    GetWalletResponse200LinksAdditionalProperty,
)
from .get_wallet_response_200_merchant import GetWalletResponse200Merchant
from .get_webhook_endpoint_response_200 import GetWebhookEndpointResponse200
from .get_webhook_endpoint_response_200_created_by_app_type_0 import (
    GetWebhookEndpointResponse200CreatedByAppType0,
)
from .get_webhook_endpoint_response_200_disabled_reason_type_0 import (
    GetWebhookEndpointResponse200DisabledReasonType0,
)
from .get_webhook_endpoint_response_200_links import GetWebhookEndpointResponse200Links
from .get_webhook_endpoint_response_200_links_additional_property import (
    GetWebhookEndpointResponse200LinksAdditionalProperty,
)
from .get_webhook_endpoint_response_200_merchant import (
    GetWebhookEndpointResponse200Merchant,
)
from .get_webhook_endpoint_response_200_metadata_type_0 import (
    GetWebhookEndpointResponse200MetadataType0,
)
from .get_webhook_event_response_200 import GetWebhookEventResponse200
from .get_webhook_event_response_200_dispatches_item import (
    GetWebhookEventResponse200DispatchesItem,
)
from .get_webhook_event_response_200_dispatches_item_status import (
    GetWebhookEventResponse200DispatchesItemStatus,
)
from .get_webhook_event_response_200_links import GetWebhookEventResponse200Links
from .get_webhook_event_response_200_links_additional_property import (
    GetWebhookEventResponse200LinksAdditionalProperty,
)
from .get_webhook_event_response_200_merchant import GetWebhookEventResponse200Merchant
from .get_withdrawal_response_200 import GetWithdrawalResponse200
from .get_withdrawal_response_200_links import GetWithdrawalResponse200Links
from .get_withdrawal_response_200_links_additional_property import (
    GetWithdrawalResponse200LinksAdditionalProperty,
)
from .get_withdrawal_response_200_merchant import GetWithdrawalResponse200Merchant
from .get_withdrawal_response_200_receiving_bank_account_type_0 import (
    GetWithdrawalResponse200ReceivingBankAccountType0,
)
from .grant_split_consent_body import GrantSplitConsentBody
from .grant_split_consent_response_201 import GrantSplitConsentResponse201
from .grant_split_consent_response_201_links import GrantSplitConsentResponse201Links
from .grant_split_consent_response_201_links_additional_property import (
    GrantSplitConsentResponse201LinksAdditionalProperty,
)
from .grant_split_consent_response_201_payer import GrantSplitConsentResponse201Payer
from .grant_split_consent_response_201_recipient import (
    GrantSplitConsentResponse201Recipient,
)
from .grant_split_consent_response_201_revoked_by_type_0 import (
    GrantSplitConsentResponse201RevokedByType0,
)
from .grant_split_consent_response_201_status import GrantSplitConsentResponse201Status
from .list_addresses_response_200 import ListAddressesResponse200
from .list_addresses_response_200_data_item import ListAddressesResponse200DataItem
from .list_addresses_response_200_data_item_links import (
    ListAddressesResponse200DataItemLinks,
)
from .list_addresses_response_200_data_item_links_additional_property import (
    ListAddressesResponse200DataItemLinksAdditionalProperty,
)
from .list_addresses_response_200_data_item_merchant import (
    ListAddressesResponse200DataItemMerchant,
)
from .list_addresses_response_200_data_item_metadata_type_0 import (
    ListAddressesResponse200DataItemMetadataType0,
)
from .list_addresses_response_200_data_item_owner_type import (
    ListAddressesResponse200DataItemOwnerType,
)
from .list_addresses_response_200_links import ListAddressesResponse200Links
from .list_addresses_response_200_links_additional_property import (
    ListAddressesResponse200LinksAdditionalProperty,
)
from .list_addresses_response_200_merchant import ListAddressesResponse200Merchant
from .list_addresses_response_200_page import ListAddressesResponse200Page
from .list_addresses_response_200_page_offset import ListAddressesResponse200PageOffset
from .list_addresses_sort import ListAddressesSort
from .list_all_variants_response_200_item import ListAllVariantsResponse200Item
from .list_all_variants_response_200_item_attributes_type_0 import (
    ListAllVariantsResponse200ItemAttributesType0,
)
from .list_all_variants_response_200_item_fiscal_type_0 import (
    ListAllVariantsResponse200ItemFiscalType0,
)
from .list_all_variants_response_200_item_fiscal_type_0_kind import (
    ListAllVariantsResponse200ItemFiscalType0Kind,
)
from .list_all_variants_response_200_item_images_type_0_item_type_1 import (
    ListAllVariantsResponse200ItemImagesType0ItemType1,
)
from .list_all_variants_response_200_item_metadata_type_0 import (
    ListAllVariantsResponse200ItemMetadataType0,
)
from .list_all_variants_response_200_item_pricing import (
    ListAllVariantsResponse200ItemPricing,
)
from .list_all_variants_response_200_item_pricing_schema import (
    ListAllVariantsResponse200ItemPricingSchema,
)
from .list_all_variants_response_200_item_pricing_type import (
    ListAllVariantsResponse200ItemPricingType,
)
from .list_all_variants_sort import ListAllVariantsSort
from .list_balance_history_bucket import ListBalanceHistoryBucket
from .list_balance_history_direction import ListBalanceHistoryDirection
from .list_balance_history_response_200 import ListBalanceHistoryResponse200
from .list_balance_history_response_200_data_item import (
    ListBalanceHistoryResponse200DataItem,
)
from .list_balance_history_response_200_data_item_direction_type_0 import (
    ListBalanceHistoryResponse200DataItemDirectionType0,
)
from .list_balance_history_response_200_data_item_new_balance import (
    ListBalanceHistoryResponse200DataItemNewBalance,
)
from .list_balance_history_response_200_data_item_old_balance import (
    ListBalanceHistoryResponse200DataItemOldBalance,
)
from .list_balance_history_response_200_data_item_source_type_0 import (
    ListBalanceHistoryResponse200DataItemSourceType0,
)
from .list_balance_history_response_200_data_item_source_type_0_object import (
    ListBalanceHistoryResponse200DataItemSourceType0Object,
)
from .list_balance_history_response_200_links import ListBalanceHistoryResponse200Links
from .list_balance_history_response_200_links_additional_property import (
    ListBalanceHistoryResponse200LinksAdditionalProperty,
)
from .list_balance_history_response_200_merchant import (
    ListBalanceHistoryResponse200Merchant,
)
from .list_balance_history_response_200_page import ListBalanceHistoryResponse200Page
from .list_balance_history_response_200_page_offset import (
    ListBalanceHistoryResponse200PageOffset,
)
from .list_cards_response_200 import ListCardsResponse200
from .list_cards_response_200_data_item import ListCardsResponse200DataItem
from .list_cards_response_200_data_item_links import ListCardsResponse200DataItemLinks
from .list_cards_response_200_data_item_links_additional_property import (
    ListCardsResponse200DataItemLinksAdditionalProperty,
)
from .list_cards_response_200_data_item_merchant import (
    ListCardsResponse200DataItemMerchant,
)
from .list_cards_response_200_links import ListCardsResponse200Links
from .list_cards_response_200_links_additional_property import (
    ListCardsResponse200LinksAdditionalProperty,
)
from .list_cards_response_200_merchant import ListCardsResponse200Merchant
from .list_cards_response_200_page import ListCardsResponse200Page
from .list_cards_response_200_page_offset import ListCardsResponse200PageOffset
from .list_cards_sort import ListCardsSort
from .list_checkout_payment_links_response_200 import (
    ListCheckoutPaymentLinksResponse200,
)
from .list_checkout_payment_links_response_200_data_item import (
    ListCheckoutPaymentLinksResponse200DataItem,
)
from .list_checkout_payment_links_response_200_data_item_custom_inputs_type_0_item import (
    ListCheckoutPaymentLinksResponse200DataItemCustomInputsType0Item,
)
from .list_checkout_payment_links_response_200_data_item_items_item import (
    ListCheckoutPaymentLinksResponse200DataItemItemsItem,
)
from .list_checkout_payment_links_response_200_data_item_metadata_type_0 import (
    ListCheckoutPaymentLinksResponse200DataItemMetadataType0,
)
from .list_checkout_payment_links_response_200_page import (
    ListCheckoutPaymentLinksResponse200Page,
)
from .list_checkout_payment_links_response_200_page_offset import (
    ListCheckoutPaymentLinksResponse200PageOffset,
)
from .list_checkout_payment_links_status import ListCheckoutPaymentLinksStatus
from .list_checkout_payment_links_template_id_type_1 import (
    ListCheckoutPaymentLinksTemplateIdType1,
)
from .list_checkout_session_events_response_200 import (
    ListCheckoutSessionEventsResponse200,
)
from .list_checkout_session_events_response_200_data_item import (
    ListCheckoutSessionEventsResponse200DataItem,
)
from .list_checkout_session_events_response_200_data_item_payload_type_0 import (
    ListCheckoutSessionEventsResponse200DataItemPayloadType0,
)
from .list_checkout_session_events_response_200_object import (
    ListCheckoutSessionEventsResponse200Object,
)
from .list_checkout_sessions_response_200 import ListCheckoutSessionsResponse200
from .list_checkout_sessions_response_200_data_item import (
    ListCheckoutSessionsResponse200DataItem,
)
from .list_checkout_sessions_response_200_data_item_object import (
    ListCheckoutSessionsResponse200DataItemObject,
)
from .list_checkout_sessions_response_200_data_item_status import (
    ListCheckoutSessionsResponse200DataItemStatus,
)
from .list_checkout_sessions_response_200_page import (
    ListCheckoutSessionsResponse200Page,
)
from .list_checkout_sessions_response_200_page_offset import (
    ListCheckoutSessionsResponse200PageOffset,
)
from .list_checkout_sessions_status import ListCheckoutSessionsStatus
from .list_coupons_dir import ListCouponsDir
from .list_coupons_response_200 import ListCouponsResponse200
from .list_coupons_response_200_data_item import ListCouponsResponse200DataItem
from .list_coupons_response_200_data_item_scope import (
    ListCouponsResponse200DataItemScope,
)
from .list_coupons_response_200_data_item_type import ListCouponsResponse200DataItemType
from .list_coupons_response_200_page import ListCouponsResponse200Page
from .list_coupons_response_200_page_offset import ListCouponsResponse200PageOffset
from .list_coupons_status import ListCouponsStatus
from .list_coupons_type import ListCouponsType
from .list_customers_response_200 import ListCustomersResponse200
from .list_customers_response_200_data_item import ListCustomersResponse200DataItem
from .list_customers_response_200_data_item_document_type_0 import (
    ListCustomersResponse200DataItemDocumentType0,
)
from .list_customers_response_200_data_item_document_type_0_type_type_0 import (
    ListCustomersResponse200DataItemDocumentType0TypeType0,
)
from .list_customers_response_200_data_item_links import (
    ListCustomersResponse200DataItemLinks,
)
from .list_customers_response_200_data_item_links_additional_property import (
    ListCustomersResponse200DataItemLinksAdditionalProperty,
)
from .list_customers_response_200_data_item_merchant import (
    ListCustomersResponse200DataItemMerchant,
)
from .list_customers_response_200_data_item_metadata_type_0 import (
    ListCustomersResponse200DataItemMetadataType0,
)
from .list_customers_response_200_data_item_telephone_type_0 import (
    ListCustomersResponse200DataItemTelephoneType0,
)
from .list_customers_response_200_links import ListCustomersResponse200Links
from .list_customers_response_200_links_additional_property import (
    ListCustomersResponse200LinksAdditionalProperty,
)
from .list_customers_response_200_merchant import ListCustomersResponse200Merchant
from .list_customers_response_200_page import ListCustomersResponse200Page
from .list_customers_response_200_page_offset import ListCustomersResponse200PageOffset
from .list_debt_settlements_response_200 import ListDebtSettlementsResponse200
from .list_debt_settlements_response_200_data_item import (
    ListDebtSettlementsResponse200DataItem,
)
from .list_debt_settlements_response_200_data_item_currency import (
    ListDebtSettlementsResponse200DataItemCurrency,
)
from .list_debt_settlements_response_200_data_item_object import (
    ListDebtSettlementsResponse200DataItemObject,
)
from .list_debt_settlements_response_200_data_item_pix_type_0 import (
    ListDebtSettlementsResponse200DataItemPixType0,
)
from .list_debt_settlements_response_200_data_item_status import (
    ListDebtSettlementsResponse200DataItemStatus,
)
from .list_debt_settlements_response_200_links import (
    ListDebtSettlementsResponse200Links,
)
from .list_debt_settlements_response_200_links_additional_property import (
    ListDebtSettlementsResponse200LinksAdditionalProperty,
)
from .list_debt_settlements_response_200_merchant import (
    ListDebtSettlementsResponse200Merchant,
)
from .list_debt_settlements_response_200_page import ListDebtSettlementsResponse200Page
from .list_debt_settlements_response_200_page_offset import (
    ListDebtSettlementsResponse200PageOffset,
)
from .list_disputes_outcome import ListDisputesOutcome
from .list_disputes_response_200 import ListDisputesResponse200
from .list_disputes_response_200_data_item import ListDisputesResponse200DataItem
from .list_disputes_response_200_data_item_deadline import (
    ListDisputesResponse200DataItemDeadline,
)
from .list_disputes_response_200_data_item_evidence import (
    ListDisputesResponse200DataItemEvidence,
)
from .list_disputes_response_200_data_item_outcome_type_0 import (
    ListDisputesResponse200DataItemOutcomeType0,
)
from .list_disputes_response_200_data_item_reason_category import (
    ListDisputesResponse200DataItemReasonCategory,
)
from .list_disputes_response_200_data_item_status import (
    ListDisputesResponse200DataItemStatus,
)
from .list_disputes_response_200_links import ListDisputesResponse200Links
from .list_disputes_response_200_links_additional_property import (
    ListDisputesResponse200LinksAdditionalProperty,
)
from .list_disputes_response_200_merchant import ListDisputesResponse200Merchant
from .list_disputes_response_200_page import ListDisputesResponse200Page
from .list_disputes_response_200_page_offset import ListDisputesResponse200PageOffset
from .list_disputes_status import ListDisputesStatus
from .list_marketplace_plans_response_200 import ListMarketplacePlansResponse200
from .list_marketplace_plans_response_200_data_item import (
    ListMarketplacePlansResponse200DataItem,
)
from .list_marketplace_plans_response_200_data_item_boleto import (
    ListMarketplacePlansResponse200DataItemBoleto,
)
from .list_marketplace_plans_response_200_data_item_card_brand_fees_type_0_item import (
    ListMarketplacePlansResponse200DataItemCardBrandFeesType0Item,
)
from .list_marketplace_plans_response_200_data_item_credit import (
    ListMarketplacePlansResponse200DataItemCredit,
)
from .list_marketplace_plans_response_200_data_item_credit_installments_type_0_item import (
    ListMarketplacePlansResponse200DataItemCreditInstallmentsType0Item,
)
from .list_marketplace_plans_response_200_data_item_debit import (
    ListMarketplacePlansResponse200DataItemDebit,
)
from .list_marketplace_plans_response_200_data_item_pix import (
    ListMarketplacePlansResponse200DataItemPix,
)
from .list_product_variants_response_200 import ListProductVariantsResponse200
from .list_product_variants_response_200_data_item import (
    ListProductVariantsResponse200DataItem,
)
from .list_product_variants_response_200_data_item_attributes_type_0 import (
    ListProductVariantsResponse200DataItemAttributesType0,
)
from .list_product_variants_response_200_data_item_fiscal_type_0 import (
    ListProductVariantsResponse200DataItemFiscalType0,
)
from .list_product_variants_response_200_data_item_fiscal_type_0_kind import (
    ListProductVariantsResponse200DataItemFiscalType0Kind,
)
from .list_product_variants_response_200_data_item_images_type_0_item_type_1 import (
    ListProductVariantsResponse200DataItemImagesType0ItemType1,
)
from .list_product_variants_response_200_data_item_metadata_type_0 import (
    ListProductVariantsResponse200DataItemMetadataType0,
)
from .list_product_variants_response_200_data_item_pricing import (
    ListProductVariantsResponse200DataItemPricing,
)
from .list_product_variants_response_200_data_item_pricing_schema import (
    ListProductVariantsResponse200DataItemPricingSchema,
)
from .list_product_variants_response_200_data_item_pricing_type import (
    ListProductVariantsResponse200DataItemPricingType,
)
from .list_product_variants_response_200_page import ListProductVariantsResponse200Page
from .list_product_variants_response_200_page_offset import (
    ListProductVariantsResponse200PageOffset,
)
from .list_products_response_200 import ListProductsResponse200
from .list_products_response_200_data_item import ListProductsResponse200DataItem
from .list_products_response_200_data_item_fiscal_type_0 import (
    ListProductsResponse200DataItemFiscalType0,
)
from .list_products_response_200_data_item_fiscal_type_0_kind import (
    ListProductsResponse200DataItemFiscalType0Kind,
)
from .list_products_response_200_data_item_images_type_0_item_type_1 import (
    ListProductsResponse200DataItemImagesType0ItemType1,
)
from .list_products_response_200_data_item_type import (
    ListProductsResponse200DataItemType,
)
from .list_products_response_200_data_item_variants_item import (
    ListProductsResponse200DataItemVariantsItem,
)
from .list_products_response_200_data_item_variants_item_attributes_type_0 import (
    ListProductsResponse200DataItemVariantsItemAttributesType0,
)
from .list_products_response_200_data_item_variants_item_fiscal_type_0 import (
    ListProductsResponse200DataItemVariantsItemFiscalType0,
)
from .list_products_response_200_data_item_variants_item_fiscal_type_0_kind import (
    ListProductsResponse200DataItemVariantsItemFiscalType0Kind,
)
from .list_products_response_200_data_item_variants_item_images_type_0_item_type_1 import (
    ListProductsResponse200DataItemVariantsItemImagesType0ItemType1,
)
from .list_products_response_200_data_item_variants_item_metadata_type_0 import (
    ListProductsResponse200DataItemVariantsItemMetadataType0,
)
from .list_products_response_200_data_item_variants_item_pricing import (
    ListProductsResponse200DataItemVariantsItemPricing,
)
from .list_products_response_200_data_item_variants_item_pricing_schema import (
    ListProductsResponse200DataItemVariantsItemPricingSchema,
)
from .list_products_response_200_data_item_variants_item_pricing_type import (
    ListProductsResponse200DataItemVariantsItemPricingType,
)
from .list_products_response_200_page import ListProductsResponse200Page
from .list_products_response_200_page_offset import ListProductsResponse200PageOffset
from .list_receivables_order_by import ListReceivablesOrderBy
from .list_receivables_released import ListReceivablesReleased
from .list_receivables_response_200 import ListReceivablesResponse200
from .list_receivables_response_200_data_item import ListReceivablesResponse200DataItem
from .list_receivables_response_200_data_item_links import (
    ListReceivablesResponse200DataItemLinks,
)
from .list_receivables_response_200_data_item_links_additional_property import (
    ListReceivablesResponse200DataItemLinksAdditionalProperty,
)
from .list_receivables_response_200_data_item_merchant import (
    ListReceivablesResponse200DataItemMerchant,
)
from .list_receivables_response_200_links import ListReceivablesResponse200Links
from .list_receivables_response_200_links_additional_property import (
    ListReceivablesResponse200LinksAdditionalProperty,
)
from .list_receivables_response_200_merchant import ListReceivablesResponse200Merchant
from .list_receivables_response_200_page import ListReceivablesResponse200Page
from .list_receivables_response_200_page_offset import (
    ListReceivablesResponse200PageOffset,
)
from .list_split_consents_response_200 import ListSplitConsentsResponse200
from .list_split_consents_response_200_data_item import (
    ListSplitConsentsResponse200DataItem,
)
from .list_split_consents_response_200_data_item_links import (
    ListSplitConsentsResponse200DataItemLinks,
)
from .list_split_consents_response_200_data_item_links_additional_property import (
    ListSplitConsentsResponse200DataItemLinksAdditionalProperty,
)
from .list_split_consents_response_200_data_item_payer import (
    ListSplitConsentsResponse200DataItemPayer,
)
from .list_split_consents_response_200_data_item_recipient import (
    ListSplitConsentsResponse200DataItemRecipient,
)
from .list_split_consents_response_200_data_item_revoked_by_type_0 import (
    ListSplitConsentsResponse200DataItemRevokedByType0,
)
from .list_split_consents_response_200_data_item_status import (
    ListSplitConsentsResponse200DataItemStatus,
)
from .list_split_consents_response_200_links import ListSplitConsentsResponse200Links
from .list_split_consents_response_200_links_additional_property import (
    ListSplitConsentsResponse200LinksAdditionalProperty,
)
from .list_split_consents_response_200_merchant import (
    ListSplitConsentsResponse200Merchant,
)
from .list_split_consents_response_200_page import ListSplitConsentsResponse200Page
from .list_split_consents_response_200_page_offset import (
    ListSplitConsentsResponse200PageOffset,
)
from .list_split_consents_side import ListSplitConsentsSide
from .list_split_consents_status import ListSplitConsentsStatus
from .list_sub_accounts_plan_id_type_1 import ListSubAccountsPlanIdType1
from .list_sub_accounts_response_200 import ListSubAccountsResponse200
from .list_sub_accounts_response_200_data_item import ListSubAccountsResponse200DataItem
from .list_sub_accounts_response_200_data_item_environment import (
    ListSubAccountsResponse200DataItemEnvironment,
)
from .list_sub_accounts_response_200_data_item_platform_fee_type_0 import (
    ListSubAccountsResponse200DataItemPlatformFeeType0,
)
from .list_sub_accounts_response_200_data_item_platform_fee_type_0_type import (
    ListSubAccountsResponse200DataItemPlatformFeeType0Type,
)
from .list_sub_accounts_response_200_page import ListSubAccountsResponse200Page
from .list_sub_accounts_response_200_page_offset import (
    ListSubAccountsResponse200PageOffset,
)
from .list_subscription_cycles_response_200 import ListSubscriptionCyclesResponse200
from .list_subscription_cycles_response_200_data_item import (
    ListSubscriptionCyclesResponse200DataItem,
)
from .list_subscription_cycles_response_200_data_item_failure_type_0 import (
    ListSubscriptionCyclesResponse200DataItemFailureType0,
)
from .list_subscription_cycles_response_200_data_item_failure_type_0_stage import (
    ListSubscriptionCyclesResponse200DataItemFailureType0Stage,
)
from .list_subscription_cycles_response_200_data_item_links import (
    ListSubscriptionCyclesResponse200DataItemLinks,
)
from .list_subscription_cycles_response_200_data_item_links_additional_property import (
    ListSubscriptionCyclesResponse200DataItemLinksAdditionalProperty,
)
from .list_subscription_cycles_response_200_data_item_merchant import (
    ListSubscriptionCyclesResponse200DataItemMerchant,
)
from .list_subscription_cycles_response_200_links import (
    ListSubscriptionCyclesResponse200Links,
)
from .list_subscription_cycles_response_200_links_additional_property import (
    ListSubscriptionCyclesResponse200LinksAdditionalProperty,
)
from .list_subscription_cycles_response_200_merchant import (
    ListSubscriptionCyclesResponse200Merchant,
)
from .list_subscription_cycles_response_200_page import (
    ListSubscriptionCyclesResponse200Page,
)
from .list_subscription_cycles_response_200_page_offset import (
    ListSubscriptionCyclesResponse200PageOffset,
)
from .list_subscription_cycles_status import ListSubscriptionCyclesStatus
from .list_subscription_items_response_200 import ListSubscriptionItemsResponse200
from .list_subscription_items_response_200_data_item import (
    ListSubscriptionItemsResponse200DataItem,
)
from .list_subscription_items_response_200_data_item_images_type_0_item_type_1 import (
    ListSubscriptionItemsResponse200DataItemImagesType0ItemType1,
)
from .list_subscription_items_response_200_data_item_links import (
    ListSubscriptionItemsResponse200DataItemLinks,
)
from .list_subscription_items_response_200_data_item_links_additional_property import (
    ListSubscriptionItemsResponse200DataItemLinksAdditionalProperty,
)
from .list_subscription_items_response_200_data_item_merchant import (
    ListSubscriptionItemsResponse200DataItemMerchant,
)
from .list_subscription_items_response_200_data_item_metadata_type_0 import (
    ListSubscriptionItemsResponse200DataItemMetadataType0,
)
from .list_subscription_items_response_200_links import (
    ListSubscriptionItemsResponse200Links,
)
from .list_subscription_items_response_200_links_additional_property import (
    ListSubscriptionItemsResponse200LinksAdditionalProperty,
)
from .list_subscription_items_response_200_merchant import (
    ListSubscriptionItemsResponse200Merchant,
)
from .list_subscription_items_response_200_page import (
    ListSubscriptionItemsResponse200Page,
)
from .list_subscription_items_response_200_page_offset import (
    ListSubscriptionItemsResponse200PageOffset,
)
from .list_subscription_splits_response_200 import ListSubscriptionSplitsResponse200
from .list_subscription_splits_response_200_data_item import (
    ListSubscriptionSplitsResponse200DataItem,
)
from .list_subscription_splits_response_200_data_item_links import (
    ListSubscriptionSplitsResponse200DataItemLinks,
)
from .list_subscription_splits_response_200_data_item_links_additional_property import (
    ListSubscriptionSplitsResponse200DataItemLinksAdditionalProperty,
)
from .list_subscription_splits_response_200_data_item_merchant import (
    ListSubscriptionSplitsResponse200DataItemMerchant,
)
from .list_subscription_splits_response_200_links import (
    ListSubscriptionSplitsResponse200Links,
)
from .list_subscription_splits_response_200_links_additional_property import (
    ListSubscriptionSplitsResponse200LinksAdditionalProperty,
)
from .list_subscription_splits_response_200_merchant import (
    ListSubscriptionSplitsResponse200Merchant,
)
from .list_subscription_splits_response_200_page import (
    ListSubscriptionSplitsResponse200Page,
)
from .list_subscription_splits_response_200_page_offset import (
    ListSubscriptionSplitsResponse200PageOffset,
)
from .list_subscription_thresholds_response_200 import (
    ListSubscriptionThresholdsResponse200,
)
from .list_subscription_thresholds_response_200_data_item import (
    ListSubscriptionThresholdsResponse200DataItem,
)
from .list_subscription_thresholds_response_200_data_item_kind import (
    ListSubscriptionThresholdsResponse200DataItemKind,
)
from .list_subscription_thresholds_response_200_links import (
    ListSubscriptionThresholdsResponse200Links,
)
from .list_subscription_thresholds_response_200_links_additional_property import (
    ListSubscriptionThresholdsResponse200LinksAdditionalProperty,
)
from .list_subscription_thresholds_response_200_merchant import (
    ListSubscriptionThresholdsResponse200Merchant,
)
from .list_subscription_thresholds_response_200_page import (
    ListSubscriptionThresholdsResponse200Page,
)
from .list_subscription_thresholds_response_200_page_offset import (
    ListSubscriptionThresholdsResponse200PageOffset,
)
from .list_subscription_usage_response_200 import ListSubscriptionUsageResponse200
from .list_subscription_usage_response_200_data_item import (
    ListSubscriptionUsageResponse200DataItem,
)
from .list_subscription_usage_response_200_links import (
    ListSubscriptionUsageResponse200Links,
)
from .list_subscription_usage_response_200_links_additional_property import (
    ListSubscriptionUsageResponse200LinksAdditionalProperty,
)
from .list_subscription_usage_response_200_merchant import (
    ListSubscriptionUsageResponse200Merchant,
)
from .list_subscription_usage_response_200_page import (
    ListSubscriptionUsageResponse200Page,
)
from .list_subscription_usage_response_200_page_offset import (
    ListSubscriptionUsageResponse200PageOffset,
)
from .list_subscriptions_method import ListSubscriptionsMethod
from .list_subscriptions_response_200 import ListSubscriptionsResponse200
from .list_subscriptions_response_200_data_item import (
    ListSubscriptionsResponse200DataItem,
)
from .list_subscriptions_response_200_data_item_billing import (
    ListSubscriptionsResponse200DataItemBilling,
)
from .list_subscriptions_response_200_data_item_billing_address import (
    ListSubscriptionsResponse200DataItemBillingAddress,
)
from .list_subscriptions_response_200_data_item_callback_type_0 import (
    ListSubscriptionsResponse200DataItemCallbackType0,
)
from .list_subscriptions_response_200_data_item_cancellation_type_0 import (
    ListSubscriptionsResponse200DataItemCancellationType0,
)
from .list_subscriptions_response_200_data_item_cancellation_type_0_canceled_by_type_0 import (
    ListSubscriptionsResponse200DataItemCancellationType0CanceledByType0,
)
from .list_subscriptions_response_200_data_item_cancellation_type_0_reason_code_type_0 import (
    ListSubscriptionsResponse200DataItemCancellationType0ReasonCodeType0,
)
from .list_subscriptions_response_200_data_item_current_cycle_type_0 import (
    ListSubscriptionsResponse200DataItemCurrentCycleType0,
)
from .list_subscriptions_response_200_data_item_customer import (
    ListSubscriptionsResponse200DataItemCustomer,
)
from .list_subscriptions_response_200_data_item_customer_document_type_0 import (
    ListSubscriptionsResponse200DataItemCustomerDocumentType0,
)
from .list_subscriptions_response_200_data_item_customer_metadata_type_0 import (
    ListSubscriptionsResponse200DataItemCustomerMetadataType0,
)
from .list_subscriptions_response_200_data_item_customer_telephone_type_0 import (
    ListSubscriptionsResponse200DataItemCustomerTelephoneType0,
)
from .list_subscriptions_response_200_data_item_discount_type_0 import (
    ListSubscriptionsResponse200DataItemDiscountType0,
)
from .list_subscriptions_response_200_data_item_geolocation_type_0 import (
    ListSubscriptionsResponse200DataItemGeolocationType0,
)
from .list_subscriptions_response_200_data_item_items_item import (
    ListSubscriptionsResponse200DataItemItemsItem,
)
from .list_subscriptions_response_200_data_item_items_item_images_type_0_item_type_1 import (
    ListSubscriptionsResponse200DataItemItemsItemImagesType0ItemType1,
)
from .list_subscriptions_response_200_data_item_items_item_metadata_type_0 import (
    ListSubscriptionsResponse200DataItemItemsItemMetadataType0,
)
from .list_subscriptions_response_200_data_item_links import (
    ListSubscriptionsResponse200DataItemLinks,
)
from .list_subscriptions_response_200_data_item_links_additional_property import (
    ListSubscriptionsResponse200DataItemLinksAdditionalProperty,
)
from .list_subscriptions_response_200_data_item_merchant import (
    ListSubscriptionsResponse200DataItemMerchant,
)
from .list_subscriptions_response_200_data_item_metadata_type_0 import (
    ListSubscriptionsResponse200DataItemMetadataType0,
)
from .list_subscriptions_response_200_data_item_pause_type_0 import (
    ListSubscriptionsResponse200DataItemPauseType0,
)
from .list_subscriptions_response_200_data_item_pause_type_0_paused_by_type_0 import (
    ListSubscriptionsResponse200DataItemPauseType0PausedByType0,
)
from .list_subscriptions_response_200_data_item_pause_type_0_reason_code_type_0 import (
    ListSubscriptionsResponse200DataItemPauseType0ReasonCodeType0,
)
from .list_subscriptions_response_200_data_item_renewal_terms_type_0 import (
    ListSubscriptionsResponse200DataItemRenewalTermsType0,
)
from .list_subscriptions_response_200_data_item_renewal_terms_type_0_discount_method_type_0 import (
    ListSubscriptionsResponse200DataItemRenewalTermsType0DiscountMethodType0,
)
from .list_subscriptions_response_200_data_item_shipping_type_0 import (
    ListSubscriptionsResponse200DataItemShippingType0,
)
from .list_subscriptions_response_200_data_item_splits_type_0_item import (
    ListSubscriptionsResponse200DataItemSplitsType0Item,
)
from .list_subscriptions_response_200_data_item_status import (
    ListSubscriptionsResponse200DataItemStatus,
)
from .list_subscriptions_response_200_links import ListSubscriptionsResponse200Links
from .list_subscriptions_response_200_links_additional_property import (
    ListSubscriptionsResponse200LinksAdditionalProperty,
)
from .list_subscriptions_response_200_merchant import (
    ListSubscriptionsResponse200Merchant,
)
from .list_subscriptions_response_200_page import ListSubscriptionsResponse200Page
from .list_subscriptions_response_200_page_offset import (
    ListSubscriptionsResponse200PageOffset,
)
from .list_subscriptions_status import ListSubscriptionsStatus
from .list_transaction_refunds_response_200 import ListTransactionRefundsResponse200
from .list_transaction_refunds_response_200_refunds_item import (
    ListTransactionRefundsResponse200RefundsItem,
)
from .list_transaction_refunds_response_200_refunds_item_status import (
    ListTransactionRefundsResponse200RefundsItemStatus,
)
from .list_transactions_method import ListTransactionsMethod
from .list_transactions_response_200 import ListTransactionsResponse200
from .list_transactions_response_200_data_item import (
    ListTransactionsResponse200DataItem,
)
from .list_transactions_response_200_data_item_customer_type_0 import (
    ListTransactionsResponse200DataItemCustomerType0,
)
from .list_transactions_response_200_data_item_delivery_type_0 import (
    ListTransactionsResponse200DataItemDeliveryType0,
)
from .list_transactions_response_200_data_item_delivery_type_0_state import (
    ListTransactionsResponse200DataItemDeliveryType0State,
)
from .list_transactions_response_200_data_item_items_summary_type_0 import (
    ListTransactionsResponse200DataItemItemsSummaryType0,
)
from .list_transactions_response_200_links import ListTransactionsResponse200Links
from .list_transactions_response_200_links_additional_property import (
    ListTransactionsResponse200LinksAdditionalProperty,
)
from .list_transactions_response_200_merchant import ListTransactionsResponse200Merchant
from .list_transactions_response_200_page import ListTransactionsResponse200Page
from .list_transactions_response_200_page_offset import (
    ListTransactionsResponse200PageOffset,
)
from .list_transactions_status import ListTransactionsStatus
from .list_wallets_response_200 import ListWalletsResponse200
from .list_wallets_response_200_data_item import ListWalletsResponse200DataItem
from .list_wallets_response_200_data_item_links import (
    ListWalletsResponse200DataItemLinks,
)
from .list_wallets_response_200_data_item_links_additional_property import (
    ListWalletsResponse200DataItemLinksAdditionalProperty,
)
from .list_wallets_response_200_data_item_merchant import (
    ListWalletsResponse200DataItemMerchant,
)
from .list_wallets_response_200_links import ListWalletsResponse200Links
from .list_wallets_response_200_links_additional_property import (
    ListWalletsResponse200LinksAdditionalProperty,
)
from .list_wallets_response_200_merchant import ListWalletsResponse200Merchant
from .list_wallets_response_200_page import ListWalletsResponse200Page
from .list_wallets_response_200_page_offset import ListWalletsResponse200PageOffset
from .list_webhook_dispatches_response_200 import ListWebhookDispatchesResponse200
from .list_webhook_dispatches_response_200_data_item import (
    ListWebhookDispatchesResponse200DataItem,
)
from .list_webhook_dispatches_response_200_data_item_status import (
    ListWebhookDispatchesResponse200DataItemStatus,
)
from .list_webhook_dispatches_response_200_links import (
    ListWebhookDispatchesResponse200Links,
)
from .list_webhook_dispatches_response_200_links_additional_property import (
    ListWebhookDispatchesResponse200LinksAdditionalProperty,
)
from .list_webhook_dispatches_response_200_merchant import (
    ListWebhookDispatchesResponse200Merchant,
)
from .list_webhook_dispatches_response_200_page import (
    ListWebhookDispatchesResponse200Page,
)
from .list_webhook_dispatches_response_200_page_offset import (
    ListWebhookDispatchesResponse200PageOffset,
)
from .list_webhook_dispatches_status import ListWebhookDispatchesStatus
from .list_webhook_endpoints_response_200 import ListWebhookEndpointsResponse200
from .list_webhook_endpoints_response_200_data_item import (
    ListWebhookEndpointsResponse200DataItem,
)
from .list_webhook_endpoints_response_200_data_item_created_by_app_type_0 import (
    ListWebhookEndpointsResponse200DataItemCreatedByAppType0,
)
from .list_webhook_endpoints_response_200_data_item_disabled_reason_type_0 import (
    ListWebhookEndpointsResponse200DataItemDisabledReasonType0,
)
from .list_webhook_endpoints_response_200_data_item_links import (
    ListWebhookEndpointsResponse200DataItemLinks,
)
from .list_webhook_endpoints_response_200_data_item_links_additional_property import (
    ListWebhookEndpointsResponse200DataItemLinksAdditionalProperty,
)
from .list_webhook_endpoints_response_200_data_item_merchant import (
    ListWebhookEndpointsResponse200DataItemMerchant,
)
from .list_webhook_endpoints_response_200_data_item_metadata_type_0 import (
    ListWebhookEndpointsResponse200DataItemMetadataType0,
)
from .list_webhook_endpoints_response_200_links import (
    ListWebhookEndpointsResponse200Links,
)
from .list_webhook_endpoints_response_200_links_additional_property import (
    ListWebhookEndpointsResponse200LinksAdditionalProperty,
)
from .list_webhook_endpoints_response_200_merchant import (
    ListWebhookEndpointsResponse200Merchant,
)
from .list_webhook_endpoints_response_200_page import (
    ListWebhookEndpointsResponse200Page,
)
from .list_webhook_endpoints_response_200_page_offset import (
    ListWebhookEndpointsResponse200PageOffset,
)
from .list_webhook_events_response_200 import ListWebhookEventsResponse200
from .list_webhook_events_response_200_data_item import (
    ListWebhookEventsResponse200DataItem,
)
from .list_webhook_events_response_200_data_item_dispatches_item import (
    ListWebhookEventsResponse200DataItemDispatchesItem,
)
from .list_webhook_events_response_200_data_item_dispatches_item_status import (
    ListWebhookEventsResponse200DataItemDispatchesItemStatus,
)
from .list_webhook_events_response_200_data_item_links import (
    ListWebhookEventsResponse200DataItemLinks,
)
from .list_webhook_events_response_200_data_item_links_additional_property import (
    ListWebhookEventsResponse200DataItemLinksAdditionalProperty,
)
from .list_webhook_events_response_200_data_item_merchant import (
    ListWebhookEventsResponse200DataItemMerchant,
)
from .list_webhook_events_response_200_links import ListWebhookEventsResponse200Links
from .list_webhook_events_response_200_links_additional_property import (
    ListWebhookEventsResponse200LinksAdditionalProperty,
)
from .list_webhook_events_response_200_merchant import (
    ListWebhookEventsResponse200Merchant,
)
from .list_webhook_events_response_200_page import ListWebhookEventsResponse200Page
from .list_webhook_events_response_200_page_offset import (
    ListWebhookEventsResponse200PageOffset,
)
from .list_webhook_events_status import ListWebhookEventsStatus
from .list_webhook_events_type import ListWebhookEventsType
from .list_withdrawals_response_200 import ListWithdrawalsResponse200
from .list_withdrawals_response_200_data_item import ListWithdrawalsResponse200DataItem
from .list_withdrawals_response_200_data_item_links import (
    ListWithdrawalsResponse200DataItemLinks,
)
from .list_withdrawals_response_200_data_item_links_additional_property import (
    ListWithdrawalsResponse200DataItemLinksAdditionalProperty,
)
from .list_withdrawals_response_200_data_item_merchant import (
    ListWithdrawalsResponse200DataItemMerchant,
)
from .list_withdrawals_response_200_data_item_receiving_bank_account_type_0 import (
    ListWithdrawalsResponse200DataItemReceivingBankAccountType0,
)
from .list_withdrawals_response_200_links import ListWithdrawalsResponse200Links
from .list_withdrawals_response_200_links_additional_property import (
    ListWithdrawalsResponse200LinksAdditionalProperty,
)
from .list_withdrawals_response_200_merchant import ListWithdrawalsResponse200Merchant
from .list_withdrawals_response_200_page import ListWithdrawalsResponse200Page
from .list_withdrawals_response_200_page_offset import (
    ListWithdrawalsResponse200PageOffset,
)
from .patch_coupon_body import PatchCouponBody
from .patch_coupon_body_scope import PatchCouponBodyScope
from .patch_coupon_body_type import PatchCouponBodyType
from .patch_coupon_response_200 import PatchCouponResponse200
from .patch_coupon_response_200_scope import PatchCouponResponse200Scope
from .patch_coupon_response_200_type import PatchCouponResponse200Type
from .pause_subscription_response_200 import PauseSubscriptionResponse200
from .pause_subscription_response_200_billing import PauseSubscriptionResponse200Billing
from .pause_subscription_response_200_billing_address import (
    PauseSubscriptionResponse200BillingAddress,
)
from .pause_subscription_response_200_callback_type_0 import (
    PauseSubscriptionResponse200CallbackType0,
)
from .pause_subscription_response_200_cancellation_type_0 import (
    PauseSubscriptionResponse200CancellationType0,
)
from .pause_subscription_response_200_cancellation_type_0_canceled_by_type_0 import (
    PauseSubscriptionResponse200CancellationType0CanceledByType0,
)
from .pause_subscription_response_200_cancellation_type_0_reason_code_type_0 import (
    PauseSubscriptionResponse200CancellationType0ReasonCodeType0,
)
from .pause_subscription_response_200_current_cycle_type_0 import (
    PauseSubscriptionResponse200CurrentCycleType0,
)
from .pause_subscription_response_200_customer import (
    PauseSubscriptionResponse200Customer,
)
from .pause_subscription_response_200_customer_document_type_0 import (
    PauseSubscriptionResponse200CustomerDocumentType0,
)
from .pause_subscription_response_200_customer_metadata_type_0 import (
    PauseSubscriptionResponse200CustomerMetadataType0,
)
from .pause_subscription_response_200_customer_telephone_type_0 import (
    PauseSubscriptionResponse200CustomerTelephoneType0,
)
from .pause_subscription_response_200_discount_type_0 import (
    PauseSubscriptionResponse200DiscountType0,
)
from .pause_subscription_response_200_geolocation_type_0 import (
    PauseSubscriptionResponse200GeolocationType0,
)
from .pause_subscription_response_200_items_item import (
    PauseSubscriptionResponse200ItemsItem,
)
from .pause_subscription_response_200_items_item_images_type_0_item_type_1 import (
    PauseSubscriptionResponse200ItemsItemImagesType0ItemType1,
)
from .pause_subscription_response_200_items_item_metadata_type_0 import (
    PauseSubscriptionResponse200ItemsItemMetadataType0,
)
from .pause_subscription_response_200_links import PauseSubscriptionResponse200Links
from .pause_subscription_response_200_links_additional_property import (
    PauseSubscriptionResponse200LinksAdditionalProperty,
)
from .pause_subscription_response_200_merchant import (
    PauseSubscriptionResponse200Merchant,
)
from .pause_subscription_response_200_metadata_type_0 import (
    PauseSubscriptionResponse200MetadataType0,
)
from .pause_subscription_response_200_pause_type_0 import (
    PauseSubscriptionResponse200PauseType0,
)
from .pause_subscription_response_200_pause_type_0_paused_by_type_0 import (
    PauseSubscriptionResponse200PauseType0PausedByType0,
)
from .pause_subscription_response_200_pause_type_0_reason_code_type_0 import (
    PauseSubscriptionResponse200PauseType0ReasonCodeType0,
)
from .pause_subscription_response_200_renewal_terms_type_0 import (
    PauseSubscriptionResponse200RenewalTermsType0,
)
from .pause_subscription_response_200_renewal_terms_type_0_discount_method_type_0 import (
    PauseSubscriptionResponse200RenewalTermsType0DiscountMethodType0,
)
from .pause_subscription_response_200_shipping_type_0 import (
    PauseSubscriptionResponse200ShippingType0,
)
from .pause_subscription_response_200_splits_type_0_item import (
    PauseSubscriptionResponse200SplitsType0Item,
)
from .pause_subscription_response_200_status import PauseSubscriptionResponse200Status
from .preview_kyc_link_response_200 import PreviewKycLinkResponse200
from .preview_kyc_link_response_200_environment import (
    PreviewKycLinkResponse200Environment,
)
from .preview_kyc_link_response_200_requested_by_type_0 import (
    PreviewKycLinkResponse200RequestedByType0,
)
from .receivables_schedule_response_200 import ReceivablesScheduleResponse200
from .receivables_schedule_response_200_days_item import (
    ReceivablesScheduleResponse200DaysItem,
)
from .receivables_schedule_response_200_environment import (
    ReceivablesScheduleResponse200Environment,
)
from .receivables_schedule_response_200_overdue import (
    ReceivablesScheduleResponse200Overdue,
)
from .receivables_schedule_response_200_totals import (
    ReceivablesScheduleResponse200Totals,
)
from .record_subscription_usage_body import RecordSubscriptionUsageBody
from .record_subscription_usage_body_action import RecordSubscriptionUsageBodyAction
from .record_subscription_usage_body_metadata import RecordSubscriptionUsageBodyMetadata
from .record_subscription_usage_response_200 import RecordSubscriptionUsageResponse200
from .record_subscription_usage_response_201 import RecordSubscriptionUsageResponse201
from .redispatch_webhook_response_202 import RedispatchWebhookResponse202
from .refund_transaction_body import RefundTransactionBody
from .refund_transaction_response_202 import RefundTransactionResponse202
from .refund_transaction_response_202_status import RefundTransactionResponse202Status
from .reinstate_sub_account_response_200 import ReinstateSubAccountResponse200
from .reinstate_sub_account_response_200_status import (
    ReinstateSubAccountResponse200Status,
)
from .remove_subscription_item_response_200 import RemoveSubscriptionItemResponse200
from .remove_subscription_item_response_200_links import (
    RemoveSubscriptionItemResponse200Links,
)
from .remove_subscription_item_response_200_links_additional_property import (
    RemoveSubscriptionItemResponse200LinksAdditionalProperty,
)
from .remove_subscription_item_response_200_merchant import (
    RemoveSubscriptionItemResponse200Merchant,
)
from .remove_subscription_split_response_200 import RemoveSubscriptionSplitResponse200
from .remove_subscription_split_response_200_links import (
    RemoveSubscriptionSplitResponse200Links,
)
from .remove_subscription_split_response_200_links_additional_property import (
    RemoveSubscriptionSplitResponse200LinksAdditionalProperty,
)
from .remove_subscription_split_response_200_merchant import (
    RemoveSubscriptionSplitResponse200Merchant,
)
from .remove_subscription_split_response_200_splits_item import (
    RemoveSubscriptionSplitResponse200SplitsItem,
)
from .remove_subscription_split_response_200_splits_item_links import (
    RemoveSubscriptionSplitResponse200SplitsItemLinks,
)
from .remove_subscription_split_response_200_splits_item_links_additional_property import (
    RemoveSubscriptionSplitResponse200SplitsItemLinksAdditionalProperty,
)
from .remove_subscription_split_response_200_splits_item_merchant import (
    RemoveSubscriptionSplitResponse200SplitsItemMerchant,
)
from .remove_subscription_threshold_response_200 import (
    RemoveSubscriptionThresholdResponse200,
)
from .renew_subscription_cycle_response_201 import RenewSubscriptionCycleResponse201
from .renew_subscription_cycle_response_201_failure_type_0 import (
    RenewSubscriptionCycleResponse201FailureType0,
)
from .renew_subscription_cycle_response_201_failure_type_0_stage import (
    RenewSubscriptionCycleResponse201FailureType0Stage,
)
from .renew_subscription_cycle_response_201_links import (
    RenewSubscriptionCycleResponse201Links,
)
from .renew_subscription_cycle_response_201_links_additional_property import (
    RenewSubscriptionCycleResponse201LinksAdditionalProperty,
)
from .renew_subscription_cycle_response_201_merchant import (
    RenewSubscriptionCycleResponse201Merchant,
)
from .replace_subscription_card_body import ReplaceSubscriptionCardBody
from .replace_subscription_card_response_200 import ReplaceSubscriptionCardResponse200
from .replace_subscription_card_response_200_due_payment import (
    ReplaceSubscriptionCardResponse200DuePayment,
)
from .request_split_consent_body import RequestSplitConsentBody
from .request_split_consent_response_201 import RequestSplitConsentResponse201
from .request_split_consent_response_201_links import (
    RequestSplitConsentResponse201Links,
)
from .request_split_consent_response_201_links_additional_property import (
    RequestSplitConsentResponse201LinksAdditionalProperty,
)
from .request_split_consent_response_201_payer import (
    RequestSplitConsentResponse201Payer,
)
from .request_split_consent_response_201_recipient import (
    RequestSplitConsentResponse201Recipient,
)
from .request_split_consent_response_201_revoked_by_type_0 import (
    RequestSplitConsentResponse201RevokedByType0,
)
from .request_split_consent_response_201_status import (
    RequestSplitConsentResponse201Status,
)
from .request_sub_account_closure_body import RequestSubAccountClosureBody
from .request_sub_account_closure_response_200 import (
    RequestSubAccountClosureResponse200,
)
from .request_sub_account_closure_response_200_blockers_item import (
    RequestSubAccountClosureResponse200BlockersItem,
)
from .request_sub_account_closure_response_200_status import (
    RequestSubAccountClosureResponse200Status,
)
from .request_subscription_card_update_response_202 import (
    RequestSubscriptionCardUpdateResponse202,
)
from .request_subscription_card_update_response_202_sent_to import (
    RequestSubscriptionCardUpdateResponse202SentTo,
)
from .resend_webhook_event_response_202 import ResendWebhookEventResponse202
from .resume_subscription_response_200 import ResumeSubscriptionResponse200
from .resume_subscription_response_200_billing import (
    ResumeSubscriptionResponse200Billing,
)
from .resume_subscription_response_200_billing_address import (
    ResumeSubscriptionResponse200BillingAddress,
)
from .resume_subscription_response_200_callback_type_0 import (
    ResumeSubscriptionResponse200CallbackType0,
)
from .resume_subscription_response_200_cancellation_type_0 import (
    ResumeSubscriptionResponse200CancellationType0,
)
from .resume_subscription_response_200_cancellation_type_0_canceled_by_type_0 import (
    ResumeSubscriptionResponse200CancellationType0CanceledByType0,
)
from .resume_subscription_response_200_cancellation_type_0_reason_code_type_0 import (
    ResumeSubscriptionResponse200CancellationType0ReasonCodeType0,
)
from .resume_subscription_response_200_current_cycle_type_0 import (
    ResumeSubscriptionResponse200CurrentCycleType0,
)
from .resume_subscription_response_200_customer import (
    ResumeSubscriptionResponse200Customer,
)
from .resume_subscription_response_200_customer_document_type_0 import (
    ResumeSubscriptionResponse200CustomerDocumentType0,
)
from .resume_subscription_response_200_customer_metadata_type_0 import (
    ResumeSubscriptionResponse200CustomerMetadataType0,
)
from .resume_subscription_response_200_customer_telephone_type_0 import (
    ResumeSubscriptionResponse200CustomerTelephoneType0,
)
from .resume_subscription_response_200_discount_type_0 import (
    ResumeSubscriptionResponse200DiscountType0,
)
from .resume_subscription_response_200_geolocation_type_0 import (
    ResumeSubscriptionResponse200GeolocationType0,
)
from .resume_subscription_response_200_items_item import (
    ResumeSubscriptionResponse200ItemsItem,
)
from .resume_subscription_response_200_items_item_images_type_0_item_type_1 import (
    ResumeSubscriptionResponse200ItemsItemImagesType0ItemType1,
)
from .resume_subscription_response_200_items_item_metadata_type_0 import (
    ResumeSubscriptionResponse200ItemsItemMetadataType0,
)
from .resume_subscription_response_200_links import ResumeSubscriptionResponse200Links
from .resume_subscription_response_200_links_additional_property import (
    ResumeSubscriptionResponse200LinksAdditionalProperty,
)
from .resume_subscription_response_200_merchant import (
    ResumeSubscriptionResponse200Merchant,
)
from .resume_subscription_response_200_metadata_type_0 import (
    ResumeSubscriptionResponse200MetadataType0,
)
from .resume_subscription_response_200_pause_type_0 import (
    ResumeSubscriptionResponse200PauseType0,
)
from .resume_subscription_response_200_pause_type_0_paused_by_type_0 import (
    ResumeSubscriptionResponse200PauseType0PausedByType0,
)
from .resume_subscription_response_200_pause_type_0_reason_code_type_0 import (
    ResumeSubscriptionResponse200PauseType0ReasonCodeType0,
)
from .resume_subscription_response_200_renewal_terms_type_0 import (
    ResumeSubscriptionResponse200RenewalTermsType0,
)
from .resume_subscription_response_200_renewal_terms_type_0_discount_method_type_0 import (
    ResumeSubscriptionResponse200RenewalTermsType0DiscountMethodType0,
)
from .resume_subscription_response_200_shipping_type_0 import (
    ResumeSubscriptionResponse200ShippingType0,
)
from .resume_subscription_response_200_splits_type_0_item import (
    ResumeSubscriptionResponse200SplitsType0Item,
)
from .resume_subscription_response_200_status import ResumeSubscriptionResponse200Status
from .revoke_split_consent_response_200 import RevokeSplitConsentResponse200
from .revoke_split_consent_response_200_status import (
    RevokeSplitConsentResponse200Status,
)
from .revoke_sub_account_kyc_link_response_200 import RevokeSubAccountKycLinkResponse200
from .rotate_webhook_secret_response_200 import RotateWebhookSecretResponse200
from .rotate_webhook_secret_response_200_created_by_app_type_0 import (
    RotateWebhookSecretResponse200CreatedByAppType0,
)
from .rotate_webhook_secret_response_200_disabled_reason_type_0 import (
    RotateWebhookSecretResponse200DisabledReasonType0,
)
from .rotate_webhook_secret_response_200_links import (
    RotateWebhookSecretResponse200Links,
)
from .rotate_webhook_secret_response_200_links_additional_property import (
    RotateWebhookSecretResponse200LinksAdditionalProperty,
)
from .rotate_webhook_secret_response_200_merchant import (
    RotateWebhookSecretResponse200Merchant,
)
from .rotate_webhook_secret_response_200_metadata_type_0 import (
    RotateWebhookSecretResponse200MetadataType0,
)
from .search_transactions_body import SearchTransactionsBody
from .search_transactions_body_customer import SearchTransactionsBodyCustomer
from .search_transactions_body_method import SearchTransactionsBodyMethod
from .search_transactions_body_status import SearchTransactionsBodyStatus
from .search_transactions_response_200 import SearchTransactionsResponse200
from .search_transactions_response_200_data_item import (
    SearchTransactionsResponse200DataItem,
)
from .search_transactions_response_200_data_item_customer_type_0 import (
    SearchTransactionsResponse200DataItemCustomerType0,
)
from .search_transactions_response_200_data_item_delivery_type_0 import (
    SearchTransactionsResponse200DataItemDeliveryType0,
)
from .search_transactions_response_200_data_item_delivery_type_0_state import (
    SearchTransactionsResponse200DataItemDeliveryType0State,
)
from .search_transactions_response_200_data_item_items_summary_type_0 import (
    SearchTransactionsResponse200DataItemItemsSummaryType0,
)
from .search_transactions_response_200_links import SearchTransactionsResponse200Links
from .search_transactions_response_200_links_additional_property import (
    SearchTransactionsResponse200LinksAdditionalProperty,
)
from .search_transactions_response_200_merchant import (
    SearchTransactionsResponse200Merchant,
)
from .search_transactions_response_200_page import SearchTransactionsResponse200Page
from .search_transactions_response_200_page_offset import (
    SearchTransactionsResponse200PageOffset,
)
from .search_transactions_response_200_searched_by_item import (
    SearchTransactionsResponse200SearchedByItem,
)
from .simulate_installment_resource import SimulateInstallmentResource
from .simulate_installment_response_200 import SimulateInstallmentResponse200
from .simulate_installment_response_200_amount import (
    SimulateInstallmentResponse200Amount,
)
from .simulate_installment_response_200_links import SimulateInstallmentResponse200Links
from .simulate_installment_response_200_links_installments import (
    SimulateInstallmentResponse200LinksInstallments,
)
from .simulate_installment_response_200_links_payment_methods import (
    SimulateInstallmentResponse200LinksPaymentMethods,
)
from .simulate_installment_response_200_links_self import (
    SimulateInstallmentResponse200LinksSelf,
)
from .simulate_installment_response_200_merchant import (
    SimulateInstallmentResponse200Merchant,
)
from .simulate_installment_response_200_original import (
    SimulateInstallmentResponse200Original,
)
from .simulate_installment_response_200_resource import (
    SimulateInstallmentResponse200Resource,
)
from .simulate_installment_response_200_total_fees import (
    SimulateInstallmentResponse200TotalFees,
)
from .simulate_installments_resource import SimulateInstallmentsResource
from .simulate_installments_response_200 import SimulateInstallmentsResponse200
from .simulate_installments_response_200_installments_item import (
    SimulateInstallmentsResponse200InstallmentsItem,
)
from .simulate_installments_response_200_links import (
    SimulateInstallmentsResponse200Links,
)
from .simulate_installments_response_200_links_installment import (
    SimulateInstallmentsResponse200LinksInstallment,
)
from .simulate_installments_response_200_links_payment_methods import (
    SimulateInstallmentsResponse200LinksPaymentMethods,
)
from .simulate_installments_response_200_links_self import (
    SimulateInstallmentsResponse200LinksSelf,
)
from .simulate_installments_response_200_merchant import (
    SimulateInstallmentsResponse200Merchant,
)
from .simulate_installments_response_200_resource import (
    SimulateInstallmentsResponse200Resource,
)
from .simulate_payment_methods_method import SimulatePaymentMethodsMethod
from .simulate_payment_methods_response_200 import SimulatePaymentMethodsResponse200
from .simulate_payment_methods_response_200_amount import (
    SimulatePaymentMethodsResponse200Amount,
)
from .simulate_payment_methods_response_200_links import (
    SimulatePaymentMethodsResponse200Links,
)
from .simulate_payment_methods_response_200_links_installment import (
    SimulatePaymentMethodsResponse200LinksInstallment,
)
from .simulate_payment_methods_response_200_links_installments import (
    SimulatePaymentMethodsResponse200LinksInstallments,
)
from .simulate_payment_methods_response_200_links_self import (
    SimulatePaymentMethodsResponse200LinksSelf,
)
from .simulate_payment_methods_response_200_merchant import (
    SimulatePaymentMethodsResponse200Merchant,
)
from .simulate_payment_methods_response_200_original import (
    SimulatePaymentMethodsResponse200Original,
)
from .simulate_payment_methods_response_200_resource import (
    SimulatePaymentMethodsResponse200Resource,
)
from .simulate_payment_methods_response_200_total_fees import (
    SimulatePaymentMethodsResponse200TotalFees,
)
from .submit_checkout_payment_body import SubmitCheckoutPaymentBody
from .submit_checkout_payment_body_payment import SubmitCheckoutPaymentBodyPayment
from .submit_checkout_payment_body_payment_method import (
    SubmitCheckoutPaymentBodyPaymentMethod,
)
from .submit_checkout_payment_response_202 import SubmitCheckoutPaymentResponse202
from .submit_checkout_payment_response_202_status import (
    SubmitCheckoutPaymentResponse202Status,
)
from .submit_kyc_step_1_body import SubmitKycStep1Body
from .submit_kyc_step_1_body_document_type import SubmitKycStep1BodyDocumentType
from .submit_kyc_step_1_response_200 import SubmitKycStep1Response200
from .submit_kyc_step_1_response_200_legal_representative_type_0 import (
    SubmitKycStep1Response200LegalRepresentativeType0,
)
from .submit_kyc_step_1_response_200_links import SubmitKycStep1Response200Links
from .submit_kyc_step_1_response_200_onboarding import (
    SubmitKycStep1Response200Onboarding,
)
from .submit_kyc_step_1_response_200_onboarding_checklist import (
    SubmitKycStep1Response200OnboardingChecklist,
)
from .submit_kyc_step_1_response_200_onboarding_overview import (
    SubmitKycStep1Response200OnboardingOverview,
)
from .submit_kyc_step_1_response_200_status_reason_type_0 import (
    SubmitKycStep1Response200StatusReasonType0,
)
from .submit_kyc_step_1_response_200_team_managers_item import (
    SubmitKycStep1Response200TeamManagersItem,
)
from .submit_kyc_step_1_response_200_team_managers_item_role import (
    SubmitKycStep1Response200TeamManagersItemRole,
)
from .submit_kyc_step_2_body_type_0 import SubmitKycStep2BodyType0
from .submit_kyc_step_2_body_type_0_address import SubmitKycStep2BodyType0Address
from .submit_kyc_step_2_body_type_0_owner import SubmitKycStep2BodyType0Owner
from .submit_kyc_step_2_body_type_0_owner_address import (
    SubmitKycStep2BodyType0OwnerAddress,
)
from .submit_kyc_step_2_body_type_0_owner_phone import SubmitKycStep2BodyType0OwnerPhone
from .submit_kyc_step_2_body_type_0_phone import SubmitKycStep2BodyType0Phone
from .submit_kyc_step_2_body_type_1 import SubmitKycStep2BodyType1
from .submit_kyc_step_2_body_type_1_address import SubmitKycStep2BodyType1Address
from .submit_kyc_step_2_body_type_1_phone import SubmitKycStep2BodyType1Phone
from .submit_kyc_step_2_response_200 import SubmitKycStep2Response200
from .submit_kyc_step_2_response_200_legal_representative_type_0 import (
    SubmitKycStep2Response200LegalRepresentativeType0,
)
from .submit_kyc_step_2_response_200_links import SubmitKycStep2Response200Links
from .submit_kyc_step_2_response_200_onboarding import (
    SubmitKycStep2Response200Onboarding,
)
from .submit_kyc_step_2_response_200_onboarding_checklist import (
    SubmitKycStep2Response200OnboardingChecklist,
)
from .submit_kyc_step_2_response_200_onboarding_overview import (
    SubmitKycStep2Response200OnboardingOverview,
)
from .submit_kyc_step_2_response_200_status_reason_type_0 import (
    SubmitKycStep2Response200StatusReasonType0,
)
from .submit_kyc_step_2_response_200_team_managers_item import (
    SubmitKycStep2Response200TeamManagersItem,
)
from .submit_kyc_step_2_response_200_team_managers_item_role import (
    SubmitKycStep2Response200TeamManagersItemRole,
)
from .submit_kyc_step_3_body import SubmitKycStep3Body
from .submit_kyc_step_3_body_documents_item import SubmitKycStep3BodyDocumentsItem
from .submit_kyc_step_3_body_documents_item_document_type import (
    SubmitKycStep3BodyDocumentsItemDocumentType,
)
from .submit_kyc_step_3_response_200 import SubmitKycStep3Response200
from .submit_kyc_step_3_response_200_legal_representative_type_0 import (
    SubmitKycStep3Response200LegalRepresentativeType0,
)
from .submit_kyc_step_3_response_200_links import SubmitKycStep3Response200Links
from .submit_kyc_step_3_response_200_onboarding import (
    SubmitKycStep3Response200Onboarding,
)
from .submit_kyc_step_3_response_200_onboarding_checklist import (
    SubmitKycStep3Response200OnboardingChecklist,
)
from .submit_kyc_step_3_response_200_onboarding_overview import (
    SubmitKycStep3Response200OnboardingOverview,
)
from .submit_kyc_step_3_response_200_status_reason_type_0 import (
    SubmitKycStep3Response200StatusReasonType0,
)
from .submit_kyc_step_3_response_200_team_managers_item import (
    SubmitKycStep3Response200TeamManagersItem,
)
from .submit_kyc_step_3_response_200_team_managers_item_role import (
    SubmitKycStep3Response200TeamManagersItemRole,
)
from .submit_kyc_step_4_body import SubmitKycStep4Body
from .submit_kyc_step_4_body_phone import SubmitKycStep4BodyPhone
from .submit_kyc_step_4_response_200 import SubmitKycStep4Response200
from .submit_kyc_step_4_response_200_legal_representative_type_0 import (
    SubmitKycStep4Response200LegalRepresentativeType0,
)
from .submit_kyc_step_4_response_200_links import SubmitKycStep4Response200Links
from .submit_kyc_step_4_response_200_onboarding import (
    SubmitKycStep4Response200Onboarding,
)
from .submit_kyc_step_4_response_200_onboarding_checklist import (
    SubmitKycStep4Response200OnboardingChecklist,
)
from .submit_kyc_step_4_response_200_onboarding_overview import (
    SubmitKycStep4Response200OnboardingOverview,
)
from .submit_kyc_step_4_response_200_status_reason_type_0 import (
    SubmitKycStep4Response200StatusReasonType0,
)
from .submit_kyc_step_4_response_200_team_managers_item import (
    SubmitKycStep4Response200TeamManagersItem,
)
from .submit_kyc_step_4_response_200_team_managers_item_role import (
    SubmitKycStep4Response200TeamManagersItemRole,
)
from .submit_kyc_step_5_body import SubmitKycStep5Body
from .submit_kyc_step_5_response_200 import SubmitKycStep5Response200
from .submit_kyc_step_5_response_200_company import SubmitKycStep5Response200Company
from .submit_kyc_step_5_response_200_company_legal_representative_type_0 import (
    SubmitKycStep5Response200CompanyLegalRepresentativeType0,
)
from .submit_kyc_step_5_response_200_company_links import (
    SubmitKycStep5Response200CompanyLinks,
)
from .submit_kyc_step_5_response_200_company_onboarding import (
    SubmitKycStep5Response200CompanyOnboarding,
)
from .submit_kyc_step_5_response_200_company_onboarding_checklist import (
    SubmitKycStep5Response200CompanyOnboardingChecklist,
)
from .submit_kyc_step_5_response_200_company_onboarding_overview import (
    SubmitKycStep5Response200CompanyOnboardingOverview,
)
from .submit_kyc_step_5_response_200_company_status_reason_type_0 import (
    SubmitKycStep5Response200CompanyStatusReasonType0,
)
from .submit_kyc_step_5_response_200_company_team_managers_item import (
    SubmitKycStep5Response200CompanyTeamManagersItem,
)
from .submit_kyc_step_5_response_200_company_team_managers_item_role import (
    SubmitKycStep5Response200CompanyTeamManagersItemRole,
)
from .submit_kyc_step_5_response_200_wallet import SubmitKycStep5Response200Wallet
from .submit_kyc_step_5_response_200_wallet_links import (
    SubmitKycStep5Response200WalletLinks,
)
from .submit_kyc_step_5_response_200_wallet_links_additional_property import (
    SubmitKycStep5Response200WalletLinksAdditionalProperty,
)
from .submit_kyc_step_5_response_200_wallet_merchant import (
    SubmitKycStep5Response200WalletMerchant,
)
from .submit_kyc_step_6_body import SubmitKycStep6Body
from .submit_kyc_step_6_response_200 import SubmitKycStep6Response200
from .submit_kyc_step_6_response_200_legal_representative_type_0 import (
    SubmitKycStep6Response200LegalRepresentativeType0,
)
from .submit_kyc_step_6_response_200_links import SubmitKycStep6Response200Links
from .submit_kyc_step_6_response_200_onboarding import (
    SubmitKycStep6Response200Onboarding,
)
from .submit_kyc_step_6_response_200_onboarding_checklist import (
    SubmitKycStep6Response200OnboardingChecklist,
)
from .submit_kyc_step_6_response_200_onboarding_overview import (
    SubmitKycStep6Response200OnboardingOverview,
)
from .submit_kyc_step_6_response_200_status_reason_type_0 import (
    SubmitKycStep6Response200StatusReasonType0,
)
from .submit_kyc_step_6_response_200_team_managers_item import (
    SubmitKycStep6Response200TeamManagersItem,
)
from .submit_kyc_step_6_response_200_team_managers_item_role import (
    SubmitKycStep6Response200TeamManagersItemRole,
)
from .submit_transaction_dispute_body import SubmitTransactionDisputeBody
from .submit_transaction_dispute_body_documents_item import (
    SubmitTransactionDisputeBodyDocumentsItem,
)
from .submit_transaction_dispute_body_documents_item_authentication import (
    SubmitTransactionDisputeBodyDocumentsItemAuthentication,
)
from .submit_transaction_dispute_body_documents_item_type import (
    SubmitTransactionDisputeBodyDocumentsItemType,
)
from .submit_transaction_dispute_response_200 import SubmitTransactionDisputeResponse200
from .submit_transaction_dispute_response_200_billing import (
    SubmitTransactionDisputeResponse200Billing,
)
from .submit_transaction_dispute_response_200_billing_address import (
    SubmitTransactionDisputeResponse200BillingAddress,
)
from .submit_transaction_dispute_response_200_callback_type_0 import (
    SubmitTransactionDisputeResponse200CallbackType0,
)
from .submit_transaction_dispute_response_200_customer_type_0 import (
    SubmitTransactionDisputeResponse200CustomerType0,
)
from .submit_transaction_dispute_response_200_customer_type_0_document import (
    SubmitTransactionDisputeResponse200CustomerType0Document,
)
from .submit_transaction_dispute_response_200_customer_type_0_telephone import (
    SubmitTransactionDisputeResponse200CustomerType0Telephone,
)
from .submit_transaction_dispute_response_200_delivery import (
    SubmitTransactionDisputeResponse200Delivery,
)
from .submit_transaction_dispute_response_200_delivery_state import (
    SubmitTransactionDisputeResponse200DeliveryState,
)
from .submit_transaction_dispute_response_200_discount_type_0 import (
    SubmitTransactionDisputeResponse200DiscountType0,
)
from .submit_transaction_dispute_response_200_disputes_type_0_item import (
    SubmitTransactionDisputeResponse200DisputesType0Item,
)
from .submit_transaction_dispute_response_200_disputes_type_0_item_deadline_type_0 import (
    SubmitTransactionDisputeResponse200DisputesType0ItemDeadlineType0,
)
from .submit_transaction_dispute_response_200_disputes_type_0_item_outcome_type_0 import (
    SubmitTransactionDisputeResponse200DisputesType0ItemOutcomeType0,
)
from .submit_transaction_dispute_response_200_items_type_0_item import (
    SubmitTransactionDisputeResponse200ItemsType0Item,
)
from .submit_transaction_dispute_response_200_links import (
    SubmitTransactionDisputeResponse200Links,
)
from .submit_transaction_dispute_response_200_links_additional_property import (
    SubmitTransactionDisputeResponse200LinksAdditionalProperty,
)
from .submit_transaction_dispute_response_200_merchant import (
    SubmitTransactionDisputeResponse200Merchant,
)
from .submit_transaction_dispute_response_200_method import (
    SubmitTransactionDisputeResponse200Method,
)
from .submit_transaction_dispute_response_200_payment import (
    SubmitTransactionDisputeResponse200Payment,
)
from .submit_transaction_dispute_response_200_payment_group_type_0 import (
    SubmitTransactionDisputeResponse200PaymentGroupType0,
)
from .submit_transaction_dispute_response_200_payment_group_type_0_method import (
    SubmitTransactionDisputeResponse200PaymentGroupType0Method,
)
from .submit_transaction_dispute_response_200_payment_group_type_0_status import (
    SubmitTransactionDisputeResponse200PaymentGroupType0Status,
)
from .submit_transaction_dispute_response_200_payment_provider import (
    SubmitTransactionDisputeResponse200PaymentProvider,
)
from .submit_transaction_dispute_response_200_payment_refused_type_0 import (
    SubmitTransactionDisputeResponse200PaymentRefusedType0,
)
from .submit_transaction_dispute_response_200_payment_refused_type_0_category import (
    SubmitTransactionDisputeResponse200PaymentRefusedType0Category,
)
from .submit_transaction_dispute_response_200_payment_refused_type_0_code import (
    SubmitTransactionDisputeResponse200PaymentRefusedType0Code,
)
from .submit_transaction_dispute_response_200_payment_refused_type_0_type import (
    SubmitTransactionDisputeResponse200PaymentRefusedType0Type,
)
from .submit_transaction_dispute_response_200_payment_version import (
    SubmitTransactionDisputeResponse200PaymentVersion,
)
from .submit_transaction_dispute_response_200_receivables_type_0_item import (
    SubmitTransactionDisputeResponse200ReceivablesType0Item,
)
from .submit_transaction_dispute_response_200_refunds_type_0_item import (
    SubmitTransactionDisputeResponse200RefundsType0Item,
)
from .submit_transaction_dispute_response_200_splits_type_0_item import (
    SubmitTransactionDisputeResponse200SplitsType0Item,
)
from .submit_transaction_dispute_response_200_status import (
    SubmitTransactionDisputeResponse200Status,
)
from .submit_transaction_dispute_response_200_timeline_item import (
    SubmitTransactionDisputeResponse200TimelineItem,
)
from .submit_transaction_dispute_response_200_utm_type_0 import (
    SubmitTransactionDisputeResponse200UtmType0,
)
from .suspend_sub_account_body import SuspendSubAccountBody
from .suspend_sub_account_response_200 import SuspendSubAccountResponse200
from .suspend_sub_account_response_200_status import SuspendSubAccountResponse200Status
from .test_checkout_payment_link_response_200 import TestCheckoutPaymentLinkResponse200
from .test_checkout_payment_link_response_200_items_item import (
    TestCheckoutPaymentLinkResponse200ItemsItem,
)
from .test_checkout_payment_link_response_200_link import (
    TestCheckoutPaymentLinkResponse200Link,
)
from .test_checkout_payment_link_response_200_link_custom_inputs_type_0_item import (
    TestCheckoutPaymentLinkResponse200LinkCustomInputsType0Item,
)
from .test_checkout_payment_link_response_200_link_items_item import (
    TestCheckoutPaymentLinkResponse200LinkItemsItem,
)
from .test_checkout_payment_link_response_200_link_metadata_type_0 import (
    TestCheckoutPaymentLinkResponse200LinkMetadataType0,
)
from .test_checkout_payment_link_response_200_resource import (
    TestCheckoutPaymentLinkResponse200Resource,
)
from .test_checkout_payment_link_response_200_warnings_item import (
    TestCheckoutPaymentLinkResponse200WarningsItem,
)
from .test_checkout_payment_link_response_200_warnings_item_code import (
    TestCheckoutPaymentLinkResponse200WarningsItemCode,
)
from .test_checkout_payment_link_response_201 import TestCheckoutPaymentLinkResponse201
from .test_checkout_payment_link_response_201_items_item import (
    TestCheckoutPaymentLinkResponse201ItemsItem,
)
from .test_checkout_payment_link_response_201_link import (
    TestCheckoutPaymentLinkResponse201Link,
)
from .test_checkout_payment_link_response_201_link_custom_inputs_type_0_item import (
    TestCheckoutPaymentLinkResponse201LinkCustomInputsType0Item,
)
from .test_checkout_payment_link_response_201_link_items_item import (
    TestCheckoutPaymentLinkResponse201LinkItemsItem,
)
from .test_checkout_payment_link_response_201_link_metadata_type_0 import (
    TestCheckoutPaymentLinkResponse201LinkMetadataType0,
)
from .test_checkout_payment_link_response_201_resource import (
    TestCheckoutPaymentLinkResponse201Resource,
)
from .test_checkout_payment_link_response_201_warnings_item import (
    TestCheckoutPaymentLinkResponse201WarningsItem,
)
from .test_checkout_payment_link_response_201_warnings_item_code import (
    TestCheckoutPaymentLinkResponse201WarningsItemCode,
)
from .test_webhook_endpoint_body import TestWebhookEndpointBody
from .test_webhook_endpoint_response_202 import TestWebhookEndpointResponse202
from .tokenize_browser_card_body import TokenizeBrowserCardBody
from .tokenize_browser_card_response_201 import TokenizeBrowserCardResponse201
from .tokenize_browser_card_response_201_card import TokenizeBrowserCardResponse201Card
from .update_address_body import UpdateAddressBody
from .update_address_body_metadata import UpdateAddressBodyMetadata
from .update_address_patch_body import UpdateAddressPatchBody
from .update_address_patch_body_metadata import UpdateAddressPatchBodyMetadata
from .update_address_patch_response_200 import UpdateAddressPatchResponse200
from .update_address_patch_response_200_links import UpdateAddressPatchResponse200Links
from .update_address_patch_response_200_links_additional_property import (
    UpdateAddressPatchResponse200LinksAdditionalProperty,
)
from .update_address_patch_response_200_merchant import (
    UpdateAddressPatchResponse200Merchant,
)
from .update_address_patch_response_200_metadata_type_0 import (
    UpdateAddressPatchResponse200MetadataType0,
)
from .update_address_patch_response_200_owner_type import (
    UpdateAddressPatchResponse200OwnerType,
)
from .update_address_response_200 import UpdateAddressResponse200
from .update_address_response_200_links import UpdateAddressResponse200Links
from .update_address_response_200_links_additional_property import (
    UpdateAddressResponse200LinksAdditionalProperty,
)
from .update_address_response_200_merchant import UpdateAddressResponse200Merchant
from .update_address_response_200_metadata_type_0 import (
    UpdateAddressResponse200MetadataType0,
)
from .update_address_response_200_owner_type import UpdateAddressResponse200OwnerType
from .update_checkout_payment_link_body import UpdateCheckoutPaymentLinkBody
from .update_checkout_payment_link_body_custom_inputs_item import (
    UpdateCheckoutPaymentLinkBodyCustomInputsItem,
)
from .update_checkout_payment_link_body_items_item import (
    UpdateCheckoutPaymentLinkBodyItemsItem,
)
from .update_checkout_payment_link_body_metadata import (
    UpdateCheckoutPaymentLinkBodyMetadata,
)
from .update_checkout_payment_link_patch_body import UpdateCheckoutPaymentLinkPatchBody
from .update_checkout_payment_link_patch_body_custom_inputs_item import (
    UpdateCheckoutPaymentLinkPatchBodyCustomInputsItem,
)
from .update_checkout_payment_link_patch_body_items_item import (
    UpdateCheckoutPaymentLinkPatchBodyItemsItem,
)
from .update_checkout_payment_link_patch_body_metadata import (
    UpdateCheckoutPaymentLinkPatchBodyMetadata,
)
from .update_checkout_payment_link_patch_response_200 import (
    UpdateCheckoutPaymentLinkPatchResponse200,
)
from .update_checkout_payment_link_patch_response_200_custom_inputs_type_0_item import (
    UpdateCheckoutPaymentLinkPatchResponse200CustomInputsType0Item,
)
from .update_checkout_payment_link_patch_response_200_items_item import (
    UpdateCheckoutPaymentLinkPatchResponse200ItemsItem,
)
from .update_checkout_payment_link_patch_response_200_metadata_type_0 import (
    UpdateCheckoutPaymentLinkPatchResponse200MetadataType0,
)
from .update_checkout_payment_link_response_200 import (
    UpdateCheckoutPaymentLinkResponse200,
)
from .update_checkout_payment_link_response_200_custom_inputs_type_0_item import (
    UpdateCheckoutPaymentLinkResponse200CustomInputsType0Item,
)
from .update_checkout_payment_link_response_200_items_item import (
    UpdateCheckoutPaymentLinkResponse200ItemsItem,
)
from .update_checkout_payment_link_response_200_metadata_type_0 import (
    UpdateCheckoutPaymentLinkResponse200MetadataType0,
)
from .update_checkout_session_body import UpdateCheckoutSessionBody
from .update_checkout_session_body_address import UpdateCheckoutSessionBodyAddress
from .update_checkout_session_body_ambient import UpdateCheckoutSessionBodyAmbient
from .update_checkout_session_body_client import UpdateCheckoutSessionBodyClient
from .update_checkout_session_body_cookies import UpdateCheckoutSessionBodyCookies
from .update_checkout_session_body_coupons_item_type_1 import (
    UpdateCheckoutSessionBodyCouponsItemType1,
)
from .update_checkout_session_body_customer import UpdateCheckoutSessionBodyCustomer
from .update_checkout_session_body_items_item import UpdateCheckoutSessionBodyItemsItem
from .update_checkout_session_body_line_items_item import (
    UpdateCheckoutSessionBodyLineItemsItem,
)
from .update_checkout_session_body_metadata import UpdateCheckoutSessionBodyMetadata
from .update_checkout_session_body_payment_methods_item_type_1 import (
    UpdateCheckoutSessionBodyPaymentMethodsItemType1,
)
from .update_checkout_session_body_redirect_urls import (
    UpdateCheckoutSessionBodyRedirectUrls,
)
from .update_checkout_session_body_redirect_urls_additional_property_type_1 import (
    UpdateCheckoutSessionBodyRedirectUrlsAdditionalPropertyType1,
)
from .update_checkout_session_body_shipping_delivery import (
    UpdateCheckoutSessionBodyShippingDelivery,
)
from .update_checkout_session_body_status import UpdateCheckoutSessionBodyStatus
from .update_checkout_session_body_utm import UpdateCheckoutSessionBodyUtm
from .update_checkout_session_response_200 import UpdateCheckoutSessionResponse200
from .update_checkout_session_response_200_address_type_0 import (
    UpdateCheckoutSessionResponse200AddressType0,
)
from .update_checkout_session_response_200_cookies_type_0 import (
    UpdateCheckoutSessionResponse200CookiesType0,
)
from .update_checkout_session_response_200_coupons_item import (
    UpdateCheckoutSessionResponse200CouponsItem,
)
from .update_checkout_session_response_200_currency import (
    UpdateCheckoutSessionResponse200Currency,
)
from .update_checkout_session_response_200_custom_fields_type_0 import (
    UpdateCheckoutSessionResponse200CustomFieldsType0,
)
from .update_checkout_session_response_200_customer_type_0 import (
    UpdateCheckoutSessionResponse200CustomerType0,
)
from .update_checkout_session_response_200_installments_type_0 import (
    UpdateCheckoutSessionResponse200InstallmentsType0,
)
from .update_checkout_session_response_200_line_items_item import (
    UpdateCheckoutSessionResponse200LineItemsItem,
)
from .update_checkout_session_response_200_line_items_item_metadata_type_0 import (
    UpdateCheckoutSessionResponse200LineItemsItemMetadataType0,
)
from .update_checkout_session_response_200_metadata_type_0 import (
    UpdateCheckoutSessionResponse200MetadataType0,
)
from .update_checkout_session_response_200_object import (
    UpdateCheckoutSessionResponse200Object,
)
from .update_checkout_session_response_200_payment_methods_item_type_1 import (
    UpdateCheckoutSessionResponse200PaymentMethodsItemType1,
)
from .update_checkout_session_response_200_payment_selection_type_0 import (
    UpdateCheckoutSessionResponse200PaymentSelectionType0,
)
from .update_checkout_session_response_200_redirect_urls import (
    UpdateCheckoutSessionResponse200RedirectUrls,
)
from .update_checkout_session_response_200_status import (
    UpdateCheckoutSessionResponse200Status,
)
from .update_checkout_session_response_200_totals import (
    UpdateCheckoutSessionResponse200Totals,
)
from .update_checkout_session_response_200_utm_type_0 import (
    UpdateCheckoutSessionResponse200UtmType0,
)
from .update_coupon_body import UpdateCouponBody
from .update_coupon_body_scope import UpdateCouponBodyScope
from .update_coupon_body_type import UpdateCouponBodyType
from .update_coupon_response_200 import UpdateCouponResponse200
from .update_coupon_response_200_scope import UpdateCouponResponse200Scope
from .update_coupon_response_200_type import UpdateCouponResponse200Type
from .update_customer_body import UpdateCustomerBody
from .update_customer_body_document import UpdateCustomerBodyDocument
from .update_customer_body_document_type import UpdateCustomerBodyDocumentType
from .update_customer_body_gender import UpdateCustomerBodyGender
from .update_customer_body_metadata import UpdateCustomerBodyMetadata
from .update_customer_body_telephone import UpdateCustomerBodyTelephone
from .update_customer_put_body import UpdateCustomerPutBody
from .update_customer_put_body_document import UpdateCustomerPutBodyDocument
from .update_customer_put_body_document_type import UpdateCustomerPutBodyDocumentType
from .update_customer_put_body_gender import UpdateCustomerPutBodyGender
from .update_customer_put_body_metadata import UpdateCustomerPutBodyMetadata
from .update_customer_put_body_telephone import UpdateCustomerPutBodyTelephone
from .update_customer_put_response_200 import UpdateCustomerPutResponse200
from .update_customer_put_response_200_document_type_0 import (
    UpdateCustomerPutResponse200DocumentType0,
)
from .update_customer_put_response_200_document_type_0_type_type_0 import (
    UpdateCustomerPutResponse200DocumentType0TypeType0,
)
from .update_customer_put_response_200_links import UpdateCustomerPutResponse200Links
from .update_customer_put_response_200_links_additional_property import (
    UpdateCustomerPutResponse200LinksAdditionalProperty,
)
from .update_customer_put_response_200_merchant import (
    UpdateCustomerPutResponse200Merchant,
)
from .update_customer_put_response_200_metadata_type_0 import (
    UpdateCustomerPutResponse200MetadataType0,
)
from .update_customer_put_response_200_telephone_type_0 import (
    UpdateCustomerPutResponse200TelephoneType0,
)
from .update_customer_response_200 import UpdateCustomerResponse200
from .update_customer_response_200_document_type_0 import (
    UpdateCustomerResponse200DocumentType0,
)
from .update_customer_response_200_document_type_0_type_type_0 import (
    UpdateCustomerResponse200DocumentType0TypeType0,
)
from .update_customer_response_200_links import UpdateCustomerResponse200Links
from .update_customer_response_200_links_additional_property import (
    UpdateCustomerResponse200LinksAdditionalProperty,
)
from .update_customer_response_200_merchant import UpdateCustomerResponse200Merchant
from .update_customer_response_200_metadata_type_0 import (
    UpdateCustomerResponse200MetadataType0,
)
from .update_customer_response_200_telephone_type_0 import (
    UpdateCustomerResponse200TelephoneType0,
)
from .update_marketplace_plan_body import UpdateMarketplacePlanBody
from .update_marketplace_plan_body_boleto import UpdateMarketplacePlanBodyBoleto
from .update_marketplace_plan_body_card_brand_fees_type_0_item import (
    UpdateMarketplacePlanBodyCardBrandFeesType0Item,
)
from .update_marketplace_plan_body_credit import UpdateMarketplacePlanBodyCredit
from .update_marketplace_plan_body_credit_installments_item import (
    UpdateMarketplacePlanBodyCreditInstallmentsItem,
)
from .update_marketplace_plan_body_debit import UpdateMarketplacePlanBodyDebit
from .update_marketplace_plan_body_pix import UpdateMarketplacePlanBodyPix
from .update_marketplace_plan_response_200 import UpdateMarketplacePlanResponse200
from .update_marketplace_plan_response_200_boleto import (
    UpdateMarketplacePlanResponse200Boleto,
)
from .update_marketplace_plan_response_200_card_brand_fees_type_0_item import (
    UpdateMarketplacePlanResponse200CardBrandFeesType0Item,
)
from .update_marketplace_plan_response_200_credit import (
    UpdateMarketplacePlanResponse200Credit,
)
from .update_marketplace_plan_response_200_credit_installments_type_0_item import (
    UpdateMarketplacePlanResponse200CreditInstallmentsType0Item,
)
from .update_marketplace_plan_response_200_debit import (
    UpdateMarketplacePlanResponse200Debit,
)
from .update_marketplace_plan_response_200_pix import (
    UpdateMarketplacePlanResponse200Pix,
)
from .update_product_body import UpdateProductBody
from .update_product_body_fiscal_type_0 import UpdateProductBodyFiscalType0
from .update_product_body_fiscal_type_0_kind import UpdateProductBodyFiscalType0Kind
from .update_product_body_type import UpdateProductBodyType
from .update_product_put_body import UpdateProductPutBody
from .update_product_put_body_fiscal_type_0 import UpdateProductPutBodyFiscalType0
from .update_product_put_body_fiscal_type_0_kind import (
    UpdateProductPutBodyFiscalType0Kind,
)
from .update_product_put_body_type import UpdateProductPutBodyType
from .update_product_put_response_200 import UpdateProductPutResponse200
from .update_product_put_response_200_fiscal_type_0 import (
    UpdateProductPutResponse200FiscalType0,
)
from .update_product_put_response_200_fiscal_type_0_kind import (
    UpdateProductPutResponse200FiscalType0Kind,
)
from .update_product_put_response_200_images_type_0_item_type_1 import (
    UpdateProductPutResponse200ImagesType0ItemType1,
)
from .update_product_put_response_200_type import UpdateProductPutResponse200Type
from .update_product_put_response_200_variants_item import (
    UpdateProductPutResponse200VariantsItem,
)
from .update_product_put_response_200_variants_item_attributes_type_0 import (
    UpdateProductPutResponse200VariantsItemAttributesType0,
)
from .update_product_put_response_200_variants_item_fiscal_type_0 import (
    UpdateProductPutResponse200VariantsItemFiscalType0,
)
from .update_product_put_response_200_variants_item_fiscal_type_0_kind import (
    UpdateProductPutResponse200VariantsItemFiscalType0Kind,
)
from .update_product_put_response_200_variants_item_images_type_0_item_type_1 import (
    UpdateProductPutResponse200VariantsItemImagesType0ItemType1,
)
from .update_product_put_response_200_variants_item_metadata_type_0 import (
    UpdateProductPutResponse200VariantsItemMetadataType0,
)
from .update_product_put_response_200_variants_item_pricing import (
    UpdateProductPutResponse200VariantsItemPricing,
)
from .update_product_put_response_200_variants_item_pricing_schema import (
    UpdateProductPutResponse200VariantsItemPricingSchema,
)
from .update_product_put_response_200_variants_item_pricing_type import (
    UpdateProductPutResponse200VariantsItemPricingType,
)
from .update_product_response_200 import UpdateProductResponse200
from .update_product_response_200_fiscal_type_0 import (
    UpdateProductResponse200FiscalType0,
)
from .update_product_response_200_fiscal_type_0_kind import (
    UpdateProductResponse200FiscalType0Kind,
)
from .update_product_response_200_images_type_0_item_type_1 import (
    UpdateProductResponse200ImagesType0ItemType1,
)
from .update_product_response_200_type import UpdateProductResponse200Type
from .update_product_response_200_variants_item import (
    UpdateProductResponse200VariantsItem,
)
from .update_product_response_200_variants_item_attributes_type_0 import (
    UpdateProductResponse200VariantsItemAttributesType0,
)
from .update_product_response_200_variants_item_fiscal_type_0 import (
    UpdateProductResponse200VariantsItemFiscalType0,
)
from .update_product_response_200_variants_item_fiscal_type_0_kind import (
    UpdateProductResponse200VariantsItemFiscalType0Kind,
)
from .update_product_response_200_variants_item_images_type_0_item_type_1 import (
    UpdateProductResponse200VariantsItemImagesType0ItemType1,
)
from .update_product_response_200_variants_item_metadata_type_0 import (
    UpdateProductResponse200VariantsItemMetadataType0,
)
from .update_product_response_200_variants_item_pricing import (
    UpdateProductResponse200VariantsItemPricing,
)
from .update_product_response_200_variants_item_pricing_schema import (
    UpdateProductResponse200VariantsItemPricingSchema,
)
from .update_product_response_200_variants_item_pricing_type import (
    UpdateProductResponse200VariantsItemPricingType,
)
from .update_product_variant_body import UpdateProductVariantBody
from .update_product_variant_body_attributes import UpdateProductVariantBodyAttributes
from .update_product_variant_body_fiscal_type_0 import (
    UpdateProductVariantBodyFiscalType0,
)
from .update_product_variant_body_fiscal_type_0_kind import (
    UpdateProductVariantBodyFiscalType0Kind,
)
from .update_product_variant_body_metadata import UpdateProductVariantBodyMetadata
from .update_product_variant_body_pricing import UpdateProductVariantBodyPricing
from .update_product_variant_body_pricing_billing_frequency import (
    UpdateProductVariantBodyPricingBillingFrequency,
)
from .update_product_variant_body_pricing_billing_type import (
    UpdateProductVariantBodyPricingBillingType,
)
from .update_product_variant_body_pricing_schema import (
    UpdateProductVariantBodyPricingSchema,
)
from .update_product_variant_body_pricing_tiers_item import (
    UpdateProductVariantBodyPricingTiersItem,
)
from .update_product_variant_body_pricing_tiers_mode import (
    UpdateProductVariantBodyPricingTiersMode,
)
from .update_product_variant_body_pricing_transform_quantity import (
    UpdateProductVariantBodyPricingTransformQuantity,
)
from .update_product_variant_body_pricing_transform_quantity_round import (
    UpdateProductVariantBodyPricingTransformQuantityRound,
)
from .update_product_variant_body_pricing_trial_interval import (
    UpdateProductVariantBodyPricingTrialInterval,
)
from .update_product_variant_body_pricing_type import (
    UpdateProductVariantBodyPricingType,
)
from .update_product_variant_body_pricing_usage_aggregation import (
    UpdateProductVariantBodyPricingUsageAggregation,
)
from .update_product_variant_body_pricing_usage_type import (
    UpdateProductVariantBodyPricingUsageType,
)
from .update_product_variant_put_body import UpdateProductVariantPutBody
from .update_product_variant_put_body_attributes import (
    UpdateProductVariantPutBodyAttributes,
)
from .update_product_variant_put_body_fiscal_type_0 import (
    UpdateProductVariantPutBodyFiscalType0,
)
from .update_product_variant_put_body_fiscal_type_0_kind import (
    UpdateProductVariantPutBodyFiscalType0Kind,
)
from .update_product_variant_put_body_metadata import (
    UpdateProductVariantPutBodyMetadata,
)
from .update_product_variant_put_body_pricing import UpdateProductVariantPutBodyPricing
from .update_product_variant_put_body_pricing_billing_frequency import (
    UpdateProductVariantPutBodyPricingBillingFrequency,
)
from .update_product_variant_put_body_pricing_billing_type import (
    UpdateProductVariantPutBodyPricingBillingType,
)
from .update_product_variant_put_body_pricing_schema import (
    UpdateProductVariantPutBodyPricingSchema,
)
from .update_product_variant_put_body_pricing_tiers_item import (
    UpdateProductVariantPutBodyPricingTiersItem,
)
from .update_product_variant_put_body_pricing_tiers_mode import (
    UpdateProductVariantPutBodyPricingTiersMode,
)
from .update_product_variant_put_body_pricing_transform_quantity import (
    UpdateProductVariantPutBodyPricingTransformQuantity,
)
from .update_product_variant_put_body_pricing_transform_quantity_round import (
    UpdateProductVariantPutBodyPricingTransformQuantityRound,
)
from .update_product_variant_put_body_pricing_trial_interval import (
    UpdateProductVariantPutBodyPricingTrialInterval,
)
from .update_product_variant_put_body_pricing_type import (
    UpdateProductVariantPutBodyPricingType,
)
from .update_product_variant_put_body_pricing_usage_aggregation import (
    UpdateProductVariantPutBodyPricingUsageAggregation,
)
from .update_product_variant_put_body_pricing_usage_type import (
    UpdateProductVariantPutBodyPricingUsageType,
)
from .update_product_variant_put_response_200 import UpdateProductVariantPutResponse200
from .update_product_variant_put_response_200_attributes_type_0 import (
    UpdateProductVariantPutResponse200AttributesType0,
)
from .update_product_variant_put_response_200_fiscal_type_0 import (
    UpdateProductVariantPutResponse200FiscalType0,
)
from .update_product_variant_put_response_200_fiscal_type_0_kind import (
    UpdateProductVariantPutResponse200FiscalType0Kind,
)
from .update_product_variant_put_response_200_images_type_0_item_type_1 import (
    UpdateProductVariantPutResponse200ImagesType0ItemType1,
)
from .update_product_variant_put_response_200_metadata_type_0 import (
    UpdateProductVariantPutResponse200MetadataType0,
)
from .update_product_variant_put_response_200_pricing import (
    UpdateProductVariantPutResponse200Pricing,
)
from .update_product_variant_put_response_200_pricing_schema import (
    UpdateProductVariantPutResponse200PricingSchema,
)
from .update_product_variant_put_response_200_pricing_type import (
    UpdateProductVariantPutResponse200PricingType,
)
from .update_product_variant_response_200 import UpdateProductVariantResponse200
from .update_product_variant_response_200_attributes_type_0 import (
    UpdateProductVariantResponse200AttributesType0,
)
from .update_product_variant_response_200_fiscal_type_0 import (
    UpdateProductVariantResponse200FiscalType0,
)
from .update_product_variant_response_200_fiscal_type_0_kind import (
    UpdateProductVariantResponse200FiscalType0Kind,
)
from .update_product_variant_response_200_images_type_0_item_type_1 import (
    UpdateProductVariantResponse200ImagesType0ItemType1,
)
from .update_product_variant_response_200_metadata_type_0 import (
    UpdateProductVariantResponse200MetadataType0,
)
from .update_product_variant_response_200_pricing import (
    UpdateProductVariantResponse200Pricing,
)
from .update_product_variant_response_200_pricing_schema import (
    UpdateProductVariantResponse200PricingSchema,
)
from .update_product_variant_response_200_pricing_type import (
    UpdateProductVariantResponse200PricingType,
)
from .update_sub_account_body import UpdateSubAccountBody
from .update_sub_account_body_platform_fee_type_0 import (
    UpdateSubAccountBodyPlatformFeeType0,
)
from .update_sub_account_body_platform_fee_type_0_type import (
    UpdateSubAccountBodyPlatformFeeType0Type,
)
from .update_sub_account_response_200 import UpdateSubAccountResponse200
from .update_sub_account_response_200_environment import (
    UpdateSubAccountResponse200Environment,
)
from .update_sub_account_response_200_platform_fee_type_0 import (
    UpdateSubAccountResponse200PlatformFeeType0,
)
from .update_sub_account_response_200_platform_fee_type_0_type import (
    UpdateSubAccountResponse200PlatformFeeType0Type,
)
from .update_subscription_item_body import UpdateSubscriptionItemBody
from .update_subscription_item_put_body import UpdateSubscriptionItemPutBody
from .update_subscription_item_put_response_200 import (
    UpdateSubscriptionItemPutResponse200,
)
from .update_subscription_item_put_response_200_images_type_0_item_type_1 import (
    UpdateSubscriptionItemPutResponse200ImagesType0ItemType1,
)
from .update_subscription_item_put_response_200_links import (
    UpdateSubscriptionItemPutResponse200Links,
)
from .update_subscription_item_put_response_200_links_additional_property import (
    UpdateSubscriptionItemPutResponse200LinksAdditionalProperty,
)
from .update_subscription_item_put_response_200_merchant import (
    UpdateSubscriptionItemPutResponse200Merchant,
)
from .update_subscription_item_put_response_200_metadata_type_0 import (
    UpdateSubscriptionItemPutResponse200MetadataType0,
)
from .update_subscription_item_response_200 import UpdateSubscriptionItemResponse200
from .update_subscription_item_response_200_images_type_0_item_type_1 import (
    UpdateSubscriptionItemResponse200ImagesType0ItemType1,
)
from .update_subscription_item_response_200_links import (
    UpdateSubscriptionItemResponse200Links,
)
from .update_subscription_item_response_200_links_additional_property import (
    UpdateSubscriptionItemResponse200LinksAdditionalProperty,
)
from .update_subscription_item_response_200_merchant import (
    UpdateSubscriptionItemResponse200Merchant,
)
from .update_subscription_item_response_200_metadata_type_0 import (
    UpdateSubscriptionItemResponse200MetadataType0,
)
from .update_subscription_split_body import UpdateSubscriptionSplitBody
from .update_subscription_split_body_type import UpdateSubscriptionSplitBodyType
from .update_subscription_split_put_body import UpdateSubscriptionSplitPutBody
from .update_subscription_split_put_body_type import UpdateSubscriptionSplitPutBodyType
from .update_subscription_split_put_response_200 import (
    UpdateSubscriptionSplitPutResponse200,
)
from .update_subscription_split_put_response_200_links import (
    UpdateSubscriptionSplitPutResponse200Links,
)
from .update_subscription_split_put_response_200_links_additional_property import (
    UpdateSubscriptionSplitPutResponse200LinksAdditionalProperty,
)
from .update_subscription_split_put_response_200_merchant import (
    UpdateSubscriptionSplitPutResponse200Merchant,
)
from .update_subscription_split_response_200 import UpdateSubscriptionSplitResponse200
from .update_subscription_split_response_200_links import (
    UpdateSubscriptionSplitResponse200Links,
)
from .update_subscription_split_response_200_links_additional_property import (
    UpdateSubscriptionSplitResponse200LinksAdditionalProperty,
)
from .update_subscription_split_response_200_merchant import (
    UpdateSubscriptionSplitResponse200Merchant,
)
from .update_webhook_endpoint_body import UpdateWebhookEndpointBody
from .update_webhook_endpoint_body_events_item import (
    UpdateWebhookEndpointBodyEventsItem,
)
from .update_webhook_endpoint_body_metadata import UpdateWebhookEndpointBodyMetadata
from .update_webhook_endpoint_response_200 import UpdateWebhookEndpointResponse200
from .update_webhook_endpoint_response_200_created_by_app_type_0 import (
    UpdateWebhookEndpointResponse200CreatedByAppType0,
)
from .update_webhook_endpoint_response_200_disabled_reason_type_0 import (
    UpdateWebhookEndpointResponse200DisabledReasonType0,
)
from .update_webhook_endpoint_response_200_links import (
    UpdateWebhookEndpointResponse200Links,
)
from .update_webhook_endpoint_response_200_links_additional_property import (
    UpdateWebhookEndpointResponse200LinksAdditionalProperty,
)
from .update_webhook_endpoint_response_200_merchant import (
    UpdateWebhookEndpointResponse200Merchant,
)
from .update_webhook_endpoint_response_200_metadata_type_0 import (
    UpdateWebhookEndpointResponse200MetadataType0,
)
from .utils_card_bin_validation_response_200 import UtilsCardBinValidationResponse200
from .utils_card_bin_validation_response_200_intel_type_0 import (
    UtilsCardBinValidationResponse200IntelType0,
)
from .utils_card_bin_validation_response_200_links import (
    UtilsCardBinValidationResponse200Links,
)
from .utils_card_bin_validation_response_200_links_additional_property import (
    UtilsCardBinValidationResponse200LinksAdditionalProperty,
)
from .utils_card_bin_validation_response_200_merchant import (
    UtilsCardBinValidationResponse200Merchant,
)
from .utils_company_types_response_200 import UtilsCompanyTypesResponse200
from .utils_company_types_response_200_data_item import (
    UtilsCompanyTypesResponse200DataItem,
)
from .utils_corporate_document_check_response_200 import (
    UtilsCorporateDocumentCheckResponse200,
)
from .utils_corporate_document_check_response_200_address_type_0 import (
    UtilsCorporateDocumentCheckResponse200AddressType0,
)
from .utils_corporate_document_check_response_200_merchant import (
    UtilsCorporateDocumentCheckResponse200Merchant,
)
from .utils_corporate_document_check_response_200_partners_item import (
    UtilsCorporateDocumentCheckResponse200PartnersItem,
)
from .utils_corporate_document_check_response_200_secondary_cnaes_item import (
    UtilsCorporateDocumentCheckResponse200SecondaryCnaesItem,
)
from .utils_corporate_document_check_response_200_type_type_0 import (
    UtilsCorporateDocumentCheckResponse200TypeType0,
)
from .utils_metadata_response_200 import UtilsMetadataResponse200
from .utils_metadata_response_200_data import UtilsMetadataResponse200Data
from .utils_postcode_validation_response_200 import UtilsPostcodeValidationResponse200
from .utils_postcode_validation_response_200_address_type_0 import (
    UtilsPostcodeValidationResponse200AddressType0,
)
from .utils_postcode_validation_response_200_merchant import (
    UtilsPostcodeValidationResponse200Merchant,
)
from .utils_roles_of_user_response_200 import UtilsRolesOfUserResponse200
from .utils_rules_of_recurrencies_response_200 import (
    UtilsRulesOfRecurrenciesResponse200,
)
from .utils_rules_of_recurrencies_response_200_data import (
    UtilsRulesOfRecurrenciesResponse200Data,
)
from .utils_rules_of_recurrencies_response_200_data_frequency_count import (
    UtilsRulesOfRecurrenciesResponse200DataFrequencyCount,
)
from .utils_types_of_bank_accounts_response_200 import (
    UtilsTypesOfBankAccountsResponse200,
)
from .utils_types_of_bank_accounts_response_200_data_item import (
    UtilsTypesOfBankAccountsResponse200DataItem,
)
from .utils_types_of_company_response_200 import UtilsTypesOfCompanyResponse200
from .utils_types_of_company_response_200_data_item import (
    UtilsTypesOfCompanyResponse200DataItem,
)
from .utils_types_of_refund_response_200 import UtilsTypesOfRefundResponse200
from .utils_types_of_refund_response_200_data_item import (
    UtilsTypesOfRefundResponse200DataItem,
)
from .utils_types_of_webhooks_response_200 import UtilsTypesOfWebhooksResponse200
from .utils_types_of_webhooks_response_200_data_item import (
    UtilsTypesOfWebhooksResponse200DataItem,
)
from .validate_coupon_body import ValidateCouponBody
from .validate_coupon_response_200 import ValidateCouponResponse200
from .validate_coupon_response_200_discount_type_0 import (
    ValidateCouponResponse200DiscountType0,
)
from .validate_coupon_response_200_discount_type_0_type import (
    ValidateCouponResponse200DiscountType0Type,
)
from .validate_kyc_invite_code_body import ValidateKycInviteCodeBody
from .validate_kyc_invite_code_body_document_type import (
    ValidateKycInviteCodeBodyDocumentType,
)
from .validate_kyc_invite_code_response_200 import ValidateKycInviteCodeResponse200
from .validate_kyc_invite_code_response_200_reason_type_0 import (
    ValidateKycInviteCodeResponse200ReasonType0,
)
from .validate_kyc_invite_code_response_200_unlocks_item import (
    ValidateKycInviteCodeResponse200UnlocksItem,
)
from .view_kyc_onboarding_response_200 import ViewKycOnboardingResponse200
from .view_kyc_onboarding_response_200_legal_representative_type_0 import (
    ViewKycOnboardingResponse200LegalRepresentativeType0,
)
from .view_kyc_onboarding_response_200_links import ViewKycOnboardingResponse200Links
from .view_kyc_onboarding_response_200_onboarding import (
    ViewKycOnboardingResponse200Onboarding,
)
from .view_kyc_onboarding_response_200_onboarding_checklist import (
    ViewKycOnboardingResponse200OnboardingChecklist,
)
from .view_kyc_onboarding_response_200_onboarding_overview import (
    ViewKycOnboardingResponse200OnboardingOverview,
)
from .view_kyc_onboarding_response_200_status_reason_type_0 import (
    ViewKycOnboardingResponse200StatusReasonType0,
)
from .view_kyc_onboarding_response_200_team_managers_item import (
    ViewKycOnboardingResponse200TeamManagersItem,
)
from .view_kyc_onboarding_response_200_team_managers_item_role import (
    ViewKycOnboardingResponse200TeamManagersItemRole,
)
from .webhook_event_payload import WebhookEventPayload
from .webhook_event_payload_payload import WebhookEventPayloadPayload
from .webhook_event_payload_payload_object import WebhookEventPayloadPayloadObject

__all__ = (
    "AddDisputeEvidenceBody",
    "AddDisputeEvidenceBodyDocumentsItem",
    "AddDisputeEvidenceBodyDocumentsItemAuthentication",
    "AddDisputeEvidenceBodyDocumentsItemType",
    "AddDisputeEvidenceResponse200",
    "AddDisputeEvidenceResponse200Deadline",
    "AddDisputeEvidenceResponse200Evidence",
    "AddDisputeEvidenceResponse200OutcomeType0",
    "AddDisputeEvidenceResponse200ReasonCategory",
    "AddDisputeEvidenceResponse200Status",
    "AddSubscriptionItemBody",
    "AddSubscriptionItemBodyMetadata",
    "AddSubscriptionItemResponse201",
    "AddSubscriptionItemResponse201ImagesType0ItemType1",
    "AddSubscriptionItemResponse201Links",
    "AddSubscriptionItemResponse201LinksAdditionalProperty",
    "AddSubscriptionItemResponse201Merchant",
    "AddSubscriptionItemResponse201MetadataType0",
    "AddSubscriptionSplitBody",
    "AddSubscriptionSplitBodyType",
    "AddSubscriptionSplitResponse201",
    "AddSubscriptionSplitResponse201Links",
    "AddSubscriptionSplitResponse201LinksAdditionalProperty",
    "AddSubscriptionSplitResponse201Merchant",
    "AddSubscriptionSplitResponse201SplitsItem",
    "AddSubscriptionSplitResponse201SplitsItemLinks",
    "AddSubscriptionSplitResponse201SplitsItemLinksAdditionalProperty",
    "AddSubscriptionSplitResponse201SplitsItemMerchant",
    "AddSubscriptionThresholdBody",
    "AddSubscriptionThresholdBodyKind",
    "AddSubscriptionThresholdResponse201",
    "AddSubscriptionThresholdResponse201Kind",
    "AssignSubAccountPlanBody",
    "AssignSubAccountPlanResponse200",
    "CancelSubAccountClosureRequestResponse200",
    "CancelSubAccountClosureRequestResponse200BlockersItem",
    "CancelSubAccountClosureRequestResponse200Status",
    "CancelSubscriptionBody",
    "CancelSubscriptionBodyReasonCode",
    "CancelSubscriptionResponse200",
    "CancelSubscriptionResponse200Billing",
    "CancelSubscriptionResponse200BillingAddress",
    "CancelSubscriptionResponse200CallbackType0",
    "CancelSubscriptionResponse200CancellationType0",
    "CancelSubscriptionResponse200CancellationType0CanceledByType0",
    "CancelSubscriptionResponse200CancellationType0ReasonCodeType0",
    "CancelSubscriptionResponse200CurrentCycleType0",
    "CancelSubscriptionResponse200Customer",
    "CancelSubscriptionResponse200CustomerDocumentType0",
    "CancelSubscriptionResponse200CustomerMetadataType0",
    "CancelSubscriptionResponse200CustomerTelephoneType0",
    "CancelSubscriptionResponse200DiscountType0",
    "CancelSubscriptionResponse200GeolocationType0",
    "CancelSubscriptionResponse200ItemsItem",
    "CancelSubscriptionResponse200ItemsItemImagesType0ItemType1",
    "CancelSubscriptionResponse200ItemsItemMetadataType0",
    "CancelSubscriptionResponse200Links",
    "CancelSubscriptionResponse200LinksAdditionalProperty",
    "CancelSubscriptionResponse200Merchant",
    "CancelSubscriptionResponse200MetadataType0",
    "CancelSubscriptionResponse200PauseType0",
    "CancelSubscriptionResponse200PauseType0PausedByType0",
    "CancelSubscriptionResponse200PauseType0ReasonCodeType0",
    "CancelSubscriptionResponse200RenewalTermsType0",
    "CancelSubscriptionResponse200RenewalTermsType0DiscountMethodType0",
    "CancelSubscriptionResponse200ShippingType0",
    "CancelSubscriptionResponse200SplitsType0Item",
    "CancelSubscriptionResponse200Status",
    "CancelTransactionBody",
    "CancelTransactionResponse202",
    "CancelTransactionResponse202Status",
    "CaptureTransactionBody",
    "CaptureTransactionResponse202",
    "CaptureTransactionResponse202Status",
    "ConfirmKycDocumentUploadResponse200",
    "ConfirmKycDocumentUploadResponse200Status",
    "CreateAddressBody",
    "CreateAddressBodyMetadata",
    "CreateAddressResponse201",
    "CreateAddressResponse201Links",
    "CreateAddressResponse201LinksAdditionalProperty",
    "CreateAddressResponse201Merchant",
    "CreateAddressResponse201MetadataType0",
    "CreateAddressResponse201OwnerType",
    "CreateCardBody",
    "CreateCardResponse201",
    "CreateCardResponse201Links",
    "CreateCardResponse201LinksAdditionalProperty",
    "CreateCardResponse201Merchant",
    "CreateCheckoutPaymentLinkBody",
    "CreateCheckoutPaymentLinkBodyCustomInputsItem",
    "CreateCheckoutPaymentLinkBodyItemsItem",
    "CreateCheckoutPaymentLinkBodyMetadata",
    "CreateCheckoutPaymentLinkResponse201",
    "CreateCheckoutPaymentLinkResponse201CustomInputsType0Item",
    "CreateCheckoutPaymentLinkResponse201ItemsItem",
    "CreateCheckoutPaymentLinkResponse201MetadataType0",
    "CreateCheckoutSessionBody",
    "CreateCheckoutSessionBodyAddress",
    "CreateCheckoutSessionBodyAmbient",
    "CreateCheckoutSessionBodyClient",
    "CreateCheckoutSessionBodyCookies",
    "CreateCheckoutSessionBodyCouponsItemType1",
    "CreateCheckoutSessionBodyCustomer",
    "CreateCheckoutSessionBodyInstallments",
    "CreateCheckoutSessionBodyItemsItem",
    "CreateCheckoutSessionBodyLineItemsItem",
    "CreateCheckoutSessionBodyMetadata",
    "CreateCheckoutSessionBodyPaymentMethodsItemType1",
    "CreateCheckoutSessionBodyRedirectUrls",
    "CreateCheckoutSessionBodyRedirectUrlsAdditionalPropertyType1",
    "CreateCheckoutSessionBodyShippingDelivery",
    "CreateCheckoutSessionBodyUtm",
    "CreateCheckoutSessionResponse201",
    "CreateCheckoutSessionResponse201AddressType0",
    "CreateCheckoutSessionResponse201CookiesType0",
    "CreateCheckoutSessionResponse201CouponsItem",
    "CreateCheckoutSessionResponse201Currency",
    "CreateCheckoutSessionResponse201CustomerType0",
    "CreateCheckoutSessionResponse201CustomFieldsType0",
    "CreateCheckoutSessionResponse201InstallmentsType0",
    "CreateCheckoutSessionResponse201LineItemsItem",
    "CreateCheckoutSessionResponse201LineItemsItemMetadataType0",
    "CreateCheckoutSessionResponse201MetadataType0",
    "CreateCheckoutSessionResponse201Object",
    "CreateCheckoutSessionResponse201PaymentMethodsItemType1",
    "CreateCheckoutSessionResponse201PaymentSelectionType0",
    "CreateCheckoutSessionResponse201RedirectUrls",
    "CreateCheckoutSessionResponse201Status",
    "CreateCheckoutSessionResponse201Totals",
    "CreateCheckoutSessionResponse201UtmType0",
    "CreateCheckoutTelemetryTokenResponse200",
    "CreateCheckoutTelemetryTokenResponse200Object",
    "CreateCouponBody",
    "CreateCouponBodyScope",
    "CreateCouponBodyType",
    "CreateCouponResponse201",
    "CreateCouponResponse201Scope",
    "CreateCouponResponse201Type",
    "CreateCustomerBody",
    "CreateCustomerBodyDocument",
    "CreateCustomerBodyDocumentType",
    "CreateCustomerBodyGender",
    "CreateCustomerBodyMetadata",
    "CreateCustomerBodyTelephone",
    "CreateCustomerResponse201",
    "CreateCustomerResponse201DocumentType0",
    "CreateCustomerResponse201DocumentType0TypeType0",
    "CreateCustomerResponse201Links",
    "CreateCustomerResponse201LinksAdditionalProperty",
    "CreateCustomerResponse201Merchant",
    "CreateCustomerResponse201MetadataType0",
    "CreateCustomerResponse201TelephoneType0",
    "CreateDebtSettlementResponse200",
    "CreateDebtSettlementResponse200Currency",
    "CreateDebtSettlementResponse200Object",
    "CreateDebtSettlementResponse200PixType0",
    "CreateDebtSettlementResponse200Status",
    "CreateKycDocumentUploadBody",
    "CreateKycDocumentUploadBodyContentType",
    "CreateKycDocumentUploadResponse201",
    "CreateKycDocumentUploadResponse201Status",
    "CreateKycDocumentUploadResponse201Upload",
    "CreateKycDocumentUploadResponse201UploadHeaders",
    "CreateKycDocumentUploadResponse201UploadMethod",
    "CreateMarketplacePlanBody",
    "CreateMarketplacePlanBodyBoleto",
    "CreateMarketplacePlanBodyCardBrandFeesItem",
    "CreateMarketplacePlanBodyCredit",
    "CreateMarketplacePlanBodyCreditInstallmentsItem",
    "CreateMarketplacePlanBodyDebit",
    "CreateMarketplacePlanBodyPix",
    "CreateMarketplacePlanResponse201",
    "CreateMarketplacePlanResponse201Boleto",
    "CreateMarketplacePlanResponse201CardBrandFeesType0Item",
    "CreateMarketplacePlanResponse201Credit",
    "CreateMarketplacePlanResponse201CreditInstallmentsType0Item",
    "CreateMarketplacePlanResponse201Debit",
    "CreateMarketplacePlanResponse201Pix",
    "CreateProductBody",
    "CreateProductBodyFiscalType0",
    "CreateProductBodyFiscalType0Kind",
    "CreateProductBodyType",
    "CreateProductBodyVariantsItem",
    "CreateProductBodyVariantsItemAttributes",
    "CreateProductBodyVariantsItemFiscalType0",
    "CreateProductBodyVariantsItemFiscalType0Kind",
    "CreateProductBodyVariantsItemMetadata",
    "CreateProductBodyVariantsItemPricing",
    "CreateProductBodyVariantsItemPricingBillingFrequency",
    "CreateProductBodyVariantsItemPricingBillingType",
    "CreateProductBodyVariantsItemPricingSchema",
    "CreateProductBodyVariantsItemPricingTiersItem",
    "CreateProductBodyVariantsItemPricingTiersMode",
    "CreateProductBodyVariantsItemPricingTransformQuantity",
    "CreateProductBodyVariantsItemPricingTransformQuantityRound",
    "CreateProductBodyVariantsItemPricingTrialInterval",
    "CreateProductBodyVariantsItemPricingType",
    "CreateProductBodyVariantsItemPricingUsageAggregation",
    "CreateProductBodyVariantsItemPricingUsageType",
    "CreateProductResponse201",
    "CreateProductResponse201FiscalType0",
    "CreateProductResponse201FiscalType0Kind",
    "CreateProductResponse201ImagesType0ItemType1",
    "CreateProductResponse201Type",
    "CreateProductResponse201VariantsItem",
    "CreateProductResponse201VariantsItemAttributesType0",
    "CreateProductResponse201VariantsItemFiscalType0",
    "CreateProductResponse201VariantsItemFiscalType0Kind",
    "CreateProductResponse201VariantsItemImagesType0ItemType1",
    "CreateProductResponse201VariantsItemMetadataType0",
    "CreateProductResponse201VariantsItemPricing",
    "CreateProductResponse201VariantsItemPricingSchema",
    "CreateProductResponse201VariantsItemPricingType",
    "CreateProductVariantBody",
    "CreateProductVariantBodyAttributes",
    "CreateProductVariantBodyFiscalType0",
    "CreateProductVariantBodyFiscalType0Kind",
    "CreateProductVariantBodyMetadata",
    "CreateProductVariantBodyPricing",
    "CreateProductVariantBodyPricingBillingFrequency",
    "CreateProductVariantBodyPricingBillingType",
    "CreateProductVariantBodyPricingSchema",
    "CreateProductVariantBodyPricingTiersItem",
    "CreateProductVariantBodyPricingTiersMode",
    "CreateProductVariantBodyPricingTransformQuantity",
    "CreateProductVariantBodyPricingTransformQuantityRound",
    "CreateProductVariantBodyPricingTrialInterval",
    "CreateProductVariantBodyPricingType",
    "CreateProductVariantBodyPricingUsageAggregation",
    "CreateProductVariantBodyPricingUsageType",
    "CreateProductVariantResponse201",
    "CreateProductVariantResponse201AttributesType0",
    "CreateProductVariantResponse201FiscalType0",
    "CreateProductVariantResponse201FiscalType0Kind",
    "CreateProductVariantResponse201ImagesType0ItemType1",
    "CreateProductVariantResponse201MetadataType0",
    "CreateProductVariantResponse201Pricing",
    "CreateProductVariantResponse201PricingSchema",
    "CreateProductVariantResponse201PricingType",
    "CreateSubAccountBody",
    "CreateSubAccountBodyPlatformFee",
    "CreateSubAccountBodyPlatformFeeType",
    "CreateSubAccountKycLinkResponse201",
    "CreateSubAccountKycLinkResponse201Status",
    "CreateSubAccountResponse201",
    "CreateSubAccountResponse201Environment",
    "CreateSubAccountResponse201PlatformFeeType0",
    "CreateSubAccountResponse201PlatformFeeType0Type",
    "CreateSubscriptionBody",
    "CreateSubscriptionBodyBilling",
    "CreateSubscriptionBodyBillingAddress",
    "CreateSubscriptionBodyBillingFreeTrial",
    "CreateSubscriptionBodyBillingFrequency",
    "CreateSubscriptionBodyCallback",
    "CreateSubscriptionBodyCustomer",
    "CreateSubscriptionBodyCustomerDocument",
    "CreateSubscriptionBodyCustomerDocumentType",
    "CreateSubscriptionBodyCustomerGender",
    "CreateSubscriptionBodyCustomerMetadata",
    "CreateSubscriptionBodyCustomerTelephone",
    "CreateSubscriptionBodyDiscountsItem",
    "CreateSubscriptionBodyGeolocation",
    "CreateSubscriptionBodyItemsItem",
    "CreateSubscriptionBodyItemsItemMetadata",
    "CreateSubscriptionBodyMetadata",
    "CreateSubscriptionBodyPayment",
    "CreateSubscriptionBodyPaymentBillet",
    "CreateSubscriptionBodyPaymentCard",
    "CreateSubscriptionBodyPaymentMethod",
    "CreateSubscriptionBodyPaymentPix",
    "CreateSubscriptionBodyShipping",
    "CreateSubscriptionBodySplitsItem",
    "CreateSubscriptionBodySplitsItemType",
    "CreateSubscriptionResponse201",
    "CreateSubscriptionResponse201Billing",
    "CreateSubscriptionResponse201BillingAddress",
    "CreateSubscriptionResponse201CallbackType0",
    "CreateSubscriptionResponse201CancellationType0",
    "CreateSubscriptionResponse201CancellationType0CanceledByType0",
    "CreateSubscriptionResponse201CancellationType0ReasonCodeType0",
    "CreateSubscriptionResponse201CurrentCycleType0",
    "CreateSubscriptionResponse201Customer",
    "CreateSubscriptionResponse201CustomerDocumentType0",
    "CreateSubscriptionResponse201CustomerMetadataType0",
    "CreateSubscriptionResponse201CustomerTelephoneType0",
    "CreateSubscriptionResponse201DiscountType0",
    "CreateSubscriptionResponse201GeolocationType0",
    "CreateSubscriptionResponse201ItemsItem",
    "CreateSubscriptionResponse201ItemsItemImagesType0ItemType1",
    "CreateSubscriptionResponse201ItemsItemMetadataType0",
    "CreateSubscriptionResponse201Links",
    "CreateSubscriptionResponse201LinksAdditionalProperty",
    "CreateSubscriptionResponse201Merchant",
    "CreateSubscriptionResponse201MetadataType0",
    "CreateSubscriptionResponse201PauseType0",
    "CreateSubscriptionResponse201PauseType0PausedByType0",
    "CreateSubscriptionResponse201PauseType0ReasonCodeType0",
    "CreateSubscriptionResponse201RenewalTermsType0",
    "CreateSubscriptionResponse201RenewalTermsType0DiscountMethodType0",
    "CreateSubscriptionResponse201ShippingType0",
    "CreateSubscriptionResponse201SplitsType0Item",
    "CreateSubscriptionResponse201Status",
    "CreateTransactionBody",
    "CreateTransactionBodyBilling",
    "CreateTransactionBodyBillingAddress",
    "CreateTransactionBodyCallback",
    "CreateTransactionBodyCustomer",
    "CreateTransactionBodyCustomerDocument",
    "CreateTransactionBodyCustomerDocumentType",
    "CreateTransactionBodyCustomerGender",
    "CreateTransactionBodyCustomerMetadata",
    "CreateTransactionBodyCustomerTelephone",
    "CreateTransactionBodyDiscountsItem",
    "CreateTransactionBodyGeolocation",
    "CreateTransactionBodyItemsItem",
    "CreateTransactionBodyItemsItemMetadata",
    "CreateTransactionBodyItemsItemPricing",
    "CreateTransactionBodyMetadata",
    "CreateTransactionBodyPayment",
    "CreateTransactionBodyPaymentBillet",
    "CreateTransactionBodyPaymentBilletBillingInstructions",
    "CreateTransactionBodyPaymentBilletBillingInstructionsDiscountsItem",
    "CreateTransactionBodyPaymentBilletBillingInstructionsDiscountsItemMode",
    "CreateTransactionBodyPaymentBilletBillingInstructionsInterest",
    "CreateTransactionBodyPaymentBilletBillingInstructionsInterestMode",
    "CreateTransactionBodyPaymentBilletBillingInstructionsLateFee",
    "CreateTransactionBodyPaymentBilletBillingInstructionsLateFeeMode",
    "CreateTransactionBodyPaymentCard",
    "CreateTransactionBodyPaymentMethod",
    "CreateTransactionBodyPaymentNupay",
    "CreateTransactionBodyPaymentPix",
    "CreateTransactionBodyPaymentPixBillingInstructions",
    "CreateTransactionBodyPaymentPixBillingInstructionsDiscountsItem",
    "CreateTransactionBodyPaymentPixBillingInstructionsDiscountsItemMode",
    "CreateTransactionBodyPaymentPixBillingInstructionsInterest",
    "CreateTransactionBodyPaymentPixBillingInstructionsInterestMode",
    "CreateTransactionBodyPaymentPixBillingInstructionsLateFee",
    "CreateTransactionBodyPaymentPixBillingInstructionsLateFeeMode",
    "CreateTransactionBodyShipping",
    "CreateTransactionBodySplitsItem",
    "CreateTransactionBodySplitsItemType",
    "CreateTransactionBodyUtm",
    "CreateTransactionResponse201",
    "CreateTransactionResponse201Billing",
    "CreateTransactionResponse201BillingAddress",
    "CreateTransactionResponse201CallbackType0",
    "CreateTransactionResponse201CustomerType0",
    "CreateTransactionResponse201CustomerType0Document",
    "CreateTransactionResponse201CustomerType0Telephone",
    "CreateTransactionResponse201Delivery",
    "CreateTransactionResponse201DeliveryState",
    "CreateTransactionResponse201DiscountType0",
    "CreateTransactionResponse201DisputesType0Item",
    "CreateTransactionResponse201DisputesType0ItemDeadlineType0",
    "CreateTransactionResponse201DisputesType0ItemOutcomeType0",
    "CreateTransactionResponse201ItemsType0Item",
    "CreateTransactionResponse201Links",
    "CreateTransactionResponse201LinksAdditionalProperty",
    "CreateTransactionResponse201Merchant",
    "CreateTransactionResponse201Method",
    "CreateTransactionResponse201Payment",
    "CreateTransactionResponse201PaymentGroupType0",
    "CreateTransactionResponse201PaymentGroupType0Method",
    "CreateTransactionResponse201PaymentGroupType0Status",
    "CreateTransactionResponse201PaymentProvider",
    "CreateTransactionResponse201PaymentRefusedType0",
    "CreateTransactionResponse201PaymentRefusedType0Category",
    "CreateTransactionResponse201PaymentRefusedType0Code",
    "CreateTransactionResponse201PaymentRefusedType0Type",
    "CreateTransactionResponse201PaymentVersion",
    "CreateTransactionResponse201ReceivablesType0Item",
    "CreateTransactionResponse201RefundsType0Item",
    "CreateTransactionResponse201SplitsType0Item",
    "CreateTransactionResponse201Status",
    "CreateTransactionResponse201TimelineItem",
    "CreateTransactionResponse201UtmType0",
    "CreateWalletBody",
    "CreateWalletResponse201",
    "CreateWalletResponse201Links",
    "CreateWalletResponse201LinksAdditionalProperty",
    "CreateWalletResponse201Merchant",
    "CreateWebhookEndpointBody",
    "CreateWebhookEndpointBodyEventsItem",
    "CreateWebhookEndpointBodyMetadata",
    "CreateWebhookEndpointResponse201",
    "CreateWebhookEndpointResponse201CreatedByAppType0",
    "CreateWebhookEndpointResponse201DisabledReasonType0",
    "CreateWebhookEndpointResponse201Links",
    "CreateWebhookEndpointResponse201LinksAdditionalProperty",
    "CreateWebhookEndpointResponse201Merchant",
    "CreateWebhookEndpointResponse201MetadataType0",
    "CreateWithdrawalBody",
    "CreateWithdrawalResponse201",
    "CreateWithdrawalResponse201Links",
    "CreateWithdrawalResponse201LinksAdditionalProperty",
    "CreateWithdrawalResponse201Merchant",
    "CreateWithdrawalResponse201ReceivingBankAccountType0",
    "DeleteAddressResponse200",
    "DeleteAddressResponse200Links",
    "DeleteAddressResponse200LinksAdditionalProperty",
    "DeleteAddressResponse200Merchant",
    "DeleteCardResponse200",
    "DeleteCardResponse200Links",
    "DeleteCardResponse200LinksAdditionalProperty",
    "DeleteCardResponse200Merchant",
    "DeleteCheckoutPaymentLinkResponse200",
    "DeleteCheckoutPaymentLinkResponse200Resource",
    "DeleteCheckoutSessionResponse200",
    "DeleteCheckoutSessionResponse200Resource",
    "DeleteCouponResponse200",
    "DeleteCouponResponse200Resource",
    "DeleteCustomerResponse200",
    "DeleteCustomerResponse200Links",
    "DeleteCustomerResponse200LinksAdditionalProperty",
    "DeleteCustomerResponse200Merchant",
    "DeleteMarketplacePlanResponse200",
    "DeleteProductResponse200",
    "DeleteProductResponse200Resource",
    "DeleteProductVariantResponse200",
    "DeleteProductVariantResponse200Resource",
    "DeleteVariantResponse200",
    "DeleteVariantResponse200Resource",
    "DeleteWalletResponse200",
    "DeleteWalletResponse200Links",
    "DeleteWalletResponse200LinksAdditionalProperty",
    "DeleteWalletResponse200Merchant",
    "DeleteWebhookEndpointResponse200",
    "DeleteWebhookEndpointResponse200Links",
    "DeleteWebhookEndpointResponse200LinksAdditionalProperty",
    "DeleteWebhookEndpointResponse200Merchant",
    "GetAddressResponse200",
    "GetAddressResponse200Links",
    "GetAddressResponse200LinksAdditionalProperty",
    "GetAddressResponse200Merchant",
    "GetAddressResponse200MetadataType0",
    "GetAddressResponse200OwnerType",
    "GetBalanceResponse200",
    "GetBalanceResponse200Merchant",
    "GetCardResponse200",
    "GetCardResponse200Links",
    "GetCardResponse200LinksAdditionalProperty",
    "GetCardResponse200Merchant",
    "GetCheckoutPaymentLinkResponse200",
    "GetCheckoutPaymentLinkResponse200CustomInputsType0Item",
    "GetCheckoutPaymentLinkResponse200ItemsItem",
    "GetCheckoutPaymentLinkResponse200MetadataType0",
    "GetCheckoutSessionBehaviorResponse200",
    "GetCheckoutSessionBehaviorResponse200BehaviorType0",
    "GetCheckoutSessionBehaviorResponse200Engagement",
    "GetCheckoutSessionBehaviorResponse200InsightsType0",
    "GetCheckoutSessionBehaviorResponse200InsightsType0FrictionPointsItem",
    "GetCheckoutSessionBehaviorResponse200InsightsType0FrictionPointsItemSeverity",
    "GetCheckoutSessionBehaviorResponse200InsightsType0RecommendedAction",
    "GetCheckoutSessionBehaviorResponse200InsightsType0Stage",
    "GetCheckoutSessionBehaviorResponse200Object",
    "GetCheckoutSessionResponse200",
    "GetCheckoutSessionResponse200AddressType0",
    "GetCheckoutSessionResponse200CookiesType0",
    "GetCheckoutSessionResponse200CouponsItem",
    "GetCheckoutSessionResponse200Currency",
    "GetCheckoutSessionResponse200CustomerType0",
    "GetCheckoutSessionResponse200CustomFieldAnswersType0Item",
    "GetCheckoutSessionResponse200CustomFieldsType0",
    "GetCheckoutSessionResponse200InstallmentsType0",
    "GetCheckoutSessionResponse200LineItemsItem",
    "GetCheckoutSessionResponse200LineItemsItemMetadataType0",
    "GetCheckoutSessionResponse200MetadataType0",
    "GetCheckoutSessionResponse200Object",
    "GetCheckoutSessionResponse200PaymentMethodsItemType1",
    "GetCheckoutSessionResponse200PaymentSelectionType0",
    "GetCheckoutSessionResponse200RedirectUrls",
    "GetCheckoutSessionResponse200Status",
    "GetCheckoutSessionResponse200Totals",
    "GetCheckoutSessionResponse200UtmType0",
    "GetCompanyFeesResponse200",
    "GetCompanyFeesResponse200PricedByType0",
    "GetCompanyFeesResponse200PricedByType0Platform",
    "GetCompanyFeesResponse200PricedByType0Source",
    "GetCompanyFeesResponse200ReleaseDaysType0",
    "GetCompanyFeesResponse200Withdrawal",
    "GetCompanyFeesResponse200WithdrawalWindow",
    "GetCompanyFeesResponse200WithdrawalWindowClosedBecauseType0",
    "GetCouponResponse200",
    "GetCouponResponse200Scope",
    "GetCouponResponse200Type",
    "GetCustomerResponse200",
    "GetCustomerResponse200AddressesItem",
    "GetCustomerResponse200AddressesItemLinks",
    "GetCustomerResponse200AddressesItemLinksAdditionalProperty",
    "GetCustomerResponse200AddressesItemMerchant",
    "GetCustomerResponse200AddressesItemMetadataType0",
    "GetCustomerResponse200AddressesItemOwnerType",
    "GetCustomerResponse200CardsItem",
    "GetCustomerResponse200CardsItemLinks",
    "GetCustomerResponse200CardsItemLinksAdditionalProperty",
    "GetCustomerResponse200CardsItemMerchant",
    "GetCustomerResponse200DocumentType0",
    "GetCustomerResponse200DocumentType0TypeType0",
    "GetCustomerResponse200Links",
    "GetCustomerResponse200LinksAdditionalProperty",
    "GetCustomerResponse200Merchant",
    "GetCustomerResponse200MetadataType0",
    "GetCustomerResponse200SubscriptionsItem",
    "GetCustomerResponse200SubscriptionsItemBilling",
    "GetCustomerResponse200SubscriptionsItemBillingAddress",
    "GetCustomerResponse200SubscriptionsItemCallbackType0",
    "GetCustomerResponse200SubscriptionsItemCancellationType0",
    "GetCustomerResponse200SubscriptionsItemCancellationType0CanceledByType0",
    "GetCustomerResponse200SubscriptionsItemCancellationType0ReasonCodeType0",
    "GetCustomerResponse200SubscriptionsItemCurrentCycleType0",
    "GetCustomerResponse200SubscriptionsItemCustomer",
    "GetCustomerResponse200SubscriptionsItemCustomerDocumentType0",
    "GetCustomerResponse200SubscriptionsItemCustomerMetadataType0",
    "GetCustomerResponse200SubscriptionsItemCustomerTelephoneType0",
    "GetCustomerResponse200SubscriptionsItemDiscountType0",
    "GetCustomerResponse200SubscriptionsItemGeolocationType0",
    "GetCustomerResponse200SubscriptionsItemItemsItem",
    "GetCustomerResponse200SubscriptionsItemItemsItemImagesType0ItemType1",
    "GetCustomerResponse200SubscriptionsItemItemsItemMetadataType0",
    "GetCustomerResponse200SubscriptionsItemLinks",
    "GetCustomerResponse200SubscriptionsItemLinksAdditionalProperty",
    "GetCustomerResponse200SubscriptionsItemMerchant",
    "GetCustomerResponse200SubscriptionsItemMetadataType0",
    "GetCustomerResponse200SubscriptionsItemPauseType0",
    "GetCustomerResponse200SubscriptionsItemPauseType0PausedByType0",
    "GetCustomerResponse200SubscriptionsItemPauseType0ReasonCodeType0",
    "GetCustomerResponse200SubscriptionsItemRenewalTermsType0",
    "GetCustomerResponse200SubscriptionsItemRenewalTermsType0DiscountMethodType0",
    "GetCustomerResponse200SubscriptionsItemShippingType0",
    "GetCustomerResponse200SubscriptionsItemSplitsType0Item",
    "GetCustomerResponse200SubscriptionsItemStatus",
    "GetCustomerResponse200TelephoneType0",
    "GetCustomerResponse200TransactionsItem",
    "GetCustomerResponse200TransactionsItemCustomerType0",
    "GetCustomerResponse200TransactionsItemDeliveryType0",
    "GetCustomerResponse200TransactionsItemDeliveryType0State",
    "GetCustomerResponse200TransactionsItemItemsSummaryType0",
    "GetDisputeResponse200",
    "GetDisputeResponse200Deadline",
    "GetDisputeResponse200Evidence",
    "GetDisputeResponse200OutcomeType0",
    "GetDisputeResponse200ReasonCategory",
    "GetDisputeResponse200Status",
    "GetKycDocumentRequirementsResponse200",
    "GetKycDocumentRequirementsResponse200CaptureQuality",
    "GetKycDocumentRequirementsResponse200DocumentTypeType0",
    "GetKycDocumentRequirementsResponse200RequirementsItem",
    "GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItem",
    "GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemDocumentsItem",
    "GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemDocumentsItemFile",
    "GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemDocumentsItemSide",
    "GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemDocumentsItemStatus",
    "GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemStatus",
    "GetKycDocumentRequirementsResponse200RequirementsItemStatus",
    "GetKycDocumentRequirementsResponse200RequirementsItemSubject",
    "GetKycDocumentRequirementsResponse200UnclassifiedItem",
    "GetKycDocumentRequirementsResponse200UnclassifiedItemStatus",
    "GetKycDocumentTypesResponse200",
    "GetKycDocumentTypesResponse200AcceptedItem",
    "GetKycDocumentTypesResponse200AllowedItem",
    "GetKycDocumentTypesResponse200InviteUnlockableItem",
    "GetKycDocumentTypesResponse200RedeemedInviteType0",
    "GetKycDocumentTypesResponse200RedeemedInviteType0DocumentType",
    "GetKycDocumentTypesResponse200RedeemedInviteType0UnlocksItem",
    "GetMarketplacePlanResponse200",
    "GetMarketplacePlanResponse200Boleto",
    "GetMarketplacePlanResponse200CardBrandFeesType0Item",
    "GetMarketplacePlanResponse200Credit",
    "GetMarketplacePlanResponse200CreditInstallmentsType0Item",
    "GetMarketplacePlanResponse200Debit",
    "GetMarketplacePlanResponse200Pix",
    "GetMarketplaceStatusResponse200",
    "GetMarketplaceStatusResponse200ApprovalStatusType0",
    "GetProductResponse200",
    "GetProductResponse200FiscalType0",
    "GetProductResponse200FiscalType0Kind",
    "GetProductResponse200ImagesType0ItemType1",
    "GetProductResponse200Type",
    "GetProductResponse200VariantsItem",
    "GetProductResponse200VariantsItemAttributesType0",
    "GetProductResponse200VariantsItemFiscalType0",
    "GetProductResponse200VariantsItemFiscalType0Kind",
    "GetProductResponse200VariantsItemImagesType0ItemType1",
    "GetProductResponse200VariantsItemMetadataType0",
    "GetProductResponse200VariantsItemPricing",
    "GetProductResponse200VariantsItemPricingSchema",
    "GetProductResponse200VariantsItemPricingType",
    "GetProductVariantResponse200",
    "GetProductVariantResponse200AttributesType0",
    "GetProductVariantResponse200FiscalType0",
    "GetProductVariantResponse200FiscalType0Kind",
    "GetProductVariantResponse200ImagesType0ItemType1",
    "GetProductVariantResponse200MetadataType0",
    "GetProductVariantResponse200Pricing",
    "GetProductVariantResponse200PricingSchema",
    "GetProductVariantResponse200PricingType",
    "GetPublicPricingResponse200",
    "GetPublicPricingResponse200Currency",
    "GetPublicPricingResponse200FeesType0",
    "GetPublicPricingResponse200FeesType0Withdrawal",
    "GetPublicPricingResponse200InstallmentInterest",
    "GetPublicPricingResponse200Object",
    "GetPublicPricingResponse200ProductsItem",
    "GetPublicPricingResponse200ProductsItemKind",
    "GetPublicPricingResponse200ProductsItemPlansItem",
    "GetPublicPricingResponse200ProductsItemPlansItemFeatures",
    "GetPublicPricingResponse200ProductsItemPlansItemInterval",
    "GetPublicPricingResponse200ProductsItemPlansItemItemsItem",
    "GetPublicPricingResponse200ProductsItemPlansItemItemsItemMetersItem",
    "GetPublicPricingResponse200ProductsItemPlansItemItemsItemMetersItemOveragePolicy",
    "GetPublicPricingResponse200ProductsItemPlansItemItemsItemMetersItemUnit",
    "GetPublicPricingResponse200ProductsItemPlansItemItemsItemPlan",
    "GetPublicPricingResponse200ProductsItemPlansItemItemsItemProduct",
    "GetPublicPricingResponse200ProductsItemPlansItemItemsItemProductKind",
    "GetPublicPricingResponse200ProductsItemPlansItemMetersItem",
    "GetPublicPricingResponse200ProductsItemPlansItemMetersItemOveragePolicy",
    "GetPublicPricingResponse200ProductsItemPlansItemMetersItemUnit",
    "GetPublicPricingResponse200Usage",
    "GetPublicPricingResponse200UsageDomains",
    "GetPublicPricingResponse200UsageSmartops",
    "GetPublicPricingResponse200UsageSmartopsWhatsapp",
    "GetReceivableResponse200",
    "GetReceivableResponse200Links",
    "GetReceivableResponse200LinksAdditionalProperty",
    "GetReceivableResponse200Merchant",
    "GetSubAccountClosureRequestResponse200",
    "GetSubAccountClosureRequestResponse200BlockersItem",
    "GetSubAccountClosureRequestResponse200Status",
    "GetSubAccountKycLinkResponse200",
    "GetSubAccountOnboardingResponse200",
    "GetSubAccountOnboardingResponse200Documents",
    "GetSubAccountOnboardingResponse200DocumentsDocumentTypeType0",
    "GetSubAccountOnboardingResponse200DocumentsRequirementsItem",
    "GetSubAccountOnboardingResponse200DocumentsRequirementsItemAlternativesItem",
    "GetSubAccountOnboardingResponse200DocumentsRequirementsItemAlternativesItemDocumentsItem",
    "GetSubAccountOnboardingResponse200DocumentsRequirementsItemSubject",
    "GetSubAccountOnboardingResponse200LastStatusChangeType0",
    "GetSubAccountOnboardingResponse200LastStatusChangeType0By",
    "GetSubAccountOnboardingResponse200Onboarding",
    "GetSubAccountResponse200",
    "GetSubAccountResponse200Environment",
    "GetSubAccountResponse200PlatformFeeType0",
    "GetSubAccountResponse200PlatformFeeType0Type",
    "GetSubscriptionCycleResponse200",
    "GetSubscriptionCycleResponse200FailureType0",
    "GetSubscriptionCycleResponse200FailureType0Stage",
    "GetSubscriptionCycleResponse200Links",
    "GetSubscriptionCycleResponse200LinksAdditionalProperty",
    "GetSubscriptionCycleResponse200Merchant",
    "GetSubscriptionCycleUsageResponse200",
    "GetSubscriptionCycleUsageResponse200AggregatedByItemItem",
    "GetSubscriptionItemResponse200",
    "GetSubscriptionItemResponse200ImagesType0ItemType1",
    "GetSubscriptionItemResponse200Links",
    "GetSubscriptionItemResponse200LinksAdditionalProperty",
    "GetSubscriptionItemResponse200Merchant",
    "GetSubscriptionItemResponse200MetadataType0",
    "GetSubscriptionResponse200",
    "GetSubscriptionResponse200Billing",
    "GetSubscriptionResponse200BillingAddress",
    "GetSubscriptionResponse200CallbackType0",
    "GetSubscriptionResponse200CancellationType0",
    "GetSubscriptionResponse200CancellationType0CanceledByType0",
    "GetSubscriptionResponse200CancellationType0ReasonCodeType0",
    "GetSubscriptionResponse200CurrentCycleType0",
    "GetSubscriptionResponse200Customer",
    "GetSubscriptionResponse200CustomerDocumentType0",
    "GetSubscriptionResponse200CustomerMetadataType0",
    "GetSubscriptionResponse200CustomerTelephoneType0",
    "GetSubscriptionResponse200DiscountType0",
    "GetSubscriptionResponse200GeolocationType0",
    "GetSubscriptionResponse200ItemsItem",
    "GetSubscriptionResponse200ItemsItemImagesType0ItemType1",
    "GetSubscriptionResponse200ItemsItemMetadataType0",
    "GetSubscriptionResponse200Links",
    "GetSubscriptionResponse200LinksAdditionalProperty",
    "GetSubscriptionResponse200Merchant",
    "GetSubscriptionResponse200MetadataType0",
    "GetSubscriptionResponse200PauseType0",
    "GetSubscriptionResponse200PauseType0PausedByType0",
    "GetSubscriptionResponse200PauseType0ReasonCodeType0",
    "GetSubscriptionResponse200RenewalTermsType0",
    "GetSubscriptionResponse200RenewalTermsType0DiscountMethodType0",
    "GetSubscriptionResponse200ShippingType0",
    "GetSubscriptionResponse200SplitsType0Item",
    "GetSubscriptionResponse200Status",
    "GetSubscriptionSplitResponse200",
    "GetSubscriptionSplitResponse200Links",
    "GetSubscriptionSplitResponse200LinksAdditionalProperty",
    "GetSubscriptionSplitResponse200Merchant",
    "GetTokenizationConfigResponse200",
    "GetTokenizationConfigResponse200Elements",
    "GetTokenizationConfigResponse200Environment",
    "GetTokenizationConfigResponse200Tokenization",
    "GetTokenizationConfigResponse200TokenizationFields",
    "GetTokenizationConfigResponse200TokenizationHeaders",
    "GetTokenizationConfigResponse200TokenizationMethod",
    "GetTransactionResponse200",
    "GetTransactionResponse200Billing",
    "GetTransactionResponse200BillingAddress",
    "GetTransactionResponse200CallbackType0",
    "GetTransactionResponse200CustomerType0",
    "GetTransactionResponse200CustomerType0Document",
    "GetTransactionResponse200CustomerType0Telephone",
    "GetTransactionResponse200Delivery",
    "GetTransactionResponse200DeliveryState",
    "GetTransactionResponse200DiscountType0",
    "GetTransactionResponse200DisputesType0Item",
    "GetTransactionResponse200DisputesType0ItemDeadlineType0",
    "GetTransactionResponse200DisputesType0ItemOutcomeType0",
    "GetTransactionResponse200ItemsType0Item",
    "GetTransactionResponse200Links",
    "GetTransactionResponse200LinksAdditionalProperty",
    "GetTransactionResponse200Merchant",
    "GetTransactionResponse200Method",
    "GetTransactionResponse200Payment",
    "GetTransactionResponse200PaymentGroupType0",
    "GetTransactionResponse200PaymentGroupType0Method",
    "GetTransactionResponse200PaymentGroupType0Status",
    "GetTransactionResponse200PaymentProvider",
    "GetTransactionResponse200PaymentRefusedType0",
    "GetTransactionResponse200PaymentRefusedType0Category",
    "GetTransactionResponse200PaymentRefusedType0Code",
    "GetTransactionResponse200PaymentRefusedType0Type",
    "GetTransactionResponse200PaymentVersion",
    "GetTransactionResponse200ReceivablesType0Item",
    "GetTransactionResponse200RefundsType0Item",
    "GetTransactionResponse200SplitsType0Item",
    "GetTransactionResponse200Status",
    "GetTransactionResponse200TimelineItem",
    "GetTransactionResponse200UtmType0",
    "GetVariantResponse200",
    "GetVariantResponse200AttributesType0",
    "GetVariantResponse200FiscalType0",
    "GetVariantResponse200FiscalType0Kind",
    "GetVariantResponse200ImagesType0ItemType1",
    "GetVariantResponse200MetadataType0",
    "GetVariantResponse200Pricing",
    "GetVariantResponse200PricingSchema",
    "GetVariantResponse200PricingType",
    "GetWalletResponse200",
    "GetWalletResponse200Links",
    "GetWalletResponse200LinksAdditionalProperty",
    "GetWalletResponse200Merchant",
    "GetWebhookEndpointResponse200",
    "GetWebhookEndpointResponse200CreatedByAppType0",
    "GetWebhookEndpointResponse200DisabledReasonType0",
    "GetWebhookEndpointResponse200Links",
    "GetWebhookEndpointResponse200LinksAdditionalProperty",
    "GetWebhookEndpointResponse200Merchant",
    "GetWebhookEndpointResponse200MetadataType0",
    "GetWebhookEventResponse200",
    "GetWebhookEventResponse200DispatchesItem",
    "GetWebhookEventResponse200DispatchesItemStatus",
    "GetWebhookEventResponse200Links",
    "GetWebhookEventResponse200LinksAdditionalProperty",
    "GetWebhookEventResponse200Merchant",
    "GetWithdrawalResponse200",
    "GetWithdrawalResponse200Links",
    "GetWithdrawalResponse200LinksAdditionalProperty",
    "GetWithdrawalResponse200Merchant",
    "GetWithdrawalResponse200ReceivingBankAccountType0",
    "GrantSplitConsentBody",
    "GrantSplitConsentResponse201",
    "GrantSplitConsentResponse201Links",
    "GrantSplitConsentResponse201LinksAdditionalProperty",
    "GrantSplitConsentResponse201Payer",
    "GrantSplitConsentResponse201Recipient",
    "GrantSplitConsentResponse201RevokedByType0",
    "GrantSplitConsentResponse201Status",
    "ListAddressesResponse200",
    "ListAddressesResponse200DataItem",
    "ListAddressesResponse200DataItemLinks",
    "ListAddressesResponse200DataItemLinksAdditionalProperty",
    "ListAddressesResponse200DataItemMerchant",
    "ListAddressesResponse200DataItemMetadataType0",
    "ListAddressesResponse200DataItemOwnerType",
    "ListAddressesResponse200Links",
    "ListAddressesResponse200LinksAdditionalProperty",
    "ListAddressesResponse200Merchant",
    "ListAddressesResponse200Page",
    "ListAddressesResponse200PageOffset",
    "ListAddressesSort",
    "ListAllVariantsResponse200Item",
    "ListAllVariantsResponse200ItemAttributesType0",
    "ListAllVariantsResponse200ItemFiscalType0",
    "ListAllVariantsResponse200ItemFiscalType0Kind",
    "ListAllVariantsResponse200ItemImagesType0ItemType1",
    "ListAllVariantsResponse200ItemMetadataType0",
    "ListAllVariantsResponse200ItemPricing",
    "ListAllVariantsResponse200ItemPricingSchema",
    "ListAllVariantsResponse200ItemPricingType",
    "ListAllVariantsSort",
    "ListBalanceHistoryBucket",
    "ListBalanceHistoryDirection",
    "ListBalanceHistoryResponse200",
    "ListBalanceHistoryResponse200DataItem",
    "ListBalanceHistoryResponse200DataItemDirectionType0",
    "ListBalanceHistoryResponse200DataItemNewBalance",
    "ListBalanceHistoryResponse200DataItemOldBalance",
    "ListBalanceHistoryResponse200DataItemSourceType0",
    "ListBalanceHistoryResponse200DataItemSourceType0Object",
    "ListBalanceHistoryResponse200Links",
    "ListBalanceHistoryResponse200LinksAdditionalProperty",
    "ListBalanceHistoryResponse200Merchant",
    "ListBalanceHistoryResponse200Page",
    "ListBalanceHistoryResponse200PageOffset",
    "ListCardsResponse200",
    "ListCardsResponse200DataItem",
    "ListCardsResponse200DataItemLinks",
    "ListCardsResponse200DataItemLinksAdditionalProperty",
    "ListCardsResponse200DataItemMerchant",
    "ListCardsResponse200Links",
    "ListCardsResponse200LinksAdditionalProperty",
    "ListCardsResponse200Merchant",
    "ListCardsResponse200Page",
    "ListCardsResponse200PageOffset",
    "ListCardsSort",
    "ListCheckoutPaymentLinksResponse200",
    "ListCheckoutPaymentLinksResponse200DataItem",
    "ListCheckoutPaymentLinksResponse200DataItemCustomInputsType0Item",
    "ListCheckoutPaymentLinksResponse200DataItemItemsItem",
    "ListCheckoutPaymentLinksResponse200DataItemMetadataType0",
    "ListCheckoutPaymentLinksResponse200Page",
    "ListCheckoutPaymentLinksResponse200PageOffset",
    "ListCheckoutPaymentLinksStatus",
    "ListCheckoutPaymentLinksTemplateIdType1",
    "ListCheckoutSessionEventsResponse200",
    "ListCheckoutSessionEventsResponse200DataItem",
    "ListCheckoutSessionEventsResponse200DataItemPayloadType0",
    "ListCheckoutSessionEventsResponse200Object",
    "ListCheckoutSessionsResponse200",
    "ListCheckoutSessionsResponse200DataItem",
    "ListCheckoutSessionsResponse200DataItemObject",
    "ListCheckoutSessionsResponse200DataItemStatus",
    "ListCheckoutSessionsResponse200Page",
    "ListCheckoutSessionsResponse200PageOffset",
    "ListCheckoutSessionsStatus",
    "ListCouponsDir",
    "ListCouponsResponse200",
    "ListCouponsResponse200DataItem",
    "ListCouponsResponse200DataItemScope",
    "ListCouponsResponse200DataItemType",
    "ListCouponsResponse200Page",
    "ListCouponsResponse200PageOffset",
    "ListCouponsStatus",
    "ListCouponsType",
    "ListCustomersResponse200",
    "ListCustomersResponse200DataItem",
    "ListCustomersResponse200DataItemDocumentType0",
    "ListCustomersResponse200DataItemDocumentType0TypeType0",
    "ListCustomersResponse200DataItemLinks",
    "ListCustomersResponse200DataItemLinksAdditionalProperty",
    "ListCustomersResponse200DataItemMerchant",
    "ListCustomersResponse200DataItemMetadataType0",
    "ListCustomersResponse200DataItemTelephoneType0",
    "ListCustomersResponse200Links",
    "ListCustomersResponse200LinksAdditionalProperty",
    "ListCustomersResponse200Merchant",
    "ListCustomersResponse200Page",
    "ListCustomersResponse200PageOffset",
    "ListDebtSettlementsResponse200",
    "ListDebtSettlementsResponse200DataItem",
    "ListDebtSettlementsResponse200DataItemCurrency",
    "ListDebtSettlementsResponse200DataItemObject",
    "ListDebtSettlementsResponse200DataItemPixType0",
    "ListDebtSettlementsResponse200DataItemStatus",
    "ListDebtSettlementsResponse200Links",
    "ListDebtSettlementsResponse200LinksAdditionalProperty",
    "ListDebtSettlementsResponse200Merchant",
    "ListDebtSettlementsResponse200Page",
    "ListDebtSettlementsResponse200PageOffset",
    "ListDisputesOutcome",
    "ListDisputesResponse200",
    "ListDisputesResponse200DataItem",
    "ListDisputesResponse200DataItemDeadline",
    "ListDisputesResponse200DataItemEvidence",
    "ListDisputesResponse200DataItemOutcomeType0",
    "ListDisputesResponse200DataItemReasonCategory",
    "ListDisputesResponse200DataItemStatus",
    "ListDisputesResponse200Links",
    "ListDisputesResponse200LinksAdditionalProperty",
    "ListDisputesResponse200Merchant",
    "ListDisputesResponse200Page",
    "ListDisputesResponse200PageOffset",
    "ListDisputesStatus",
    "ListMarketplacePlansResponse200",
    "ListMarketplacePlansResponse200DataItem",
    "ListMarketplacePlansResponse200DataItemBoleto",
    "ListMarketplacePlansResponse200DataItemCardBrandFeesType0Item",
    "ListMarketplacePlansResponse200DataItemCredit",
    "ListMarketplacePlansResponse200DataItemCreditInstallmentsType0Item",
    "ListMarketplacePlansResponse200DataItemDebit",
    "ListMarketplacePlansResponse200DataItemPix",
    "ListProductsResponse200",
    "ListProductsResponse200DataItem",
    "ListProductsResponse200DataItemFiscalType0",
    "ListProductsResponse200DataItemFiscalType0Kind",
    "ListProductsResponse200DataItemImagesType0ItemType1",
    "ListProductsResponse200DataItemType",
    "ListProductsResponse200DataItemVariantsItem",
    "ListProductsResponse200DataItemVariantsItemAttributesType0",
    "ListProductsResponse200DataItemVariantsItemFiscalType0",
    "ListProductsResponse200DataItemVariantsItemFiscalType0Kind",
    "ListProductsResponse200DataItemVariantsItemImagesType0ItemType1",
    "ListProductsResponse200DataItemVariantsItemMetadataType0",
    "ListProductsResponse200DataItemVariantsItemPricing",
    "ListProductsResponse200DataItemVariantsItemPricingSchema",
    "ListProductsResponse200DataItemVariantsItemPricingType",
    "ListProductsResponse200Page",
    "ListProductsResponse200PageOffset",
    "ListProductVariantsResponse200",
    "ListProductVariantsResponse200DataItem",
    "ListProductVariantsResponse200DataItemAttributesType0",
    "ListProductVariantsResponse200DataItemFiscalType0",
    "ListProductVariantsResponse200DataItemFiscalType0Kind",
    "ListProductVariantsResponse200DataItemImagesType0ItemType1",
    "ListProductVariantsResponse200DataItemMetadataType0",
    "ListProductVariantsResponse200DataItemPricing",
    "ListProductVariantsResponse200DataItemPricingSchema",
    "ListProductVariantsResponse200DataItemPricingType",
    "ListProductVariantsResponse200Page",
    "ListProductVariantsResponse200PageOffset",
    "ListReceivablesOrderBy",
    "ListReceivablesReleased",
    "ListReceivablesResponse200",
    "ListReceivablesResponse200DataItem",
    "ListReceivablesResponse200DataItemLinks",
    "ListReceivablesResponse200DataItemLinksAdditionalProperty",
    "ListReceivablesResponse200DataItemMerchant",
    "ListReceivablesResponse200Links",
    "ListReceivablesResponse200LinksAdditionalProperty",
    "ListReceivablesResponse200Merchant",
    "ListReceivablesResponse200Page",
    "ListReceivablesResponse200PageOffset",
    "ListSplitConsentsResponse200",
    "ListSplitConsentsResponse200DataItem",
    "ListSplitConsentsResponse200DataItemLinks",
    "ListSplitConsentsResponse200DataItemLinksAdditionalProperty",
    "ListSplitConsentsResponse200DataItemPayer",
    "ListSplitConsentsResponse200DataItemRecipient",
    "ListSplitConsentsResponse200DataItemRevokedByType0",
    "ListSplitConsentsResponse200DataItemStatus",
    "ListSplitConsentsResponse200Links",
    "ListSplitConsentsResponse200LinksAdditionalProperty",
    "ListSplitConsentsResponse200Merchant",
    "ListSplitConsentsResponse200Page",
    "ListSplitConsentsResponse200PageOffset",
    "ListSplitConsentsSide",
    "ListSplitConsentsStatus",
    "ListSubAccountsPlanIdType1",
    "ListSubAccountsResponse200",
    "ListSubAccountsResponse200DataItem",
    "ListSubAccountsResponse200DataItemEnvironment",
    "ListSubAccountsResponse200DataItemPlatformFeeType0",
    "ListSubAccountsResponse200DataItemPlatformFeeType0Type",
    "ListSubAccountsResponse200Page",
    "ListSubAccountsResponse200PageOffset",
    "ListSubscriptionCyclesResponse200",
    "ListSubscriptionCyclesResponse200DataItem",
    "ListSubscriptionCyclesResponse200DataItemFailureType0",
    "ListSubscriptionCyclesResponse200DataItemFailureType0Stage",
    "ListSubscriptionCyclesResponse200DataItemLinks",
    "ListSubscriptionCyclesResponse200DataItemLinksAdditionalProperty",
    "ListSubscriptionCyclesResponse200DataItemMerchant",
    "ListSubscriptionCyclesResponse200Links",
    "ListSubscriptionCyclesResponse200LinksAdditionalProperty",
    "ListSubscriptionCyclesResponse200Merchant",
    "ListSubscriptionCyclesResponse200Page",
    "ListSubscriptionCyclesResponse200PageOffset",
    "ListSubscriptionCyclesStatus",
    "ListSubscriptionItemsResponse200",
    "ListSubscriptionItemsResponse200DataItem",
    "ListSubscriptionItemsResponse200DataItemImagesType0ItemType1",
    "ListSubscriptionItemsResponse200DataItemLinks",
    "ListSubscriptionItemsResponse200DataItemLinksAdditionalProperty",
    "ListSubscriptionItemsResponse200DataItemMerchant",
    "ListSubscriptionItemsResponse200DataItemMetadataType0",
    "ListSubscriptionItemsResponse200Links",
    "ListSubscriptionItemsResponse200LinksAdditionalProperty",
    "ListSubscriptionItemsResponse200Merchant",
    "ListSubscriptionItemsResponse200Page",
    "ListSubscriptionItemsResponse200PageOffset",
    "ListSubscriptionsMethod",
    "ListSubscriptionSplitsResponse200",
    "ListSubscriptionSplitsResponse200DataItem",
    "ListSubscriptionSplitsResponse200DataItemLinks",
    "ListSubscriptionSplitsResponse200DataItemLinksAdditionalProperty",
    "ListSubscriptionSplitsResponse200DataItemMerchant",
    "ListSubscriptionSplitsResponse200Links",
    "ListSubscriptionSplitsResponse200LinksAdditionalProperty",
    "ListSubscriptionSplitsResponse200Merchant",
    "ListSubscriptionSplitsResponse200Page",
    "ListSubscriptionSplitsResponse200PageOffset",
    "ListSubscriptionsResponse200",
    "ListSubscriptionsResponse200DataItem",
    "ListSubscriptionsResponse200DataItemBilling",
    "ListSubscriptionsResponse200DataItemBillingAddress",
    "ListSubscriptionsResponse200DataItemCallbackType0",
    "ListSubscriptionsResponse200DataItemCancellationType0",
    "ListSubscriptionsResponse200DataItemCancellationType0CanceledByType0",
    "ListSubscriptionsResponse200DataItemCancellationType0ReasonCodeType0",
    "ListSubscriptionsResponse200DataItemCurrentCycleType0",
    "ListSubscriptionsResponse200DataItemCustomer",
    "ListSubscriptionsResponse200DataItemCustomerDocumentType0",
    "ListSubscriptionsResponse200DataItemCustomerMetadataType0",
    "ListSubscriptionsResponse200DataItemCustomerTelephoneType0",
    "ListSubscriptionsResponse200DataItemDiscountType0",
    "ListSubscriptionsResponse200DataItemGeolocationType0",
    "ListSubscriptionsResponse200DataItemItemsItem",
    "ListSubscriptionsResponse200DataItemItemsItemImagesType0ItemType1",
    "ListSubscriptionsResponse200DataItemItemsItemMetadataType0",
    "ListSubscriptionsResponse200DataItemLinks",
    "ListSubscriptionsResponse200DataItemLinksAdditionalProperty",
    "ListSubscriptionsResponse200DataItemMerchant",
    "ListSubscriptionsResponse200DataItemMetadataType0",
    "ListSubscriptionsResponse200DataItemPauseType0",
    "ListSubscriptionsResponse200DataItemPauseType0PausedByType0",
    "ListSubscriptionsResponse200DataItemPauseType0ReasonCodeType0",
    "ListSubscriptionsResponse200DataItemRenewalTermsType0",
    "ListSubscriptionsResponse200DataItemRenewalTermsType0DiscountMethodType0",
    "ListSubscriptionsResponse200DataItemShippingType0",
    "ListSubscriptionsResponse200DataItemSplitsType0Item",
    "ListSubscriptionsResponse200DataItemStatus",
    "ListSubscriptionsResponse200Links",
    "ListSubscriptionsResponse200LinksAdditionalProperty",
    "ListSubscriptionsResponse200Merchant",
    "ListSubscriptionsResponse200Page",
    "ListSubscriptionsResponse200PageOffset",
    "ListSubscriptionsStatus",
    "ListSubscriptionThresholdsResponse200",
    "ListSubscriptionThresholdsResponse200DataItem",
    "ListSubscriptionThresholdsResponse200DataItemKind",
    "ListSubscriptionThresholdsResponse200Links",
    "ListSubscriptionThresholdsResponse200LinksAdditionalProperty",
    "ListSubscriptionThresholdsResponse200Merchant",
    "ListSubscriptionThresholdsResponse200Page",
    "ListSubscriptionThresholdsResponse200PageOffset",
    "ListSubscriptionUsageResponse200",
    "ListSubscriptionUsageResponse200DataItem",
    "ListSubscriptionUsageResponse200Links",
    "ListSubscriptionUsageResponse200LinksAdditionalProperty",
    "ListSubscriptionUsageResponse200Merchant",
    "ListSubscriptionUsageResponse200Page",
    "ListSubscriptionUsageResponse200PageOffset",
    "ListTransactionRefundsResponse200",
    "ListTransactionRefundsResponse200RefundsItem",
    "ListTransactionRefundsResponse200RefundsItemStatus",
    "ListTransactionsMethod",
    "ListTransactionsResponse200",
    "ListTransactionsResponse200DataItem",
    "ListTransactionsResponse200DataItemCustomerType0",
    "ListTransactionsResponse200DataItemDeliveryType0",
    "ListTransactionsResponse200DataItemDeliveryType0State",
    "ListTransactionsResponse200DataItemItemsSummaryType0",
    "ListTransactionsResponse200Links",
    "ListTransactionsResponse200LinksAdditionalProperty",
    "ListTransactionsResponse200Merchant",
    "ListTransactionsResponse200Page",
    "ListTransactionsResponse200PageOffset",
    "ListTransactionsStatus",
    "ListWalletsResponse200",
    "ListWalletsResponse200DataItem",
    "ListWalletsResponse200DataItemLinks",
    "ListWalletsResponse200DataItemLinksAdditionalProperty",
    "ListWalletsResponse200DataItemMerchant",
    "ListWalletsResponse200Links",
    "ListWalletsResponse200LinksAdditionalProperty",
    "ListWalletsResponse200Merchant",
    "ListWalletsResponse200Page",
    "ListWalletsResponse200PageOffset",
    "ListWebhookDispatchesResponse200",
    "ListWebhookDispatchesResponse200DataItem",
    "ListWebhookDispatchesResponse200DataItemStatus",
    "ListWebhookDispatchesResponse200Links",
    "ListWebhookDispatchesResponse200LinksAdditionalProperty",
    "ListWebhookDispatchesResponse200Merchant",
    "ListWebhookDispatchesResponse200Page",
    "ListWebhookDispatchesResponse200PageOffset",
    "ListWebhookDispatchesStatus",
    "ListWebhookEndpointsResponse200",
    "ListWebhookEndpointsResponse200DataItem",
    "ListWebhookEndpointsResponse200DataItemCreatedByAppType0",
    "ListWebhookEndpointsResponse200DataItemDisabledReasonType0",
    "ListWebhookEndpointsResponse200DataItemLinks",
    "ListWebhookEndpointsResponse200DataItemLinksAdditionalProperty",
    "ListWebhookEndpointsResponse200DataItemMerchant",
    "ListWebhookEndpointsResponse200DataItemMetadataType0",
    "ListWebhookEndpointsResponse200Links",
    "ListWebhookEndpointsResponse200LinksAdditionalProperty",
    "ListWebhookEndpointsResponse200Merchant",
    "ListWebhookEndpointsResponse200Page",
    "ListWebhookEndpointsResponse200PageOffset",
    "ListWebhookEventsResponse200",
    "ListWebhookEventsResponse200DataItem",
    "ListWebhookEventsResponse200DataItemDispatchesItem",
    "ListWebhookEventsResponse200DataItemDispatchesItemStatus",
    "ListWebhookEventsResponse200DataItemLinks",
    "ListWebhookEventsResponse200DataItemLinksAdditionalProperty",
    "ListWebhookEventsResponse200DataItemMerchant",
    "ListWebhookEventsResponse200Links",
    "ListWebhookEventsResponse200LinksAdditionalProperty",
    "ListWebhookEventsResponse200Merchant",
    "ListWebhookEventsResponse200Page",
    "ListWebhookEventsResponse200PageOffset",
    "ListWebhookEventsStatus",
    "ListWebhookEventsType",
    "ListWithdrawalsResponse200",
    "ListWithdrawalsResponse200DataItem",
    "ListWithdrawalsResponse200DataItemLinks",
    "ListWithdrawalsResponse200DataItemLinksAdditionalProperty",
    "ListWithdrawalsResponse200DataItemMerchant",
    "ListWithdrawalsResponse200DataItemReceivingBankAccountType0",
    "ListWithdrawalsResponse200Links",
    "ListWithdrawalsResponse200LinksAdditionalProperty",
    "ListWithdrawalsResponse200Merchant",
    "ListWithdrawalsResponse200Page",
    "ListWithdrawalsResponse200PageOffset",
    "PatchCouponBody",
    "PatchCouponBodyScope",
    "PatchCouponBodyType",
    "PatchCouponResponse200",
    "PatchCouponResponse200Scope",
    "PatchCouponResponse200Type",
    "PauseSubscriptionResponse200",
    "PauseSubscriptionResponse200Billing",
    "PauseSubscriptionResponse200BillingAddress",
    "PauseSubscriptionResponse200CallbackType0",
    "PauseSubscriptionResponse200CancellationType0",
    "PauseSubscriptionResponse200CancellationType0CanceledByType0",
    "PauseSubscriptionResponse200CancellationType0ReasonCodeType0",
    "PauseSubscriptionResponse200CurrentCycleType0",
    "PauseSubscriptionResponse200Customer",
    "PauseSubscriptionResponse200CustomerDocumentType0",
    "PauseSubscriptionResponse200CustomerMetadataType0",
    "PauseSubscriptionResponse200CustomerTelephoneType0",
    "PauseSubscriptionResponse200DiscountType0",
    "PauseSubscriptionResponse200GeolocationType0",
    "PauseSubscriptionResponse200ItemsItem",
    "PauseSubscriptionResponse200ItemsItemImagesType0ItemType1",
    "PauseSubscriptionResponse200ItemsItemMetadataType0",
    "PauseSubscriptionResponse200Links",
    "PauseSubscriptionResponse200LinksAdditionalProperty",
    "PauseSubscriptionResponse200Merchant",
    "PauseSubscriptionResponse200MetadataType0",
    "PauseSubscriptionResponse200PauseType0",
    "PauseSubscriptionResponse200PauseType0PausedByType0",
    "PauseSubscriptionResponse200PauseType0ReasonCodeType0",
    "PauseSubscriptionResponse200RenewalTermsType0",
    "PauseSubscriptionResponse200RenewalTermsType0DiscountMethodType0",
    "PauseSubscriptionResponse200ShippingType0",
    "PauseSubscriptionResponse200SplitsType0Item",
    "PauseSubscriptionResponse200Status",
    "PreviewKycLinkResponse200",
    "PreviewKycLinkResponse200Environment",
    "PreviewKycLinkResponse200RequestedByType0",
    "ReceivablesScheduleResponse200",
    "ReceivablesScheduleResponse200DaysItem",
    "ReceivablesScheduleResponse200Environment",
    "ReceivablesScheduleResponse200Overdue",
    "ReceivablesScheduleResponse200Totals",
    "RecordSubscriptionUsageBody",
    "RecordSubscriptionUsageBodyAction",
    "RecordSubscriptionUsageBodyMetadata",
    "RecordSubscriptionUsageResponse200",
    "RecordSubscriptionUsageResponse201",
    "RedispatchWebhookResponse202",
    "RefundTransactionBody",
    "RefundTransactionResponse202",
    "RefundTransactionResponse202Status",
    "ReinstateSubAccountResponse200",
    "ReinstateSubAccountResponse200Status",
    "RemoveSubscriptionItemResponse200",
    "RemoveSubscriptionItemResponse200Links",
    "RemoveSubscriptionItemResponse200LinksAdditionalProperty",
    "RemoveSubscriptionItemResponse200Merchant",
    "RemoveSubscriptionSplitResponse200",
    "RemoveSubscriptionSplitResponse200Links",
    "RemoveSubscriptionSplitResponse200LinksAdditionalProperty",
    "RemoveSubscriptionSplitResponse200Merchant",
    "RemoveSubscriptionSplitResponse200SplitsItem",
    "RemoveSubscriptionSplitResponse200SplitsItemLinks",
    "RemoveSubscriptionSplitResponse200SplitsItemLinksAdditionalProperty",
    "RemoveSubscriptionSplitResponse200SplitsItemMerchant",
    "RemoveSubscriptionThresholdResponse200",
    "RenewSubscriptionCycleResponse201",
    "RenewSubscriptionCycleResponse201FailureType0",
    "RenewSubscriptionCycleResponse201FailureType0Stage",
    "RenewSubscriptionCycleResponse201Links",
    "RenewSubscriptionCycleResponse201LinksAdditionalProperty",
    "RenewSubscriptionCycleResponse201Merchant",
    "ReplaceSubscriptionCardBody",
    "ReplaceSubscriptionCardResponse200",
    "ReplaceSubscriptionCardResponse200DuePayment",
    "RequestSplitConsentBody",
    "RequestSplitConsentResponse201",
    "RequestSplitConsentResponse201Links",
    "RequestSplitConsentResponse201LinksAdditionalProperty",
    "RequestSplitConsentResponse201Payer",
    "RequestSplitConsentResponse201Recipient",
    "RequestSplitConsentResponse201RevokedByType0",
    "RequestSplitConsentResponse201Status",
    "RequestSubAccountClosureBody",
    "RequestSubAccountClosureResponse200",
    "RequestSubAccountClosureResponse200BlockersItem",
    "RequestSubAccountClosureResponse200Status",
    "RequestSubscriptionCardUpdateResponse202",
    "RequestSubscriptionCardUpdateResponse202SentTo",
    "ResendWebhookEventResponse202",
    "ResumeSubscriptionResponse200",
    "ResumeSubscriptionResponse200Billing",
    "ResumeSubscriptionResponse200BillingAddress",
    "ResumeSubscriptionResponse200CallbackType0",
    "ResumeSubscriptionResponse200CancellationType0",
    "ResumeSubscriptionResponse200CancellationType0CanceledByType0",
    "ResumeSubscriptionResponse200CancellationType0ReasonCodeType0",
    "ResumeSubscriptionResponse200CurrentCycleType0",
    "ResumeSubscriptionResponse200Customer",
    "ResumeSubscriptionResponse200CustomerDocumentType0",
    "ResumeSubscriptionResponse200CustomerMetadataType0",
    "ResumeSubscriptionResponse200CustomerTelephoneType0",
    "ResumeSubscriptionResponse200DiscountType0",
    "ResumeSubscriptionResponse200GeolocationType0",
    "ResumeSubscriptionResponse200ItemsItem",
    "ResumeSubscriptionResponse200ItemsItemImagesType0ItemType1",
    "ResumeSubscriptionResponse200ItemsItemMetadataType0",
    "ResumeSubscriptionResponse200Links",
    "ResumeSubscriptionResponse200LinksAdditionalProperty",
    "ResumeSubscriptionResponse200Merchant",
    "ResumeSubscriptionResponse200MetadataType0",
    "ResumeSubscriptionResponse200PauseType0",
    "ResumeSubscriptionResponse200PauseType0PausedByType0",
    "ResumeSubscriptionResponse200PauseType0ReasonCodeType0",
    "ResumeSubscriptionResponse200RenewalTermsType0",
    "ResumeSubscriptionResponse200RenewalTermsType0DiscountMethodType0",
    "ResumeSubscriptionResponse200ShippingType0",
    "ResumeSubscriptionResponse200SplitsType0Item",
    "ResumeSubscriptionResponse200Status",
    "RevokeSplitConsentResponse200",
    "RevokeSplitConsentResponse200Status",
    "RevokeSubAccountKycLinkResponse200",
    "RotateWebhookSecretResponse200",
    "RotateWebhookSecretResponse200CreatedByAppType0",
    "RotateWebhookSecretResponse200DisabledReasonType0",
    "RotateWebhookSecretResponse200Links",
    "RotateWebhookSecretResponse200LinksAdditionalProperty",
    "RotateWebhookSecretResponse200Merchant",
    "RotateWebhookSecretResponse200MetadataType0",
    "SearchTransactionsBody",
    "SearchTransactionsBodyCustomer",
    "SearchTransactionsBodyMethod",
    "SearchTransactionsBodyStatus",
    "SearchTransactionsResponse200",
    "SearchTransactionsResponse200DataItem",
    "SearchTransactionsResponse200DataItemCustomerType0",
    "SearchTransactionsResponse200DataItemDeliveryType0",
    "SearchTransactionsResponse200DataItemDeliveryType0State",
    "SearchTransactionsResponse200DataItemItemsSummaryType0",
    "SearchTransactionsResponse200Links",
    "SearchTransactionsResponse200LinksAdditionalProperty",
    "SearchTransactionsResponse200Merchant",
    "SearchTransactionsResponse200Page",
    "SearchTransactionsResponse200PageOffset",
    "SearchTransactionsResponse200SearchedByItem",
    "SimulateInstallmentResource",
    "SimulateInstallmentResponse200",
    "SimulateInstallmentResponse200Amount",
    "SimulateInstallmentResponse200Links",
    "SimulateInstallmentResponse200LinksInstallments",
    "SimulateInstallmentResponse200LinksPaymentMethods",
    "SimulateInstallmentResponse200LinksSelf",
    "SimulateInstallmentResponse200Merchant",
    "SimulateInstallmentResponse200Original",
    "SimulateInstallmentResponse200Resource",
    "SimulateInstallmentResponse200TotalFees",
    "SimulateInstallmentsResource",
    "SimulateInstallmentsResponse200",
    "SimulateInstallmentsResponse200InstallmentsItem",
    "SimulateInstallmentsResponse200Links",
    "SimulateInstallmentsResponse200LinksInstallment",
    "SimulateInstallmentsResponse200LinksPaymentMethods",
    "SimulateInstallmentsResponse200LinksSelf",
    "SimulateInstallmentsResponse200Merchant",
    "SimulateInstallmentsResponse200Resource",
    "SimulatePaymentMethodsMethod",
    "SimulatePaymentMethodsResponse200",
    "SimulatePaymentMethodsResponse200Amount",
    "SimulatePaymentMethodsResponse200Links",
    "SimulatePaymentMethodsResponse200LinksInstallment",
    "SimulatePaymentMethodsResponse200LinksInstallments",
    "SimulatePaymentMethodsResponse200LinksSelf",
    "SimulatePaymentMethodsResponse200Merchant",
    "SimulatePaymentMethodsResponse200Original",
    "SimulatePaymentMethodsResponse200Resource",
    "SimulatePaymentMethodsResponse200TotalFees",
    "SubmitCheckoutPaymentBody",
    "SubmitCheckoutPaymentBodyPayment",
    "SubmitCheckoutPaymentBodyPaymentMethod",
    "SubmitCheckoutPaymentResponse202",
    "SubmitCheckoutPaymentResponse202Status",
    "SubmitKycStep1Body",
    "SubmitKycStep1BodyDocumentType",
    "SubmitKycStep1Response200",
    "SubmitKycStep1Response200LegalRepresentativeType0",
    "SubmitKycStep1Response200Links",
    "SubmitKycStep1Response200Onboarding",
    "SubmitKycStep1Response200OnboardingChecklist",
    "SubmitKycStep1Response200OnboardingOverview",
    "SubmitKycStep1Response200StatusReasonType0",
    "SubmitKycStep1Response200TeamManagersItem",
    "SubmitKycStep1Response200TeamManagersItemRole",
    "SubmitKycStep2BodyType0",
    "SubmitKycStep2BodyType0Address",
    "SubmitKycStep2BodyType0Owner",
    "SubmitKycStep2BodyType0OwnerAddress",
    "SubmitKycStep2BodyType0OwnerPhone",
    "SubmitKycStep2BodyType0Phone",
    "SubmitKycStep2BodyType1",
    "SubmitKycStep2BodyType1Address",
    "SubmitKycStep2BodyType1Phone",
    "SubmitKycStep2Response200",
    "SubmitKycStep2Response200LegalRepresentativeType0",
    "SubmitKycStep2Response200Links",
    "SubmitKycStep2Response200Onboarding",
    "SubmitKycStep2Response200OnboardingChecklist",
    "SubmitKycStep2Response200OnboardingOverview",
    "SubmitKycStep2Response200StatusReasonType0",
    "SubmitKycStep2Response200TeamManagersItem",
    "SubmitKycStep2Response200TeamManagersItemRole",
    "SubmitKycStep3Body",
    "SubmitKycStep3BodyDocumentsItem",
    "SubmitKycStep3BodyDocumentsItemDocumentType",
    "SubmitKycStep3Response200",
    "SubmitKycStep3Response200LegalRepresentativeType0",
    "SubmitKycStep3Response200Links",
    "SubmitKycStep3Response200Onboarding",
    "SubmitKycStep3Response200OnboardingChecklist",
    "SubmitKycStep3Response200OnboardingOverview",
    "SubmitKycStep3Response200StatusReasonType0",
    "SubmitKycStep3Response200TeamManagersItem",
    "SubmitKycStep3Response200TeamManagersItemRole",
    "SubmitKycStep4Body",
    "SubmitKycStep4BodyPhone",
    "SubmitKycStep4Response200",
    "SubmitKycStep4Response200LegalRepresentativeType0",
    "SubmitKycStep4Response200Links",
    "SubmitKycStep4Response200Onboarding",
    "SubmitKycStep4Response200OnboardingChecklist",
    "SubmitKycStep4Response200OnboardingOverview",
    "SubmitKycStep4Response200StatusReasonType0",
    "SubmitKycStep4Response200TeamManagersItem",
    "SubmitKycStep4Response200TeamManagersItemRole",
    "SubmitKycStep5Body",
    "SubmitKycStep5Response200",
    "SubmitKycStep5Response200Company",
    "SubmitKycStep5Response200CompanyLegalRepresentativeType0",
    "SubmitKycStep5Response200CompanyLinks",
    "SubmitKycStep5Response200CompanyOnboarding",
    "SubmitKycStep5Response200CompanyOnboardingChecklist",
    "SubmitKycStep5Response200CompanyOnboardingOverview",
    "SubmitKycStep5Response200CompanyStatusReasonType0",
    "SubmitKycStep5Response200CompanyTeamManagersItem",
    "SubmitKycStep5Response200CompanyTeamManagersItemRole",
    "SubmitKycStep5Response200Wallet",
    "SubmitKycStep5Response200WalletLinks",
    "SubmitKycStep5Response200WalletLinksAdditionalProperty",
    "SubmitKycStep5Response200WalletMerchant",
    "SubmitKycStep6Body",
    "SubmitKycStep6Response200",
    "SubmitKycStep6Response200LegalRepresentativeType0",
    "SubmitKycStep6Response200Links",
    "SubmitKycStep6Response200Onboarding",
    "SubmitKycStep6Response200OnboardingChecklist",
    "SubmitKycStep6Response200OnboardingOverview",
    "SubmitKycStep6Response200StatusReasonType0",
    "SubmitKycStep6Response200TeamManagersItem",
    "SubmitKycStep6Response200TeamManagersItemRole",
    "SubmitTransactionDisputeBody",
    "SubmitTransactionDisputeBodyDocumentsItem",
    "SubmitTransactionDisputeBodyDocumentsItemAuthentication",
    "SubmitTransactionDisputeBodyDocumentsItemType",
    "SubmitTransactionDisputeResponse200",
    "SubmitTransactionDisputeResponse200Billing",
    "SubmitTransactionDisputeResponse200BillingAddress",
    "SubmitTransactionDisputeResponse200CallbackType0",
    "SubmitTransactionDisputeResponse200CustomerType0",
    "SubmitTransactionDisputeResponse200CustomerType0Document",
    "SubmitTransactionDisputeResponse200CustomerType0Telephone",
    "SubmitTransactionDisputeResponse200Delivery",
    "SubmitTransactionDisputeResponse200DeliveryState",
    "SubmitTransactionDisputeResponse200DiscountType0",
    "SubmitTransactionDisputeResponse200DisputesType0Item",
    "SubmitTransactionDisputeResponse200DisputesType0ItemDeadlineType0",
    "SubmitTransactionDisputeResponse200DisputesType0ItemOutcomeType0",
    "SubmitTransactionDisputeResponse200ItemsType0Item",
    "SubmitTransactionDisputeResponse200Links",
    "SubmitTransactionDisputeResponse200LinksAdditionalProperty",
    "SubmitTransactionDisputeResponse200Merchant",
    "SubmitTransactionDisputeResponse200Method",
    "SubmitTransactionDisputeResponse200Payment",
    "SubmitTransactionDisputeResponse200PaymentGroupType0",
    "SubmitTransactionDisputeResponse200PaymentGroupType0Method",
    "SubmitTransactionDisputeResponse200PaymentGroupType0Status",
    "SubmitTransactionDisputeResponse200PaymentProvider",
    "SubmitTransactionDisputeResponse200PaymentRefusedType0",
    "SubmitTransactionDisputeResponse200PaymentRefusedType0Category",
    "SubmitTransactionDisputeResponse200PaymentRefusedType0Code",
    "SubmitTransactionDisputeResponse200PaymentRefusedType0Type",
    "SubmitTransactionDisputeResponse200PaymentVersion",
    "SubmitTransactionDisputeResponse200ReceivablesType0Item",
    "SubmitTransactionDisputeResponse200RefundsType0Item",
    "SubmitTransactionDisputeResponse200SplitsType0Item",
    "SubmitTransactionDisputeResponse200Status",
    "SubmitTransactionDisputeResponse200TimelineItem",
    "SubmitTransactionDisputeResponse200UtmType0",
    "SuspendSubAccountBody",
    "SuspendSubAccountResponse200",
    "SuspendSubAccountResponse200Status",
    "TestCheckoutPaymentLinkResponse200",
    "TestCheckoutPaymentLinkResponse200ItemsItem",
    "TestCheckoutPaymentLinkResponse200Link",
    "TestCheckoutPaymentLinkResponse200LinkCustomInputsType0Item",
    "TestCheckoutPaymentLinkResponse200LinkItemsItem",
    "TestCheckoutPaymentLinkResponse200LinkMetadataType0",
    "TestCheckoutPaymentLinkResponse200Resource",
    "TestCheckoutPaymentLinkResponse200WarningsItem",
    "TestCheckoutPaymentLinkResponse200WarningsItemCode",
    "TestCheckoutPaymentLinkResponse201",
    "TestCheckoutPaymentLinkResponse201ItemsItem",
    "TestCheckoutPaymentLinkResponse201Link",
    "TestCheckoutPaymentLinkResponse201LinkCustomInputsType0Item",
    "TestCheckoutPaymentLinkResponse201LinkItemsItem",
    "TestCheckoutPaymentLinkResponse201LinkMetadataType0",
    "TestCheckoutPaymentLinkResponse201Resource",
    "TestCheckoutPaymentLinkResponse201WarningsItem",
    "TestCheckoutPaymentLinkResponse201WarningsItemCode",
    "TestWebhookEndpointBody",
    "TestWebhookEndpointResponse202",
    "TokenizeBrowserCardBody",
    "TokenizeBrowserCardResponse201",
    "TokenizeBrowserCardResponse201Card",
    "UpdateAddressBody",
    "UpdateAddressBodyMetadata",
    "UpdateAddressPatchBody",
    "UpdateAddressPatchBodyMetadata",
    "UpdateAddressPatchResponse200",
    "UpdateAddressPatchResponse200Links",
    "UpdateAddressPatchResponse200LinksAdditionalProperty",
    "UpdateAddressPatchResponse200Merchant",
    "UpdateAddressPatchResponse200MetadataType0",
    "UpdateAddressPatchResponse200OwnerType",
    "UpdateAddressResponse200",
    "UpdateAddressResponse200Links",
    "UpdateAddressResponse200LinksAdditionalProperty",
    "UpdateAddressResponse200Merchant",
    "UpdateAddressResponse200MetadataType0",
    "UpdateAddressResponse200OwnerType",
    "UpdateCheckoutPaymentLinkBody",
    "UpdateCheckoutPaymentLinkBodyCustomInputsItem",
    "UpdateCheckoutPaymentLinkBodyItemsItem",
    "UpdateCheckoutPaymentLinkBodyMetadata",
    "UpdateCheckoutPaymentLinkPatchBody",
    "UpdateCheckoutPaymentLinkPatchBodyCustomInputsItem",
    "UpdateCheckoutPaymentLinkPatchBodyItemsItem",
    "UpdateCheckoutPaymentLinkPatchBodyMetadata",
    "UpdateCheckoutPaymentLinkPatchResponse200",
    "UpdateCheckoutPaymentLinkPatchResponse200CustomInputsType0Item",
    "UpdateCheckoutPaymentLinkPatchResponse200ItemsItem",
    "UpdateCheckoutPaymentLinkPatchResponse200MetadataType0",
    "UpdateCheckoutPaymentLinkResponse200",
    "UpdateCheckoutPaymentLinkResponse200CustomInputsType0Item",
    "UpdateCheckoutPaymentLinkResponse200ItemsItem",
    "UpdateCheckoutPaymentLinkResponse200MetadataType0",
    "UpdateCheckoutSessionBody",
    "UpdateCheckoutSessionBodyAddress",
    "UpdateCheckoutSessionBodyAmbient",
    "UpdateCheckoutSessionBodyClient",
    "UpdateCheckoutSessionBodyCookies",
    "UpdateCheckoutSessionBodyCouponsItemType1",
    "UpdateCheckoutSessionBodyCustomer",
    "UpdateCheckoutSessionBodyItemsItem",
    "UpdateCheckoutSessionBodyLineItemsItem",
    "UpdateCheckoutSessionBodyMetadata",
    "UpdateCheckoutSessionBodyPaymentMethodsItemType1",
    "UpdateCheckoutSessionBodyRedirectUrls",
    "UpdateCheckoutSessionBodyRedirectUrlsAdditionalPropertyType1",
    "UpdateCheckoutSessionBodyShippingDelivery",
    "UpdateCheckoutSessionBodyStatus",
    "UpdateCheckoutSessionBodyUtm",
    "UpdateCheckoutSessionResponse200",
    "UpdateCheckoutSessionResponse200AddressType0",
    "UpdateCheckoutSessionResponse200CookiesType0",
    "UpdateCheckoutSessionResponse200CouponsItem",
    "UpdateCheckoutSessionResponse200Currency",
    "UpdateCheckoutSessionResponse200CustomerType0",
    "UpdateCheckoutSessionResponse200CustomFieldsType0",
    "UpdateCheckoutSessionResponse200InstallmentsType0",
    "UpdateCheckoutSessionResponse200LineItemsItem",
    "UpdateCheckoutSessionResponse200LineItemsItemMetadataType0",
    "UpdateCheckoutSessionResponse200MetadataType0",
    "UpdateCheckoutSessionResponse200Object",
    "UpdateCheckoutSessionResponse200PaymentMethodsItemType1",
    "UpdateCheckoutSessionResponse200PaymentSelectionType0",
    "UpdateCheckoutSessionResponse200RedirectUrls",
    "UpdateCheckoutSessionResponse200Status",
    "UpdateCheckoutSessionResponse200Totals",
    "UpdateCheckoutSessionResponse200UtmType0",
    "UpdateCouponBody",
    "UpdateCouponBodyScope",
    "UpdateCouponBodyType",
    "UpdateCouponResponse200",
    "UpdateCouponResponse200Scope",
    "UpdateCouponResponse200Type",
    "UpdateCustomerBody",
    "UpdateCustomerBodyDocument",
    "UpdateCustomerBodyDocumentType",
    "UpdateCustomerBodyGender",
    "UpdateCustomerBodyMetadata",
    "UpdateCustomerBodyTelephone",
    "UpdateCustomerPutBody",
    "UpdateCustomerPutBodyDocument",
    "UpdateCustomerPutBodyDocumentType",
    "UpdateCustomerPutBodyGender",
    "UpdateCustomerPutBodyMetadata",
    "UpdateCustomerPutBodyTelephone",
    "UpdateCustomerPutResponse200",
    "UpdateCustomerPutResponse200DocumentType0",
    "UpdateCustomerPutResponse200DocumentType0TypeType0",
    "UpdateCustomerPutResponse200Links",
    "UpdateCustomerPutResponse200LinksAdditionalProperty",
    "UpdateCustomerPutResponse200Merchant",
    "UpdateCustomerPutResponse200MetadataType0",
    "UpdateCustomerPutResponse200TelephoneType0",
    "UpdateCustomerResponse200",
    "UpdateCustomerResponse200DocumentType0",
    "UpdateCustomerResponse200DocumentType0TypeType0",
    "UpdateCustomerResponse200Links",
    "UpdateCustomerResponse200LinksAdditionalProperty",
    "UpdateCustomerResponse200Merchant",
    "UpdateCustomerResponse200MetadataType0",
    "UpdateCustomerResponse200TelephoneType0",
    "UpdateMarketplacePlanBody",
    "UpdateMarketplacePlanBodyBoleto",
    "UpdateMarketplacePlanBodyCardBrandFeesType0Item",
    "UpdateMarketplacePlanBodyCredit",
    "UpdateMarketplacePlanBodyCreditInstallmentsItem",
    "UpdateMarketplacePlanBodyDebit",
    "UpdateMarketplacePlanBodyPix",
    "UpdateMarketplacePlanResponse200",
    "UpdateMarketplacePlanResponse200Boleto",
    "UpdateMarketplacePlanResponse200CardBrandFeesType0Item",
    "UpdateMarketplacePlanResponse200Credit",
    "UpdateMarketplacePlanResponse200CreditInstallmentsType0Item",
    "UpdateMarketplacePlanResponse200Debit",
    "UpdateMarketplacePlanResponse200Pix",
    "UpdateProductBody",
    "UpdateProductBodyFiscalType0",
    "UpdateProductBodyFiscalType0Kind",
    "UpdateProductBodyType",
    "UpdateProductPutBody",
    "UpdateProductPutBodyFiscalType0",
    "UpdateProductPutBodyFiscalType0Kind",
    "UpdateProductPutBodyType",
    "UpdateProductPutResponse200",
    "UpdateProductPutResponse200FiscalType0",
    "UpdateProductPutResponse200FiscalType0Kind",
    "UpdateProductPutResponse200ImagesType0ItemType1",
    "UpdateProductPutResponse200Type",
    "UpdateProductPutResponse200VariantsItem",
    "UpdateProductPutResponse200VariantsItemAttributesType0",
    "UpdateProductPutResponse200VariantsItemFiscalType0",
    "UpdateProductPutResponse200VariantsItemFiscalType0Kind",
    "UpdateProductPutResponse200VariantsItemImagesType0ItemType1",
    "UpdateProductPutResponse200VariantsItemMetadataType0",
    "UpdateProductPutResponse200VariantsItemPricing",
    "UpdateProductPutResponse200VariantsItemPricingSchema",
    "UpdateProductPutResponse200VariantsItemPricingType",
    "UpdateProductResponse200",
    "UpdateProductResponse200FiscalType0",
    "UpdateProductResponse200FiscalType0Kind",
    "UpdateProductResponse200ImagesType0ItemType1",
    "UpdateProductResponse200Type",
    "UpdateProductResponse200VariantsItem",
    "UpdateProductResponse200VariantsItemAttributesType0",
    "UpdateProductResponse200VariantsItemFiscalType0",
    "UpdateProductResponse200VariantsItemFiscalType0Kind",
    "UpdateProductResponse200VariantsItemImagesType0ItemType1",
    "UpdateProductResponse200VariantsItemMetadataType0",
    "UpdateProductResponse200VariantsItemPricing",
    "UpdateProductResponse200VariantsItemPricingSchema",
    "UpdateProductResponse200VariantsItemPricingType",
    "UpdateProductVariantBody",
    "UpdateProductVariantBodyAttributes",
    "UpdateProductVariantBodyFiscalType0",
    "UpdateProductVariantBodyFiscalType0Kind",
    "UpdateProductVariantBodyMetadata",
    "UpdateProductVariantBodyPricing",
    "UpdateProductVariantBodyPricingBillingFrequency",
    "UpdateProductVariantBodyPricingBillingType",
    "UpdateProductVariantBodyPricingSchema",
    "UpdateProductVariantBodyPricingTiersItem",
    "UpdateProductVariantBodyPricingTiersMode",
    "UpdateProductVariantBodyPricingTransformQuantity",
    "UpdateProductVariantBodyPricingTransformQuantityRound",
    "UpdateProductVariantBodyPricingTrialInterval",
    "UpdateProductVariantBodyPricingType",
    "UpdateProductVariantBodyPricingUsageAggregation",
    "UpdateProductVariantBodyPricingUsageType",
    "UpdateProductVariantPutBody",
    "UpdateProductVariantPutBodyAttributes",
    "UpdateProductVariantPutBodyFiscalType0",
    "UpdateProductVariantPutBodyFiscalType0Kind",
    "UpdateProductVariantPutBodyMetadata",
    "UpdateProductVariantPutBodyPricing",
    "UpdateProductVariantPutBodyPricingBillingFrequency",
    "UpdateProductVariantPutBodyPricingBillingType",
    "UpdateProductVariantPutBodyPricingSchema",
    "UpdateProductVariantPutBodyPricingTiersItem",
    "UpdateProductVariantPutBodyPricingTiersMode",
    "UpdateProductVariantPutBodyPricingTransformQuantity",
    "UpdateProductVariantPutBodyPricingTransformQuantityRound",
    "UpdateProductVariantPutBodyPricingTrialInterval",
    "UpdateProductVariantPutBodyPricingType",
    "UpdateProductVariantPutBodyPricingUsageAggregation",
    "UpdateProductVariantPutBodyPricingUsageType",
    "UpdateProductVariantPutResponse200",
    "UpdateProductVariantPutResponse200AttributesType0",
    "UpdateProductVariantPutResponse200FiscalType0",
    "UpdateProductVariantPutResponse200FiscalType0Kind",
    "UpdateProductVariantPutResponse200ImagesType0ItemType1",
    "UpdateProductVariantPutResponse200MetadataType0",
    "UpdateProductVariantPutResponse200Pricing",
    "UpdateProductVariantPutResponse200PricingSchema",
    "UpdateProductVariantPutResponse200PricingType",
    "UpdateProductVariantResponse200",
    "UpdateProductVariantResponse200AttributesType0",
    "UpdateProductVariantResponse200FiscalType0",
    "UpdateProductVariantResponse200FiscalType0Kind",
    "UpdateProductVariantResponse200ImagesType0ItemType1",
    "UpdateProductVariantResponse200MetadataType0",
    "UpdateProductVariantResponse200Pricing",
    "UpdateProductVariantResponse200PricingSchema",
    "UpdateProductVariantResponse200PricingType",
    "UpdateSubAccountBody",
    "UpdateSubAccountBodyPlatformFeeType0",
    "UpdateSubAccountBodyPlatformFeeType0Type",
    "UpdateSubAccountResponse200",
    "UpdateSubAccountResponse200Environment",
    "UpdateSubAccountResponse200PlatformFeeType0",
    "UpdateSubAccountResponse200PlatformFeeType0Type",
    "UpdateSubscriptionItemBody",
    "UpdateSubscriptionItemPutBody",
    "UpdateSubscriptionItemPutResponse200",
    "UpdateSubscriptionItemPutResponse200ImagesType0ItemType1",
    "UpdateSubscriptionItemPutResponse200Links",
    "UpdateSubscriptionItemPutResponse200LinksAdditionalProperty",
    "UpdateSubscriptionItemPutResponse200Merchant",
    "UpdateSubscriptionItemPutResponse200MetadataType0",
    "UpdateSubscriptionItemResponse200",
    "UpdateSubscriptionItemResponse200ImagesType0ItemType1",
    "UpdateSubscriptionItemResponse200Links",
    "UpdateSubscriptionItemResponse200LinksAdditionalProperty",
    "UpdateSubscriptionItemResponse200Merchant",
    "UpdateSubscriptionItemResponse200MetadataType0",
    "UpdateSubscriptionSplitBody",
    "UpdateSubscriptionSplitBodyType",
    "UpdateSubscriptionSplitPutBody",
    "UpdateSubscriptionSplitPutBodyType",
    "UpdateSubscriptionSplitPutResponse200",
    "UpdateSubscriptionSplitPutResponse200Links",
    "UpdateSubscriptionSplitPutResponse200LinksAdditionalProperty",
    "UpdateSubscriptionSplitPutResponse200Merchant",
    "UpdateSubscriptionSplitResponse200",
    "UpdateSubscriptionSplitResponse200Links",
    "UpdateSubscriptionSplitResponse200LinksAdditionalProperty",
    "UpdateSubscriptionSplitResponse200Merchant",
    "UpdateWebhookEndpointBody",
    "UpdateWebhookEndpointBodyEventsItem",
    "UpdateWebhookEndpointBodyMetadata",
    "UpdateWebhookEndpointResponse200",
    "UpdateWebhookEndpointResponse200CreatedByAppType0",
    "UpdateWebhookEndpointResponse200DisabledReasonType0",
    "UpdateWebhookEndpointResponse200Links",
    "UpdateWebhookEndpointResponse200LinksAdditionalProperty",
    "UpdateWebhookEndpointResponse200Merchant",
    "UpdateWebhookEndpointResponse200MetadataType0",
    "UtilsCardBinValidationResponse200",
    "UtilsCardBinValidationResponse200IntelType0",
    "UtilsCardBinValidationResponse200Links",
    "UtilsCardBinValidationResponse200LinksAdditionalProperty",
    "UtilsCardBinValidationResponse200Merchant",
    "UtilsCompanyTypesResponse200",
    "UtilsCompanyTypesResponse200DataItem",
    "UtilsCorporateDocumentCheckResponse200",
    "UtilsCorporateDocumentCheckResponse200AddressType0",
    "UtilsCorporateDocumentCheckResponse200Merchant",
    "UtilsCorporateDocumentCheckResponse200PartnersItem",
    "UtilsCorporateDocumentCheckResponse200SecondaryCnaesItem",
    "UtilsCorporateDocumentCheckResponse200TypeType0",
    "UtilsMetadataResponse200",
    "UtilsMetadataResponse200Data",
    "UtilsPostcodeValidationResponse200",
    "UtilsPostcodeValidationResponse200AddressType0",
    "UtilsPostcodeValidationResponse200Merchant",
    "UtilsRolesOfUserResponse200",
    "UtilsRulesOfRecurrenciesResponse200",
    "UtilsRulesOfRecurrenciesResponse200Data",
    "UtilsRulesOfRecurrenciesResponse200DataFrequencyCount",
    "UtilsTypesOfBankAccountsResponse200",
    "UtilsTypesOfBankAccountsResponse200DataItem",
    "UtilsTypesOfCompanyResponse200",
    "UtilsTypesOfCompanyResponse200DataItem",
    "UtilsTypesOfRefundResponse200",
    "UtilsTypesOfRefundResponse200DataItem",
    "UtilsTypesOfWebhooksResponse200",
    "UtilsTypesOfWebhooksResponse200DataItem",
    "ValidateCouponBody",
    "ValidateCouponResponse200",
    "ValidateCouponResponse200DiscountType0",
    "ValidateCouponResponse200DiscountType0Type",
    "ValidateKycInviteCodeBody",
    "ValidateKycInviteCodeBodyDocumentType",
    "ValidateKycInviteCodeResponse200",
    "ValidateKycInviteCodeResponse200ReasonType0",
    "ValidateKycInviteCodeResponse200UnlocksItem",
    "ViewKycOnboardingResponse200",
    "ViewKycOnboardingResponse200LegalRepresentativeType0",
    "ViewKycOnboardingResponse200Links",
    "ViewKycOnboardingResponse200Onboarding",
    "ViewKycOnboardingResponse200OnboardingChecklist",
    "ViewKycOnboardingResponse200OnboardingOverview",
    "ViewKycOnboardingResponse200StatusReasonType0",
    "ViewKycOnboardingResponse200TeamManagersItem",
    "ViewKycOnboardingResponse200TeamManagersItemRole",
    "WebhookEventPayload",
    "WebhookEventPayloadPayload",
    "WebhookEventPayloadPayloadObject",
)

from enum import Enum


class SubmitTransactionDisputeResponse200PaymentRefusedType0Code(str, Enum):
    AUTHORIZATIONREFUSED = "authorizationRefused"
    CARDCUSTOMERNOTASSOCIATED = "cardCustomerNotAssociated"
    CARDDECLINED = "cardDeclined"
    CARDVALIDATIONUNAVAILABLE = "cardValidationUnavailable"
    EXPIREDCARDERROR = "expiredCardError"
    INSUFFICIENTFUNDSERROR = "insufficientFundsError"
    INVALIDCARDNUMBER = "invalidCardNumber"
    INVALIDEXPIRYMONTH = "invalidExpiryMonth"
    INVALIDEXPIRYYEAR = "invalidExpiryYear"
    INVALIDPARAMETERS = "invalidParameters"
    INVALIDPAYMENTINFORMATION = "invalidPaymentInformation"
    INVALIDPINCODE = "invalidPinCode"
    INVALIDSECURITYCODE = "invalidSecurityCode"
    PAYMENTMETHODUNAVAILABLE = "paymentMethodUnavailable"
    PAYMENTPROCESSINGERROR = "paymentProcessingError"
    SELLERAUTHORIZATIONREFUSED = "sellerAuthorizationRefused"

    def __str__(self) -> str:
        return str(self.value)

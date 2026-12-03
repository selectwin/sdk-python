from enum import Enum


class SubmitKycStep3BodyDocumentsItemDocumentType(str, Enum):
    BANK_STATEMENT_COMPANY = "bank_statement_company"
    CERTIFICATE_OF_REGISTRATION = "certificate_of_registration"
    CNH_BACK = "cnh_back"
    CNH_FRONT = "cnh_front"
    CNH_FULL = "cnh_full"
    CNPJ_CARD = "cnpj_card"
    CREF = "cref"
    IDENTITY_BACK = "identity_back"
    IDENTITY_FRONT = "identity_front"
    MUNICIPAL_REGISTRATION = "municipal_registration"
    PROOF_OF_ADDRESS_COMPANY = "proof_of_address_company"
    PROOF_OF_RESIDENCE_PARTNER = "proof_of_residence_partner"
    RG_BACK = "rg_back"
    RG_FRONT = "rg_front"
    SELFIE = "selfie"
    SELFIE_HOLDING_ID = "selfie_holding_id"
    SOCIAL_CONTRACT = "social_contract"
    SOCIAL_PROOF = "social_proof"

    def __str__(self) -> str:
        return str(self.value)

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.submit_kyc_step_5_response_200_company_legal_representative_type_0 import (
        SubmitKycStep5Response200CompanyLegalRepresentativeType0,
    )
    from ..models.submit_kyc_step_5_response_200_company_links import (
        SubmitKycStep5Response200CompanyLinks,
    )
    from ..models.submit_kyc_step_5_response_200_company_onboarding import (
        SubmitKycStep5Response200CompanyOnboarding,
    )
    from ..models.submit_kyc_step_5_response_200_company_status_reason_type_0 import (
        SubmitKycStep5Response200CompanyStatusReasonType0,
    )
    from ..models.submit_kyc_step_5_response_200_company_team_managers_item import (
        SubmitKycStep5Response200CompanyTeamManagersItem,
    )


T = TypeVar("T", bound="SubmitKycStep5Response200Company")


@_attrs_define
class SubmitKycStep5Response200Company:
    """The company after the step.

    Attributes:
        id (str): Public identifier (bus_…)
        name (str): Trade name of the company (what buyers see).
        logo (None | str): URL of the logo; `null` when none was uploaded.
        legal_business_name (None | str): Registered legal name (razão social); `null` for an individual (CPF).
        email (None | str): Contact e-mail of the company; `null` until step 4.
        cellphone (None | str): Contact phone the buyer sees, digits only: the support phone of step 4 (the company
            phone of step 2 until then); `null` before both.
        document (None | str): CPF or CNPJ, digits only; `null` until step 2.
        document_type (None | str): `cpf` or `cnpj`; `null` until step 1.
        country (None | str): Country code (ISO 3166-1); `null` until step 1.
        website (None | str): Website URL; `null` when none.
        description (None | str): What the company sells, in its own words; `null` until step 6.
        referrer (None | str): How the company heard of the platform; `null` when not informed.
        revenue (float | None): Declared monthly revenue, in cents; `null` until step 1.
        monthly_billing_estimate (None | str): Expected monthly sales volume, in cents (as a string); `null` until step
            6.
        softdescriptor (None | str): What appears on the buyer card statement; `null` until step 4.
        mcc (None | str): Merchant category code (MCC); `null` until set.
        status (None | str): Status of the account (`pending`, `analyzing`, `active`, `suspended`…); `null` when not
            set.
        created_at (str): When the resource was created (ISO 8601, UTC).
        updated_at (str): When the resource was last updated (ISO 8601, UTC).
        onboarding (SubmitKycStep5Response200CompanyOnboarding): Progress of the onboarding.
        field_links (SubmitKycStep5Response200CompanyLinks): Links to this company and its onboarding.
        review_due_at (None | str | Unset): When the KYC review is due to answer (ISO 8601). Under review, it counts
            from the entry into review and restarts when a refused document is sent again; `null` when the account is not
            under review or has no deadline. Only on reads.
        status_reason (None | SubmitKycStep5Response200CompanyStatusReasonType0 | Unset): Why the account was stopped
            (refused, blocked or disabled), when the platform gave a reason. `null` when it is not stopped or no reason was
            given. Only on reads.
        payment_groups_blocked (bool | Unset): Whether combined payments (two cards, card + Pix) are blocked for this
            company; omitted on seller reads.
        corporate_cnae (None | str | Unset): Main economic activity code (CNAE) of the company; `null` when unknown;
            omitted on seller reads.
        corporate_open_date (None | str | Unset): Date the company was opened (`YYYY-MM-DD`); `null` when unknown;
            omitted on seller reads.
        legal_representative (None | SubmitKycStep5Response200CompanyLegalRepresentativeType0 | Unset): The current
            legal representative; `null` when the company has none; omitted on seller reads.
        team_managers (list[SubmitKycStep5Response200CompanyTeamManagersItem] | Unset): Who can grant access in the
            team: the owner and the active admins, owner first, up to 3 — display name only. Only on `GET
            /v1/companies/status` and only for a person of the company (a dashboard or app session); omitted for API keys
            and external apps.
    """

    id: str
    name: str
    logo: None | str
    legal_business_name: None | str
    email: None | str
    cellphone: None | str
    document: None | str
    document_type: None | str
    country: None | str
    website: None | str
    description: None | str
    referrer: None | str
    revenue: float | None
    monthly_billing_estimate: None | str
    softdescriptor: None | str
    mcc: None | str
    status: None | str
    created_at: str
    updated_at: str
    onboarding: SubmitKycStep5Response200CompanyOnboarding
    field_links: SubmitKycStep5Response200CompanyLinks
    review_due_at: None | str | Unset = UNSET
    status_reason: None | SubmitKycStep5Response200CompanyStatusReasonType0 | Unset = (
        UNSET
    )
    payment_groups_blocked: bool | Unset = UNSET
    corporate_cnae: None | str | Unset = UNSET
    corporate_open_date: None | str | Unset = UNSET
    legal_representative: (
        None | SubmitKycStep5Response200CompanyLegalRepresentativeType0 | Unset
    ) = UNSET
    team_managers: list[SubmitKycStep5Response200CompanyTeamManagersItem] | Unset = (
        UNSET
    )

    def to_dict(self) -> dict[str, Any]:
        from ..models.submit_kyc_step_5_response_200_company_legal_representative_type_0 import (
            SubmitKycStep5Response200CompanyLegalRepresentativeType0,
        )
        from ..models.submit_kyc_step_5_response_200_company_status_reason_type_0 import (
            SubmitKycStep5Response200CompanyStatusReasonType0,
        )

        id = self.id

        name = self.name

        logo: None | str
        logo = self.logo

        legal_business_name: None | str
        legal_business_name = self.legal_business_name

        email: None | str
        email = self.email

        cellphone: None | str
        cellphone = self.cellphone

        document: None | str
        document = self.document

        document_type: None | str
        document_type = self.document_type

        country: None | str
        country = self.country

        website: None | str
        website = self.website

        description: None | str
        description = self.description

        referrer: None | str
        referrer = self.referrer

        revenue: float | None
        revenue = self.revenue

        monthly_billing_estimate: None | str
        monthly_billing_estimate = self.monthly_billing_estimate

        softdescriptor: None | str
        softdescriptor = self.softdescriptor

        mcc: None | str
        mcc = self.mcc

        status: None | str
        status = self.status

        created_at = self.created_at

        updated_at = self.updated_at

        onboarding = self.onboarding.to_dict()

        field_links = self.field_links.to_dict()

        review_due_at: None | str | Unset
        if isinstance(self.review_due_at, Unset):
            review_due_at = UNSET
        else:
            review_due_at = self.review_due_at

        status_reason: dict[str, Any] | None | Unset
        if isinstance(self.status_reason, Unset):
            status_reason = UNSET
        elif isinstance(
            self.status_reason, SubmitKycStep5Response200CompanyStatusReasonType0
        ):
            status_reason = self.status_reason.to_dict()
        else:
            status_reason = self.status_reason

        payment_groups_blocked = self.payment_groups_blocked

        corporate_cnae: None | str | Unset
        if isinstance(self.corporate_cnae, Unset):
            corporate_cnae = UNSET
        else:
            corporate_cnae = self.corporate_cnae

        corporate_open_date: None | str | Unset
        if isinstance(self.corporate_open_date, Unset):
            corporate_open_date = UNSET
        else:
            corporate_open_date = self.corporate_open_date

        legal_representative: dict[str, Any] | None | Unset
        if isinstance(self.legal_representative, Unset):
            legal_representative = UNSET
        elif isinstance(
            self.legal_representative,
            SubmitKycStep5Response200CompanyLegalRepresentativeType0,
        ):
            legal_representative = self.legal_representative.to_dict()
        else:
            legal_representative = self.legal_representative

        team_managers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.team_managers, Unset):
            team_managers = []
            for team_managers_item_data in self.team_managers:
                team_managers_item = team_managers_item_data.to_dict()
                team_managers.append(team_managers_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "logo": logo,
                "legalBusinessName": legal_business_name,
                "email": email,
                "cellphone": cellphone,
                "document": document,
                "documentType": document_type,
                "country": country,
                "website": website,
                "description": description,
                "referrer": referrer,
                "revenue": revenue,
                "monthlyBillingEstimate": monthly_billing_estimate,
                "softdescriptor": softdescriptor,
                "mcc": mcc,
                "status": status,
                "createdAt": created_at,
                "updatedAt": updated_at,
                "onboarding": onboarding,
                "_links": field_links,
            }
        )
        if review_due_at is not UNSET:
            field_dict["reviewDueAt"] = review_due_at
        if status_reason is not UNSET:
            field_dict["statusReason"] = status_reason
        if payment_groups_blocked is not UNSET:
            field_dict["paymentGroupsBlocked"] = payment_groups_blocked
        if corporate_cnae is not UNSET:
            field_dict["corporateCnae"] = corporate_cnae
        if corporate_open_date is not UNSET:
            field_dict["corporateOpenDate"] = corporate_open_date
        if legal_representative is not UNSET:
            field_dict["legalRepresentative"] = legal_representative
        if team_managers is not UNSET:
            field_dict["teamManagers"] = team_managers

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.submit_kyc_step_5_response_200_company_legal_representative_type_0 import (
            SubmitKycStep5Response200CompanyLegalRepresentativeType0,
        )
        from ..models.submit_kyc_step_5_response_200_company_links import (
            SubmitKycStep5Response200CompanyLinks,
        )
        from ..models.submit_kyc_step_5_response_200_company_onboarding import (
            SubmitKycStep5Response200CompanyOnboarding,
        )
        from ..models.submit_kyc_step_5_response_200_company_status_reason_type_0 import (
            SubmitKycStep5Response200CompanyStatusReasonType0,
        )
        from ..models.submit_kyc_step_5_response_200_company_team_managers_item import (
            SubmitKycStep5Response200CompanyTeamManagersItem,
        )

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        def _parse_logo(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        logo = _parse_logo(d.pop("logo"))

        def _parse_legal_business_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        legal_business_name = _parse_legal_business_name(d.pop("legalBusinessName"))

        def _parse_email(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        email = _parse_email(d.pop("email"))

        def _parse_cellphone(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        cellphone = _parse_cellphone(d.pop("cellphone"))

        def _parse_document(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        document = _parse_document(d.pop("document"))

        def _parse_document_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        document_type = _parse_document_type(d.pop("documentType"))

        def _parse_country(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        country = _parse_country(d.pop("country"))

        def _parse_website(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        website = _parse_website(d.pop("website"))

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        def _parse_referrer(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        referrer = _parse_referrer(d.pop("referrer"))

        def _parse_revenue(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        revenue = _parse_revenue(d.pop("revenue"))

        def _parse_monthly_billing_estimate(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        monthly_billing_estimate = _parse_monthly_billing_estimate(
            d.pop("monthlyBillingEstimate")
        )

        def _parse_softdescriptor(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        softdescriptor = _parse_softdescriptor(d.pop("softdescriptor"))

        def _parse_mcc(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        mcc = _parse_mcc(d.pop("mcc"))

        def _parse_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status = _parse_status(d.pop("status"))

        created_at = d.pop("createdAt")

        updated_at = d.pop("updatedAt")

        onboarding = SubmitKycStep5Response200CompanyOnboarding.from_dict(
            d.pop("onboarding")
        )

        field_links = SubmitKycStep5Response200CompanyLinks.from_dict(d.pop("_links"))

        def _parse_review_due_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        review_due_at = _parse_review_due_at(d.pop("reviewDueAt", UNSET))

        def _parse_status_reason(
            data: object,
        ) -> None | SubmitKycStep5Response200CompanyStatusReasonType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                status_reason_type_0 = (
                    SubmitKycStep5Response200CompanyStatusReasonType0.from_dict(data)
                )

                return status_reason_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None | SubmitKycStep5Response200CompanyStatusReasonType0 | Unset, data
            )

        status_reason = _parse_status_reason(d.pop("statusReason", UNSET))

        payment_groups_blocked = d.pop("paymentGroupsBlocked", UNSET)

        def _parse_corporate_cnae(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corporate_cnae = _parse_corporate_cnae(d.pop("corporateCnae", UNSET))

        def _parse_corporate_open_date(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corporate_open_date = _parse_corporate_open_date(
            d.pop("corporateOpenDate", UNSET)
        )

        def _parse_legal_representative(
            data: object,
        ) -> None | SubmitKycStep5Response200CompanyLegalRepresentativeType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                legal_representative_type_0 = (
                    SubmitKycStep5Response200CompanyLegalRepresentativeType0.from_dict(
                        data
                    )
                )

                return legal_representative_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None | SubmitKycStep5Response200CompanyLegalRepresentativeType0 | Unset,
                data,
            )

        legal_representative = _parse_legal_representative(
            d.pop("legalRepresentative", UNSET)
        )

        _team_managers = d.pop("teamManagers", UNSET)
        team_managers: (
            list[SubmitKycStep5Response200CompanyTeamManagersItem] | Unset
        ) = UNSET
        if _team_managers is not UNSET:
            team_managers = []
            for team_managers_item_data in _team_managers:
                team_managers_item = (
                    SubmitKycStep5Response200CompanyTeamManagersItem.from_dict(
                        team_managers_item_data
                    )
                )

                team_managers.append(team_managers_item)

        submit_kyc_step_5_response_200_company = cls(
            id=id,
            name=name,
            logo=logo,
            legal_business_name=legal_business_name,
            email=email,
            cellphone=cellphone,
            document=document,
            document_type=document_type,
            country=country,
            website=website,
            description=description,
            referrer=referrer,
            revenue=revenue,
            monthly_billing_estimate=monthly_billing_estimate,
            softdescriptor=softdescriptor,
            mcc=mcc,
            status=status,
            created_at=created_at,
            updated_at=updated_at,
            onboarding=onboarding,
            field_links=field_links,
            review_due_at=review_due_at,
            status_reason=status_reason,
            payment_groups_blocked=payment_groups_blocked,
            corporate_cnae=corporate_cnae,
            corporate_open_date=corporate_open_date,
            legal_representative=legal_representative,
            team_managers=team_managers,
        )

        return submit_kyc_step_5_response_200_company

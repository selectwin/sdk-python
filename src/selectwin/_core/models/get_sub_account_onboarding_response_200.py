from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.get_sub_account_onboarding_response_200_documents import (
        GetSubAccountOnboardingResponse200Documents,
    )
    from ..models.get_sub_account_onboarding_response_200_last_status_change_type_0 import (
        GetSubAccountOnboardingResponse200LastStatusChangeType0,
    )
    from ..models.get_sub_account_onboarding_response_200_onboarding import (
        GetSubAccountOnboardingResponse200Onboarding,
    )


T = TypeVar("T", bound="GetSubAccountOnboardingResponse200")


@_attrs_define
class GetSubAccountOnboardingResponse200:
    """
    Attributes:
        id (str): Public identifier (bus_…)
        status (None | str): Registration status: `pending`, `analyzing`, `awaiting-documents`, `active`, `disabled`…
        review_due_at (None | str): Until when the review answers; under review, it restarts when a refused document is
            sent again; `null` outside a review.
        onboarding (GetSubAccountOnboardingResponse200Onboarding): Progress of the registration steps.
        documents (GetSubAccountOnboardingResponse200Documents): The KYC documents of the sub-account.
        last_status_change (GetSubAccountOnboardingResponse200LastStatusChangeType0 | None): The last status change;
            `null` when none.
    """

    id: str
    status: None | str
    review_due_at: None | str
    onboarding: GetSubAccountOnboardingResponse200Onboarding
    documents: GetSubAccountOnboardingResponse200Documents
    last_status_change: GetSubAccountOnboardingResponse200LastStatusChangeType0 | None

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_sub_account_onboarding_response_200_last_status_change_type_0 import (
            GetSubAccountOnboardingResponse200LastStatusChangeType0,
        )

        id = self.id

        status: None | str
        status = self.status

        review_due_at: None | str
        review_due_at = self.review_due_at

        onboarding = self.onboarding.to_dict()

        documents = self.documents.to_dict()

        last_status_change: dict[str, Any] | None
        if isinstance(
            self.last_status_change,
            GetSubAccountOnboardingResponse200LastStatusChangeType0,
        ):
            last_status_change = self.last_status_change.to_dict()
        else:
            last_status_change = self.last_status_change

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "status": status,
                "reviewDueAt": review_due_at,
                "onboarding": onboarding,
                "documents": documents,
                "lastStatusChange": last_status_change,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_sub_account_onboarding_response_200_documents import (
            GetSubAccountOnboardingResponse200Documents,
        )
        from ..models.get_sub_account_onboarding_response_200_last_status_change_type_0 import (
            GetSubAccountOnboardingResponse200LastStatusChangeType0,
        )
        from ..models.get_sub_account_onboarding_response_200_onboarding import (
            GetSubAccountOnboardingResponse200Onboarding,
        )

        d = dict(src_dict)
        id = d.pop("id")

        def _parse_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status = _parse_status(d.pop("status"))

        def _parse_review_due_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        review_due_at = _parse_review_due_at(d.pop("reviewDueAt"))

        onboarding = GetSubAccountOnboardingResponse200Onboarding.from_dict(
            d.pop("onboarding")
        )

        documents = GetSubAccountOnboardingResponse200Documents.from_dict(
            d.pop("documents")
        )

        def _parse_last_status_change(
            data: object,
        ) -> GetSubAccountOnboardingResponse200LastStatusChangeType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                last_status_change_type_0 = (
                    GetSubAccountOnboardingResponse200LastStatusChangeType0.from_dict(
                        data
                    )
                )

                return last_status_change_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetSubAccountOnboardingResponse200LastStatusChangeType0 | None, data
            )

        last_status_change = _parse_last_status_change(d.pop("lastStatusChange"))

        get_sub_account_onboarding_response_200 = cls(
            id=id,
            status=status,
            review_due_at=review_due_at,
            onboarding=onboarding,
            documents=documents,
            last_status_change=last_status_change,
        )

        return get_sub_account_onboarding_response_200

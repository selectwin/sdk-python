from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.preview_kyc_link_response_200_environment import (
    PreviewKycLinkResponse200Environment,
)

if TYPE_CHECKING:
    from ..models.preview_kyc_link_response_200_requested_by_type_0 import (
        PreviewKycLinkResponse200RequestedByType0,
    )


T = TypeVar("T", bound="PreviewKycLinkResponse200")


@_attrs_define
class PreviewKycLinkResponse200:
    """
    Attributes:
        company_name (None | str): Name of the sub-account, for the form header.
        expires_at (str): When the link expires.
        requested_by (None | PreviewKycLinkResponse200RequestedByType0): The platform that asked for the documents;
            `null` when it has no name.
        environment (PreviewKycLinkResponse200Environment): The sub-account this link fills: `live` is a real account,
            reviewed by Selectwin; `sandbox` is a test sub-account, whose review is simulated (approved as soon as the
            registration is sent) and whose data reaches no provider or analyst.
    """

    company_name: None | str
    expires_at: str
    requested_by: None | PreviewKycLinkResponse200RequestedByType0
    environment: PreviewKycLinkResponse200Environment

    def to_dict(self) -> dict[str, Any]:
        from ..models.preview_kyc_link_response_200_requested_by_type_0 import (
            PreviewKycLinkResponse200RequestedByType0,
        )

        company_name: None | str
        company_name = self.company_name

        expires_at = self.expires_at

        requested_by: dict[str, Any] | None
        if isinstance(self.requested_by, PreviewKycLinkResponse200RequestedByType0):
            requested_by = self.requested_by.to_dict()
        else:
            requested_by = self.requested_by

        environment = self.environment.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "companyName": company_name,
                "expiresAt": expires_at,
                "requestedBy": requested_by,
                "environment": environment,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.preview_kyc_link_response_200_requested_by_type_0 import (
            PreviewKycLinkResponse200RequestedByType0,
        )

        d = dict(src_dict)

        def _parse_company_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        company_name = _parse_company_name(d.pop("companyName"))

        expires_at = d.pop("expiresAt")

        def _parse_requested_by(
            data: object,
        ) -> None | PreviewKycLinkResponse200RequestedByType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                requested_by_type_0 = (
                    PreviewKycLinkResponse200RequestedByType0.from_dict(data)
                )

                return requested_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PreviewKycLinkResponse200RequestedByType0, data)

        requested_by = _parse_requested_by(d.pop("requestedBy"))

        environment = PreviewKycLinkResponse200Environment(d.pop("environment"))

        preview_kyc_link_response_200 = cls(
            company_name=company_name,
            expires_at=expires_at,
            requested_by=requested_by,
            environment=environment,
        )

        return preview_kyc_link_response_200

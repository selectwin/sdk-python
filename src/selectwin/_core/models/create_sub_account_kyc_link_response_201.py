from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.create_sub_account_kyc_link_response_201_status import (
    CreateSubAccountKycLinkResponse201Status,
)

T = TypeVar("T", bound="CreateSubAccountKycLinkResponse201")


@_attrs_define
class CreateSubAccountKycLinkResponse201:
    """
    Attributes:
        id (str): Public identifier (kycl_…)
        token (str): The secret token — shown ONCE, here.
        url (str): The onboarding URL to hand to the seller (carries the token).
        expires_at (str): When the link expires.
        status (CreateSubAccountKycLinkResponse201Status): Always `active` on generation.
    """

    id: str
    token: str
    url: str
    expires_at: str
    status: CreateSubAccountKycLinkResponse201Status

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        token = self.token

        url = self.url

        expires_at = self.expires_at

        status = self.status.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "token": token,
                "url": url,
                "expiresAt": expires_at,
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        token = d.pop("token")

        url = d.pop("url")

        expires_at = d.pop("expiresAt")

        status = CreateSubAccountKycLinkResponse201Status(d.pop("status"))

        create_sub_account_kyc_link_response_201 = cls(
            id=id,
            token=token,
            url=url,
            expires_at=expires_at,
            status=status,
        )

        return create_sub_account_kyc_link_response_201

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.request_split_consent_response_201_revoked_by_type_0 import (
    RequestSplitConsentResponse201RevokedByType0,
)
from ..models.request_split_consent_response_201_status import (
    RequestSplitConsentResponse201Status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.request_split_consent_response_201_links import (
        RequestSplitConsentResponse201Links,
    )
    from ..models.request_split_consent_response_201_payer import (
        RequestSplitConsentResponse201Payer,
    )
    from ..models.request_split_consent_response_201_recipient import (
        RequestSplitConsentResponse201Recipient,
    )


T = TypeVar("T", bound="RequestSplitConsentResponse201")


@_attrs_define
class RequestSplitConsentResponse201:
    """
    Attributes:
        id (str): Public identifier (scc_…)
        status (RequestSplitConsentResponse201Status): `pending` (the payer asked and the recipient has not granted it
            yet), `active` (the payer may name the recipient in a split) or `revoked`.
        payer (RequestSplitConsentResponse201Payer): The account that names the recipient in a split.
        recipient (RequestSplitConsentResponse201Recipient): The account that receives the split share.
        created_at (str):
        responded_at (None | str):
        revoked_at (None | str):
        revoked_by (None | RequestSplitConsentResponse201RevokedByType0 | Unset):
        field_links (RequestSplitConsentResponse201Links | Unset):
    """

    id: str
    status: RequestSplitConsentResponse201Status
    payer: RequestSplitConsentResponse201Payer
    recipient: RequestSplitConsentResponse201Recipient
    created_at: str
    responded_at: None | str
    revoked_at: None | str
    revoked_by: None | RequestSplitConsentResponse201RevokedByType0 | Unset = UNSET
    field_links: RequestSplitConsentResponse201Links | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        status = self.status.value

        payer = self.payer.to_dict()

        recipient = self.recipient.to_dict()

        created_at = self.created_at

        responded_at: None | str
        responded_at = self.responded_at

        revoked_at: None | str
        revoked_at = self.revoked_at

        revoked_by: None | str | Unset
        if isinstance(self.revoked_by, Unset):
            revoked_by = UNSET
        elif isinstance(self.revoked_by, RequestSplitConsentResponse201RevokedByType0):
            revoked_by = self.revoked_by.value
        else:
            revoked_by = self.revoked_by

        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "status": status,
                "payer": payer,
                "recipient": recipient,
                "createdAt": created_at,
                "respondedAt": responded_at,
                "revokedAt": revoked_at,
            }
        )
        if revoked_by is not UNSET:
            field_dict["revokedBy"] = revoked_by
        if field_links is not UNSET:
            field_dict["_links"] = field_links

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.request_split_consent_response_201_links import (
            RequestSplitConsentResponse201Links,
        )
        from ..models.request_split_consent_response_201_payer import (
            RequestSplitConsentResponse201Payer,
        )
        from ..models.request_split_consent_response_201_recipient import (
            RequestSplitConsentResponse201Recipient,
        )

        d = dict(src_dict)
        id = d.pop("id")

        status = RequestSplitConsentResponse201Status(d.pop("status"))

        payer = RequestSplitConsentResponse201Payer.from_dict(d.pop("payer"))

        recipient = RequestSplitConsentResponse201Recipient.from_dict(
            d.pop("recipient")
        )

        created_at = d.pop("createdAt")

        def _parse_responded_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        responded_at = _parse_responded_at(d.pop("respondedAt"))

        def _parse_revoked_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        revoked_at = _parse_revoked_at(d.pop("revokedAt"))

        def _parse_revoked_by(
            data: object,
        ) -> None | RequestSplitConsentResponse201RevokedByType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                revoked_by_type_0 = RequestSplitConsentResponse201RevokedByType0(data)

                return revoked_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None | RequestSplitConsentResponse201RevokedByType0 | Unset, data
            )

        revoked_by = _parse_revoked_by(d.pop("revokedBy", UNSET))

        _field_links = d.pop("_links", UNSET)
        field_links: RequestSplitConsentResponse201Links | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = RequestSplitConsentResponse201Links.from_dict(_field_links)

        request_split_consent_response_201 = cls(
            id=id,
            status=status,
            payer=payer,
            recipient=recipient,
            created_at=created_at,
            responded_at=responded_at,
            revoked_at=revoked_at,
            revoked_by=revoked_by,
            field_links=field_links,
        )

        return request_split_consent_response_201

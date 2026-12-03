from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.get_kyc_document_types_response_200_accepted_item import (
    GetKycDocumentTypesResponse200AcceptedItem,
)
from ..models.get_kyc_document_types_response_200_allowed_item import (
    GetKycDocumentTypesResponse200AllowedItem,
)
from ..models.get_kyc_document_types_response_200_invite_unlockable_item import (
    GetKycDocumentTypesResponse200InviteUnlockableItem,
)

if TYPE_CHECKING:
    from ..models.get_kyc_document_types_response_200_redeemed_invite_type_0 import (
        GetKycDocumentTypesResponse200RedeemedInviteType0,
    )


T = TypeVar("T", bound="GetKycDocumentTypesResponse200")


@_attrs_define
class GetKycDocumentTypesResponse200:
    """
    Attributes:
        allowed (list[GetKycDocumentTypesResponse200AllowedItem]): What the company can choose NOW in step 1: the open
            types plus what it has unlocked.
        accepted (list[GetKycDocumentTypesResponse200AcceptedItem]): The document types open for sign-up on the
            platform.
        invite_unlockable (list[GetKycDocumentTypesResponse200InviteUnlockableItem]): Document types closed for sign-up
            but unlockable with an invite code.
        redeemed_invite (GetKycDocumentTypesResponse200RedeemedInviteType0 | None): The invite the company has redeemed;
            `null` when none.
    """

    allowed: list[GetKycDocumentTypesResponse200AllowedItem]
    accepted: list[GetKycDocumentTypesResponse200AcceptedItem]
    invite_unlockable: list[GetKycDocumentTypesResponse200InviteUnlockableItem]
    redeemed_invite: GetKycDocumentTypesResponse200RedeemedInviteType0 | None

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_kyc_document_types_response_200_redeemed_invite_type_0 import (
            GetKycDocumentTypesResponse200RedeemedInviteType0,
        )

        allowed = []
        for allowed_item_data in self.allowed:
            allowed_item = allowed_item_data.value
            allowed.append(allowed_item)

        accepted = []
        for accepted_item_data in self.accepted:
            accepted_item = accepted_item_data.value
            accepted.append(accepted_item)

        invite_unlockable = []
        for invite_unlockable_item_data in self.invite_unlockable:
            invite_unlockable_item = invite_unlockable_item_data.value
            invite_unlockable.append(invite_unlockable_item)

        redeemed_invite: dict[str, Any] | None
        if isinstance(
            self.redeemed_invite, GetKycDocumentTypesResponse200RedeemedInviteType0
        ):
            redeemed_invite = self.redeemed_invite.to_dict()
        else:
            redeemed_invite = self.redeemed_invite

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "allowed": allowed,
                "accepted": accepted,
                "inviteUnlockable": invite_unlockable,
                "redeemedInvite": redeemed_invite,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_kyc_document_types_response_200_redeemed_invite_type_0 import (
            GetKycDocumentTypesResponse200RedeemedInviteType0,
        )

        d = dict(src_dict)
        allowed = []
        _allowed = d.pop("allowed")
        for allowed_item_data in _allowed:
            allowed_item = GetKycDocumentTypesResponse200AllowedItem(allowed_item_data)

            allowed.append(allowed_item)

        accepted = []
        _accepted = d.pop("accepted")
        for accepted_item_data in _accepted:
            accepted_item = GetKycDocumentTypesResponse200AcceptedItem(
                accepted_item_data
            )

            accepted.append(accepted_item)

        invite_unlockable = []
        _invite_unlockable = d.pop("inviteUnlockable")
        for invite_unlockable_item_data in _invite_unlockable:
            invite_unlockable_item = GetKycDocumentTypesResponse200InviteUnlockableItem(
                invite_unlockable_item_data
            )

            invite_unlockable.append(invite_unlockable_item)

        def _parse_redeemed_invite(
            data: object,
        ) -> GetKycDocumentTypesResponse200RedeemedInviteType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                redeemed_invite_type_0 = (
                    GetKycDocumentTypesResponse200RedeemedInviteType0.from_dict(data)
                )

                return redeemed_invite_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetKycDocumentTypesResponse200RedeemedInviteType0 | None, data)

        redeemed_invite = _parse_redeemed_invite(d.pop("redeemedInvite"))

        get_kyc_document_types_response_200 = cls(
            allowed=allowed,
            accepted=accepted,
            invite_unlockable=invite_unlockable,
            redeemed_invite=redeemed_invite,
        )

        return get_kyc_document_types_response_200

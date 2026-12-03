from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="ListDisputesResponse200DataItemEvidence")


@_attrs_define
class ListDisputesResponse200DataItemEvidence:
    """Which kinds of document were already attached (their presence, not their content).

    Attributes:
        delivery_proof (bool):
        shipment_proof (bool):
        delivery_receipts (bool):
        fiscal_documents (bool):
        communication_proof (bool):
    """

    delivery_proof: bool
    shipment_proof: bool
    delivery_receipts: bool
    fiscal_documents: bool
    communication_proof: bool

    def to_dict(self) -> dict[str, Any]:
        delivery_proof = self.delivery_proof

        shipment_proof = self.shipment_proof

        delivery_receipts = self.delivery_receipts

        fiscal_documents = self.fiscal_documents

        communication_proof = self.communication_proof

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "deliveryProof": delivery_proof,
                "shipmentProof": shipment_proof,
                "deliveryReceipts": delivery_receipts,
                "fiscalDocuments": fiscal_documents,
                "communicationProof": communication_proof,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        delivery_proof = d.pop("deliveryProof")

        shipment_proof = d.pop("shipmentProof")

        delivery_receipts = d.pop("deliveryReceipts")

        fiscal_documents = d.pop("fiscalDocuments")

        communication_proof = d.pop("communicationProof")

        list_disputes_response_200_data_item_evidence = cls(
            delivery_proof=delivery_proof,
            shipment_proof=shipment_proof,
            delivery_receipts=delivery_receipts,
            fiscal_documents=fiscal_documents,
            communication_proof=communication_proof,
        )

        return list_disputes_response_200_data_item_evidence

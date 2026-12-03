from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.create_product_body_variants_item_fiscal_type_0_kind import (
    CreateProductBodyVariantsItemFiscalType0Kind,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateProductBodyVariantsItemFiscalType0")


@_attrs_define
class CreateProductBodyVariantsItemFiscalType0:
    """Fiscal profile: what the invoicing app sends to your issuer when a sale becomes an invoice. Everything optional —
    what is missing comes from the app defaults.

        Attributes:
            kind (CreateProductBodyVariantsItemFiscalType0Kind | Unset): `service` issues an NFS-e, `goods` an NF-e.
                Omitted: a `physical` product is goods, the others are a service.
            ncm (str | Unset): NCM code, 8 digits (goods).
            cest (str | Unset): CEST code, 7 digits (goods under tax substitution).
            gtin (str | Unset): GTIN/EAN — 8, 12, 13 or 14 digits.
            origin (int | Unset): Origin of the goods (ICMS table A, 0–8; 0 = domestic).
            unit (str | Unset): Commercial unit (UN, KG, CX…).
            c_class_trib (str | Unset): IBS/CBS tax classification (cClassTrib, 6 digits).
            service_code (str | Unset): Item of the LC 116 service list (`01.07` or `0107`).
            city_service_code (str | Unset): Service code at your city hall.
            nbs (str | Unset): NBS code, 9 digits (services).
    """

    kind: CreateProductBodyVariantsItemFiscalType0Kind | Unset = UNSET
    ncm: str | Unset = UNSET
    cest: str | Unset = UNSET
    gtin: str | Unset = UNSET
    origin: int | Unset = UNSET
    unit: str | Unset = UNSET
    c_class_trib: str | Unset = UNSET
    service_code: str | Unset = UNSET
    city_service_code: str | Unset = UNSET
    nbs: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value

        ncm = self.ncm

        cest = self.cest

        gtin = self.gtin

        origin = self.origin

        unit = self.unit

        c_class_trib = self.c_class_trib

        service_code = self.service_code

        city_service_code = self.city_service_code

        nbs = self.nbs

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if kind is not UNSET:
            field_dict["kind"] = kind
        if ncm is not UNSET:
            field_dict["ncm"] = ncm
        if cest is not UNSET:
            field_dict["cest"] = cest
        if gtin is not UNSET:
            field_dict["gtin"] = gtin
        if origin is not UNSET:
            field_dict["origin"] = origin
        if unit is not UNSET:
            field_dict["unit"] = unit
        if c_class_trib is not UNSET:
            field_dict["cClassTrib"] = c_class_trib
        if service_code is not UNSET:
            field_dict["serviceCode"] = service_code
        if city_service_code is not UNSET:
            field_dict["cityServiceCode"] = city_service_code
        if nbs is not UNSET:
            field_dict["nbs"] = nbs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _kind = d.pop("kind", UNSET)
        kind: CreateProductBodyVariantsItemFiscalType0Kind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = CreateProductBodyVariantsItemFiscalType0Kind(_kind)

        ncm = d.pop("ncm", UNSET)

        cest = d.pop("cest", UNSET)

        gtin = d.pop("gtin", UNSET)

        origin = d.pop("origin", UNSET)

        unit = d.pop("unit", UNSET)

        c_class_trib = d.pop("cClassTrib", UNSET)

        service_code = d.pop("serviceCode", UNSET)

        city_service_code = d.pop("cityServiceCode", UNSET)

        nbs = d.pop("nbs", UNSET)

        create_product_body_variants_item_fiscal_type_0 = cls(
            kind=kind,
            ncm=ncm,
            cest=cest,
            gtin=gtin,
            origin=origin,
            unit=unit,
            c_class_trib=c_class_trib,
            service_code=service_code,
            city_service_code=city_service_code,
            nbs=nbs,
        )

        return create_product_body_variants_item_fiscal_type_0

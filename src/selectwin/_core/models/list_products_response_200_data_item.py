from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.list_products_response_200_data_item_type import (
    ListProductsResponse200DataItemType,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.list_products_response_200_data_item_fiscal_type_0 import (
        ListProductsResponse200DataItemFiscalType0,
    )
    from ..models.list_products_response_200_data_item_images_type_0_item_type_1 import (
        ListProductsResponse200DataItemImagesType0ItemType1,
    )
    from ..models.list_products_response_200_data_item_variants_item import (
        ListProductsResponse200DataItemVariantsItem,
    )


T = TypeVar("T", bound="ListProductsResponse200DataItem")


@_attrs_define
class ListProductsResponse200DataItem:
    """
    Attributes:
        id (str): Public identifier (prd_/pro_…)
        name (str): Product name.
        slug (None | str): Slug, derived from the name.
        sales_page (None | str): URL of the sales page; `null` when none.
        description (None | str): Description; `null` when none.
        language (None | str): Language of the product.
        enabled (bool): Whether the product is on sale.
        taken_down (bool): Whether Selectwin took this product off sale. While `true`, the product and its variants do
            not sell and cannot be changed or deleted; only Selectwin lifts it.
        sales_qty (int | None): Number of sales of the product; `null` when unknown.
        type_ (ListProductsResponse200DataItemType): `physical`, `digital` or `other`.
        category (str): Category.
        external_reference (None | str): Your own identifier for the product; `null` when none.
        warranty_days (int): Warranty offered to the buyer, in days.
        images (list[ListProductsResponse200DataItemImagesType0ItemType1 | str] | None): Image URLs; `null` when none.
        fiscal (ListProductsResponse200DataItemFiscalType0 | None): Fiscal profile of the product; `null` when none.
        created_at (str): When the resource was created (ISO 8601, UTC).
        updated_at (str): When the resource was last updated (ISO 8601, UTC).
        variants (list[ListProductsResponse200DataItemVariantsItem]): The variants of the product.
        image_asset_ids (Any | None | Unset): Ids of the image assets; `null` when none.
    """

    id: str
    name: str
    slug: None | str
    sales_page: None | str
    description: None | str
    language: None | str
    enabled: bool
    taken_down: bool
    sales_qty: int | None
    type_: ListProductsResponse200DataItemType
    category: str
    external_reference: None | str
    warranty_days: int
    images: list[ListProductsResponse200DataItemImagesType0ItemType1 | str] | None
    fiscal: ListProductsResponse200DataItemFiscalType0 | None
    created_at: str
    updated_at: str
    variants: list[ListProductsResponse200DataItemVariantsItem]
    image_asset_ids: Any | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.list_products_response_200_data_item_fiscal_type_0 import (
            ListProductsResponse200DataItemFiscalType0,
        )
        from ..models.list_products_response_200_data_item_images_type_0_item_type_1 import (
            ListProductsResponse200DataItemImagesType0ItemType1,
        )

        id = self.id

        name = self.name

        slug: None | str
        slug = self.slug

        sales_page: None | str
        sales_page = self.sales_page

        description: None | str
        description = self.description

        language: None | str
        language = self.language

        enabled = self.enabled

        taken_down = self.taken_down

        sales_qty: int | None
        sales_qty = self.sales_qty

        type_ = self.type_.value

        category = self.category

        external_reference: None | str
        external_reference = self.external_reference

        warranty_days = self.warranty_days

        images: list[dict[str, Any] | str] | None
        if isinstance(self.images, list):
            images = []
            for images_type_0_item_data in self.images:
                images_type_0_item: dict[str, Any] | str
                if isinstance(
                    images_type_0_item_data,
                    ListProductsResponse200DataItemImagesType0ItemType1,
                ):
                    images_type_0_item = images_type_0_item_data.to_dict()
                else:
                    images_type_0_item = images_type_0_item_data
                images.append(images_type_0_item)

        else:
            images = self.images

        fiscal: dict[str, Any] | None
        if isinstance(self.fiscal, ListProductsResponse200DataItemFiscalType0):
            fiscal = self.fiscal.to_dict()
        else:
            fiscal = self.fiscal

        created_at = self.created_at

        updated_at = self.updated_at

        variants = []
        for variants_item_data in self.variants:
            variants_item = variants_item_data.to_dict()
            variants.append(variants_item)

        image_asset_ids: Any | None | Unset
        if isinstance(self.image_asset_ids, Unset):
            image_asset_ids = UNSET
        else:
            image_asset_ids = self.image_asset_ids

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "slug": slug,
                "salesPage": sales_page,
                "description": description,
                "language": language,
                "enabled": enabled,
                "takenDown": taken_down,
                "salesQty": sales_qty,
                "type": type_,
                "category": category,
                "externalReference": external_reference,
                "warrantyDays": warranty_days,
                "images": images,
                "fiscal": fiscal,
                "createdAt": created_at,
                "updatedAt": updated_at,
                "variants": variants,
            }
        )
        if image_asset_ids is not UNSET:
            field_dict["imageAssetIds"] = image_asset_ids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_products_response_200_data_item_fiscal_type_0 import (
            ListProductsResponse200DataItemFiscalType0,
        )
        from ..models.list_products_response_200_data_item_images_type_0_item_type_1 import (
            ListProductsResponse200DataItemImagesType0ItemType1,
        )
        from ..models.list_products_response_200_data_item_variants_item import (
            ListProductsResponse200DataItemVariantsItem,
        )

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        def _parse_slug(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        slug = _parse_slug(d.pop("slug"))

        def _parse_sales_page(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        sales_page = _parse_sales_page(d.pop("salesPage"))

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        def _parse_language(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        language = _parse_language(d.pop("language"))

        enabled = d.pop("enabled")

        taken_down = d.pop("takenDown")

        def _parse_sales_qty(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        sales_qty = _parse_sales_qty(d.pop("salesQty"))

        type_ = ListProductsResponse200DataItemType(d.pop("type"))

        category = d.pop("category")

        def _parse_external_reference(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_reference = _parse_external_reference(d.pop("externalReference"))

        warranty_days = d.pop("warrantyDays")

        def _parse_images(
            data: object,
        ) -> list[ListProductsResponse200DataItemImagesType0ItemType1 | str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                images_type_0 = []
                _images_type_0 = data
                for images_type_0_item_data in _images_type_0:

                    def _parse_images_type_0_item(
                        data: object,
                    ) -> ListProductsResponse200DataItemImagesType0ItemType1 | str:
                        try:
                            if not isinstance(data, dict):
                                raise TypeError()
                            images_type_0_item_type_1 = ListProductsResponse200DataItemImagesType0ItemType1.from_dict(
                                data
                            )

                            return images_type_0_item_type_1
                        except (TypeError, ValueError, AttributeError, KeyError):
                            pass
                        return cast(
                            ListProductsResponse200DataItemImagesType0ItemType1 | str,
                            data,
                        )

                    images_type_0_item = _parse_images_type_0_item(
                        images_type_0_item_data
                    )

                    images_type_0.append(images_type_0_item)

                return images_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[ListProductsResponse200DataItemImagesType0ItemType1 | str] | None,
                data,
            )

        images = _parse_images(d.pop("images"))

        def _parse_fiscal(
            data: object,
        ) -> ListProductsResponse200DataItemFiscalType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                fiscal_type_0 = ListProductsResponse200DataItemFiscalType0.from_dict(
                    data
                )

                return fiscal_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ListProductsResponse200DataItemFiscalType0 | None, data)

        fiscal = _parse_fiscal(d.pop("fiscal"))

        created_at = d.pop("createdAt")

        updated_at = d.pop("updatedAt")

        variants = []
        _variants = d.pop("variants")
        for variants_item_data in _variants:
            variants_item = ListProductsResponse200DataItemVariantsItem.from_dict(
                variants_item_data
            )

            variants.append(variants_item)

        def _parse_image_asset_ids(data: object) -> Any | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Any | None | Unset, data)

        image_asset_ids = _parse_image_asset_ids(d.pop("imageAssetIds", UNSET))

        list_products_response_200_data_item = cls(
            id=id,
            name=name,
            slug=slug,
            sales_page=sales_page,
            description=description,
            language=language,
            enabled=enabled,
            taken_down=taken_down,
            sales_qty=sales_qty,
            type_=type_,
            category=category,
            external_reference=external_reference,
            warranty_days=warranty_days,
            images=images,
            fiscal=fiscal,
            created_at=created_at,
            updated_at=updated_at,
            variants=variants,
            image_asset_ids=image_asset_ids,
        )

        return list_products_response_200_data_item

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.test_checkout_payment_link_response_200_resource import (
    TestCheckoutPaymentLinkResponse200Resource,
)

if TYPE_CHECKING:
    from ..models.test_checkout_payment_link_response_200_items_item import (
        TestCheckoutPaymentLinkResponse200ItemsItem,
    )
    from ..models.test_checkout_payment_link_response_200_link import (
        TestCheckoutPaymentLinkResponse200Link,
    )
    from ..models.test_checkout_payment_link_response_200_warnings_item import (
        TestCheckoutPaymentLinkResponse200WarningsItem,
    )


T = TypeVar("T", bound="TestCheckoutPaymentLinkResponse200")


@_attrs_define
class TestCheckoutPaymentLinkResponse200:
    """
    Attributes:
        resource (TestCheckoutPaymentLinkResponse200Resource): Always `checkout-paymentLinkTest`.
        live_link_id (str): The production link this test link mirrors.
        created (bool): `true` on the first test of this link; `false` when the test link already existed and was
            refreshed (same URL).
        link (TestCheckoutPaymentLinkResponse200Link): The sandbox test link.
        items (list[TestCheckoutPaymentLinkResponse200ItemsItem]): The lines of the test link.
        warnings (list[TestCheckoutPaymentLinkResponse200WarningsItem]): What did not carry over from production to the
            test link.
    """

    resource: TestCheckoutPaymentLinkResponse200Resource
    live_link_id: str
    created: bool
    link: TestCheckoutPaymentLinkResponse200Link
    items: list[TestCheckoutPaymentLinkResponse200ItemsItem]
    warnings: list[TestCheckoutPaymentLinkResponse200WarningsItem]

    def to_dict(self) -> dict[str, Any]:
        resource = self.resource.value

        live_link_id = self.live_link_id

        created = self.created

        link = self.link.to_dict()

        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        warnings = []
        for warnings_item_data in self.warnings:
            warnings_item = warnings_item_data.to_dict()
            warnings.append(warnings_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "resource": resource,
                "liveLinkId": live_link_id,
                "created": created,
                "link": link,
                "items": items,
                "warnings": warnings,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.test_checkout_payment_link_response_200_items_item import (
            TestCheckoutPaymentLinkResponse200ItemsItem,
        )
        from ..models.test_checkout_payment_link_response_200_link import (
            TestCheckoutPaymentLinkResponse200Link,
        )
        from ..models.test_checkout_payment_link_response_200_warnings_item import (
            TestCheckoutPaymentLinkResponse200WarningsItem,
        )

        d = dict(src_dict)
        resource = TestCheckoutPaymentLinkResponse200Resource(d.pop("resource"))

        live_link_id = d.pop("liveLinkId")

        created = d.pop("created")

        link = TestCheckoutPaymentLinkResponse200Link.from_dict(d.pop("link"))

        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = TestCheckoutPaymentLinkResponse200ItemsItem.from_dict(
                items_item_data
            )

            items.append(items_item)

        warnings = []
        _warnings = d.pop("warnings")
        for warnings_item_data in _warnings:
            warnings_item = TestCheckoutPaymentLinkResponse200WarningsItem.from_dict(
                warnings_item_data
            )

            warnings.append(warnings_item)

        test_checkout_payment_link_response_200 = cls(
            resource=resource,
            live_link_id=live_link_id,
            created=created,
            link=link,
            items=items,
            warnings=warnings,
        )

        return test_checkout_payment_link_response_200

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="UtilsRulesOfRecurrenciesResponse200DataFrequencyCount")


@_attrs_define
class UtilsRulesOfRecurrenciesResponse200DataFrequencyCount:
    """Allowed range of units per cycle.

    Attributes:
        min_ (int): Minimum.
        max_ (int): Maximum.
    """

    min_: int
    max_: int

    def to_dict(self) -> dict[str, Any]:
        min_ = self.min_

        max_ = self.max_

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "min": min_,
                "max": max_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        min_ = d.pop("min")

        max_ = d.pop("max")

        utils_rules_of_recurrencies_response_200_data_frequency_count = cls(
            min_=min_,
            max_=max_,
        )

        return utils_rules_of_recurrencies_response_200_data_frequency_count

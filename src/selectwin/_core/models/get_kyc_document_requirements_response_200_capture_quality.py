from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="GetKycDocumentRequirementsResponse200CaptureQuality")


@_attrs_define
class GetKycDocumentRequirementsResponse200CaptureQuality:
    """The bar a photo of a document should clear — so the screen can warn while the person can still take it again.
    Advisory: a photo below it is still accepted.

        Attributes:
            min_short_side (int): Minimum length of the shorter side of the original image, in pixels.
            detail_side (int): Side of the square the greyscale image is scaled down to fit (never up) before sharpness and
                exposure are measured, in pixels.
            min_sharpness (float): Minimum sharpness: the variance of the 4-neighbour Laplacian over the interior of the
                scaled image.
            min_mean_brightness (float): Minimum mean grey level (0–255).
            max_mean_brightness (float): Maximum mean grey level (0–255).
            dark_level (int): Grey level at or below which a pixel counts as dark.
            bright_level (int): Grey level at or above which a pixel counts as bright.
            max_dark_fraction (float): Maximum fraction of dark pixels (0–1).
            max_bright_fraction (float): Maximum fraction of bright pixels (0–1).
    """

    min_short_side: int
    detail_side: int
    min_sharpness: float
    min_mean_brightness: float
    max_mean_brightness: float
    dark_level: int
    bright_level: int
    max_dark_fraction: float
    max_bright_fraction: float

    def to_dict(self) -> dict[str, Any]:
        min_short_side = self.min_short_side

        detail_side = self.detail_side

        min_sharpness = self.min_sharpness

        min_mean_brightness = self.min_mean_brightness

        max_mean_brightness = self.max_mean_brightness

        dark_level = self.dark_level

        bright_level = self.bright_level

        max_dark_fraction = self.max_dark_fraction

        max_bright_fraction = self.max_bright_fraction

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "minShortSide": min_short_side,
                "detailSide": detail_side,
                "minSharpness": min_sharpness,
                "minMeanBrightness": min_mean_brightness,
                "maxMeanBrightness": max_mean_brightness,
                "darkLevel": dark_level,
                "brightLevel": bright_level,
                "maxDarkFraction": max_dark_fraction,
                "maxBrightFraction": max_bright_fraction,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        min_short_side = d.pop("minShortSide")

        detail_side = d.pop("detailSide")

        min_sharpness = d.pop("minSharpness")

        min_mean_brightness = d.pop("minMeanBrightness")

        max_mean_brightness = d.pop("maxMeanBrightness")

        dark_level = d.pop("darkLevel")

        bright_level = d.pop("brightLevel")

        max_dark_fraction = d.pop("maxDarkFraction")

        max_bright_fraction = d.pop("maxBrightFraction")

        get_kyc_document_requirements_response_200_capture_quality = cls(
            min_short_side=min_short_side,
            detail_side=detail_side,
            min_sharpness=min_sharpness,
            min_mean_brightness=min_mean_brightness,
            max_mean_brightness=max_mean_brightness,
            dark_level=dark_level,
            bright_level=bright_level,
            max_dark_fraction=max_dark_fraction,
            max_bright_fraction=max_bright_fraction,
        )

        return get_kyc_document_requirements_response_200_capture_quality

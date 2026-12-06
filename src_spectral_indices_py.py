"""Vegetation health and water stress indices for multispectral and RGB drone imagery."""

import numpy as np
import rasterio


def compute_ndvi(nir_band: np.ndarray, red_band: np.ndarray) -> np.ndarray:
    """Compute Normalized Difference Vegetation Index (NDVI)."""
    nir = nir_band.astype(np.float32)
    red = red_band.astype(np.float32)
    denom = nir + red
    return np.where(denom == 0, np.nan, (nir - red) / denom)


def compute_ndwi(green_band: np.ndarray, nir_band: np.ndarray) -> np.ndarray:
    """Compute Normalized Difference Water Index (McFeeters NDWI) for moisture stress."""
    green = green_band.astype(np.float32)
    nir = nir_band.astype(np.float32)
    denom = green + nir
    return np.where(denom == 0, np.nan, (green - nir) / denom)


def compute_rgb_vari(orthomosaic_path: str, output_path: str | None = None) -> dict:
    """
    Compute Visible Atmospherically Resistant Index (VARI) from standard RGB drone imagery.
    Useful when multispectral sensors are unavailable in low-cost field deployments.
    """
    with rasterio.open(orthomosaic_path) as src:
        red = src.read(1).astype(np.float32)
        green = src.read(2).astype(np.float32)
        blue = src.read(3).astype(np.float32)
        profile = src.profile.copy()

    denom = green + red - blue
    vari = np.where(denom == 0, np.nan, (green - red) / denom)
    vari = np.clip(vari, -1.0, 1.0)

    if output_path:
        profile.update(dtype=rasterio.float32, count=1, nodata=np.nan)
        with rasterio.open(output_path, "w", **profile) as dst:
            dst.write(vari, 1)

    return {
        "mean_vari": round(float(np.nanmean(vari)), 4),
        "stressed_vegetation_pct": round(float(np.nanmean(vari < 0.05) * 100), 2),
    }
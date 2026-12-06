"""Hydrological terrain analysis from drone Digital Elevation Models (DEMs)."""

import numpy as np
import rasterio


def analyze_terrain_slope(dem_path: str, output_path: str | None = None) -> dict:
    """
    Calculate terrain slope in degrees from a GeoTIFF DEM and classify zones
    for water retention (e.g., contour trenches, retention basins) vs. high runoff.

    Classes:
        1: Flat / Low slope (< 5 deg) - High infiltration / retention basin candidate
        2: Moderate slope (5 - 15 deg) - Suitable for contour trenching / swales
        3: Steep slope (> 15 deg) - High runoff / erosion risk
    """
    with rasterio.open(dem_path) as src:
        dem = src.read(1).astype(np.float32)
        profile = src.profile.copy()
        res_x, res_y = src.res

        if src.nodata is not None:
            dem = np.where(dem == src.nodata, np.nan, dem)

    dz_dy, dz_dx = np.gradient(dem, res_y, res_x)
    slope_rad = np.arctan(np.sqrt(dz_dx**2 + dz_dy**2))
    slope_deg = np.degrees(slope_rad)

    classes = np.zeros_like(slope_deg, dtype=np.uint8)
    classes[slope_deg < 5.0] = 1
    classes[(slope_deg >= 5.0) & (slope_deg <= 15.0)] = 2
    classes[slope_deg > 15.0] = 3
    classes[np.isnan(slope_deg)] = 0

    if output_path:
        profile.update(dtype=rasterio.uint8, count=1, nodata=0)
        with rasterio.open(output_path, "w", **profile) as dst:
            dst.write(classes, 1)

    valid_pixels = np.sum(classes > 0)
    if valid_pixels == 0:
        return {"error": "No valid elevation pixels found in DEM."}

    return {
        "mean_slope_deg": round(float(np.nanmean(slope_deg)), 2),
        "flat_retention_pct": round(float(np.sum(classes == 1) / valid_pixels * 100), 2),
        "moderate_swale_pct": round(float(np.sum(classes == 2) / valid_pixels * 100), 2),
        "steep_runoff_pct": round(float(np.sum(classes == 3) / valid_pixels * 100), 2),
    }
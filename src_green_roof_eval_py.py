"""Green roof suitability and rainwater harvesting potential estimator."""


def estimate_roof_potential(
    area_m2: float,
    roof_slope_deg: float,
    annual_rainfall_mm: float,
    runoff_coefficient: float = 0.85,
    green_roof_retention_rate: float = 0.65,
) -> dict:
    """
    Evaluate rooftop suitability for vegetative green roof installation and estimate
    annual rainwater capture / stormwater retention capacity.

    Args:
        area_m2: Usable rooftop surface area in square meters.
        roof_slope_deg: Average rooftop pitch in degrees derived from drone DEM.
        annual_rainfall_mm: Local average annual precipitation in millimeters.
        runoff_coefficient: Collection efficiency factor (default 0.85).
        green_roof_retention_rate: Fraction of rainfall retained by extensive green roof (0.50-0.75).
    """
    if area_m2 <= 0:
        raise ValueError("Rooftop area must be greater than 0.")

    if roof_slope_deg <= 10.0:
        suitability = "High (Ideal for extensive/semi-intensive green roof)"
        suitable = True
    elif roof_slope_deg <= 20.0:
        suitability = "Moderate (Requires anti-slip/retention grid systems)"
        suitable = True
    else:
        suitability = "Low (Recommended for direct rainwater harvesting cisterns instead)"
        suitable = False

    # 1 mm of rain over 1 m2 equals 1 liter of water
    harvestable_liters_year = area_m2 * annual_rainfall_mm * runoff_coefficient
    retained_by_green_roof_liters = (
        area_m2 * annual_rainfall_mm * green_roof_retention_rate if suitable else 0.0
    )

    return {
        "area_m2": round(area_m2, 2),
        "roof_slope_deg": round(roof_slope_deg, 2),
        "green_roof_suitable": suitable,
        "suitability_assessment": suitability,
        "potential_rainwater_harvest_liters_year": round(harvestable_liters_year, 1),
        "estimated_green_roof_retention_liters_year": round(retained_by_green_roof_liters, 1),
    }
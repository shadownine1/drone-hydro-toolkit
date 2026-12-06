# DroneHydro Toolkit 🚁💧

[!\[License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)
[!\[Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)

**Open-source geospatial workflows for drone-based terrain diagnostics, water scarcity mitigation, and green roof feasibility analysis.**

## Overview

Regions facing severe water scarcity need accessible, low-cost tools to make data-driven decisions on land restoration and urban water retention. **DroneHydro Toolkit** processes standard drone photogrammetry outputs—Digital Elevation Models (DEMs) and RGB/multispectral orthomosaics—to help engineers, municipalities, and agricultural communities:

1. **Diagnose Terrain \& Water Stress:** Identify soil moisture deficits, surface runoff pathways, and erosion-prone slopes.
2. **Evaluate Green Roof \& Rainwater Harvesting Potential:** Assess urban rooftops based on slope, usable surface area, and estimated rainwater capture capacity.
3. **Plan Nature-Based Solutions:** Prioritize sites for retention basins, contour trenching, and vegetative roof retrofits.

## Key Features

* **Hydrological Terrain Analysis (`src/dem\_hydrology.py`):** Generates slope, aspect, and runoff-risk masks from drone DEMs to locate optimal water-harvesting zones.
* **Vegetation \& Moisture Indices (`src/spectral\_indices.py`):** Computes NDVI, NDWI, and RGB-based greenness indices (VARI/ExG) to map drought stress across crops or natural hillsides.
* **Green Roof \& Runoff Estimator (`src/green\_roof\_eval.py`):** Filters low-slope rooftops suitable for green roofs and calculates potential annual runoff retention based on local rainfall data.

## Repository Structure

```text
├── LICENSE                  # MIT Open Source License
├── README.md                # Project documentation
├── requirements.txt         # Python dependencies
└── src/
    ├── \_\_init\_\_.py
    ├── dem\_hydrology.py     # Slope and runoff zone calculation from DEMs
    ├── spectral\_indices.py  # NDVI, NDWI, and RGB VARI drought stress indices
    └── green\_roof\_eval.py   # Green roof suitability and rainwater capture estimator
```

## Quickstart

### Prerequisites

* Python 3.10+
* GDAL / Rasterio system dependencies

### Installation

```bash
git clone https://github.com/shadownine1/drone-hydro-toolkit.git
cd drone-hydro-toolkit
pip install -r requirements.txt
```

### Basic Usage

```python
from src.dem\_hydrology import analyze\_terrain\_slope
from src.green\_roof\_eval import estimate\_roof\_potential

# 1. Analyze terrain slope and water retention suitability from a drone DEM
stats = analyze\_terrain\_slope(
    dem\_path="data/sample/terrain\_dem.tif",
    output\_path="data/sample/slope\_classes.tif"
)
print(stats)

# 2. Estimate green roof suitability and rainwater capture (liters/year)
roof\_report = estimate\_roof\_potential(
    area\_m2=120.0,
    roof\_slope\_deg=4.5,
    annual\_rainfall\_mm=320.0
)
print(roof\_report)
```

## Roadmap

* \[ ] Automated rooftop footprint segmentation using lightweight vision models.
* \[ ] Integration with local meteorological APIs for dynamic rainwater retention modeling.
* \[ ] Expanded field-calibration guides for low-cost RGB drones (non-multispectral).

## Contributing

Contributions from GIS developers, hydrologists, agronomists, and drone operators are welcome! Please open an issue to discuss major changes before submitting a pull request.

## License

Distributed under the MIT License. See `LICENSE` for more information.


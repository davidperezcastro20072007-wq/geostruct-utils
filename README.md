# geostruct-utils

A lightweight, zero-dependency Python toolkit for structural geology calculations and geospatial export to QGIS.

## Features

- **Orientation Conversions:** Convert structural plane measurements between Dip Direction / Dip and Right-Hand Rule (RHR) Strike / Dip.
- **Apparent Dip Calculator:** Compute apparent dip angles along arbitrary geological cross-section azimuths.
- **QGIS GeoJSON Exporter:** Transform field measurement CSV tables directly into GeoJSON layers with computed strike attributes.

## Quick Start

```bash
python geostruct.py
```

### Python Usage

```python
from geostruct import dip_dir_to_rhr, apparent_dip

strike, dip = dip_dir_to_rhr(dip_direction=135, dip=32)
# strike = 45.0, dip = 32.0

app = apparent_dip(true_dip=32, strike=45, profile_azimuth=90)
# app = 23.81
```

## Roadmap

- [ ] Stereonet projection export (equal-area Schmidt net SVG)
- [ ] Lineation plunge/trend and pitch conversions
- [ ] Direct PyQGIS processing plugin wrapper

## License

MIT License

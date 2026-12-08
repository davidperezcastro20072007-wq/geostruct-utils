"""
geostruct-utils: Lightweight tools for structural geology calculations
and GeoJSON export for GIS workflows (QGIS).
"""

import csv
import json
import math
from pathlib import Path


def dip_dir_to_rhr(dip_direction: float, dip: float) -> tuple[float, float]:
    """Convert Dip Direction / Dip to Right-Hand Rule (RHR) Strike / Dip."""
    strike_rhr = (dip_direction - 90.0) % 360.0
    return round(strike_rhr, 2), round(dip, 2)


def rhr_to_dip_dir(strike_rhr: float, dip: float) -> tuple[float, float]:
    """Convert Right-Hand Rule (RHR) Strike / Dip to Dip Direction / Dip."""
    dip_direction = (strike_rhr + 90.0) % 360.0
    return round(dip_direction, 2), round(dip, 2)


def apparent_dip(true_dip: float, strike: float, profile_azimuth: float) -> float:
    """
    Calculate apparent dip (in degrees) along a geological cross-section azimuth.
    Formula: tan(apparent_dip) = tan(true_dip) * |sin(profile_azimuth - strike)|
    """
    beta_rad = math.radians(profile_azimuth - strike)
    true_dip_rad = math.radians(true_dip)
    app_dip_rad = math.atan(math.tan(true_dip_rad) * abs(math.sin(beta_rad)))
    return round(math.degrees(app_dip_rad), 2)


def csv_to_geojson(input_csv: str, output_geojson: str) -> int:
    """
    Convert a field measurements CSV (id, lon, lat, lithology, dip_direction, dip)
    into a QGIS-ready GeoJSON FeatureCollection.
    """
    features = []
    with open(input_csv, mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            lon = float(row["lon"])
            lat = float(row["lat"])
            dip_dir = float(row["dip_direction"])
            dip = float(row["dip"])
            strike_rhr, _ = dip_dir_to_rhr(dip_dir, dip)

            features.append({
                "type": "Feature",
                "geometry": {
                    "type": "Point",
                    "coordinates": [lon, lat],
                },
                "properties": {
                    "id": row["id"],
                    "lithology": row["lithology"],
                    "dip_direction": dip_dir,
                    "dip": dip,
                    "strike_rhr": strike_rhr,
                },
            })

    geojson_data = {
        "type": "FeatureCollection",
        "features": features,
    }

    Path(output_geojson).write_text(
        json.dumps(geojson_data, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    return len(features)


if __name__ == "__main__":
    sample = Path("sample_outcrops.csv")
    if sample.exists():
        count = csv_to_geojson("sample_outcrops.csv", "outcrops.geojson")
        print(f"Exported {count} structural measurements to outcrops.geojson")

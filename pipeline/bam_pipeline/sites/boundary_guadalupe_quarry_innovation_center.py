"""Guadalupe Quarry Innovation Center (Brisbane): the project site as the County of San Mateo's parcels.

The City of Brisbane's corrected revised Notice of Preparation of a Recirculated Draft EIR (issued Aug 5,
2026, corrected Aug 6; CEQAnet SCH 2022060358, document 5) puts the "Project site" at "a total of
approximately 153 acres identified in the adopted 1994 Brisbane General Plan as the Quarry Subarea and
portions of Quarry Road (Figure 2)". Its CEQAnet record lists seven assessor's parcel numbers:
005-270-110, -100, -090, -080, -070 and 005-260-480, -470 (154 total acres). The boundary is the union of
those seven parcels in the County of San Mateo parcel layer (data.smcgov.org nr6j-72z7, Public Domain).

The parcels stand in for the "Project Site Boundary" of the notice's Figure 2 (PDF p. 6), which also
runs along Quarry Road and the proposed secondary access route to South Hill Drive; the file reports
the acreage of each parcel so the difference from the stated 153 acres can be seen.

    uv run --directory pipeline python -m bam_pipeline.sites.boundary_guadalupe_quarry_innovation_center
"""

from __future__ import annotations

import json
import urllib.parse

import geopandas as gpd
import shapely

from . import official_boundaries as ob
from . import traced_boundaries as tb

PROJECT = "guadalupe-quarry-innovation-center"
CEQANET = "https://ceqanet.lci.ca.gov/2022060358/5"
NOP_URL = "https://ceqanet.lci.ca.gov/2022060358/5/Attachment/WghDjT"
NOP_SHA = "30404f400cf6b7116adfe4e39ed56476b2b33a83694fe35b2cb47dc305a7cbc9"
STATED_ACRES = 153  # NOP p. 2; the CEQAnet record gives 154 total acres
APNS = ["005270110", "005270100", "005270090", "005270080", "005270070", "005260480", "005260470"]  # CEQAnet record
LANDING = f"{ob.SMC_PARCELS[0]}/d/{ob.SMC_PARCELS[1]}"
SPEC = {
    "label": "San Mateo County parcels",
    "url": f"{ob.SMC_PARCELS[0]}/resource/{ob.SMC_PARCELS[1]}.json?"
           + urllib.parse.urlencode({"$where": f"apn in ({ob._sql_list(APNS)})", "$limit": 5000}),
    "landing": LANDING,
    "wkt": {"field": "shape", "crs": "EPSG:2227"},
}


def parcel_acres() -> dict[str, float]:
    """Acres of each listed parcel, from the cached query (several rows can share an APN)."""
    ob.fetch(PROJECT, SPEC)
    rows = [r for r in json.loads((ob.RAW / f"{PROJECT}.json").read_text()) if r.get("shape")]
    g = gpd.GeoSeries([shapely.force_2d(shapely.from_wkt(r["shape"])) for r in rows], crs="EPSG:2227").to_crs(tb.UTM)
    out: dict[str, float] = {}
    for r, a in zip(rows, g.area):
        out[r["apn"]] = round(out.get(r["apn"], 0.0) + a / tb.ACRE_M2, 2)
    return out


def build() -> None:
    per = parcel_acres()
    missing = sorted(set(APNS) - set(per))
    if missing:
        raise SystemExit(f"[{PROJECT}] parcels not in the County layer: {missing}")
    utm = ob._utm_shapes(ob.fetch(PROJECT, SPEC))
    site = shapely.union_all(utm.buffer(0.5).to_numpy()).buffer(-0.5).simplify(1.0, preserve_topology=True)
    parts = sorted((round(p.area / tb.ACRE_M2, 2) for p in shapely.get_parts(site)), reverse=True)
    acres = site.area / tb.ACRE_M2
    tb.write(PROJECT, site, {
        "source": ("County of San Mateo parcels (data.smcgov.org nr6j-72z7): APNs 005-270-070, -080, -090, -100, -110 "
                   "and 005-260-470, -480, the seven parcels on the CEQAnet record of the City of Brisbane's revised "
                   "Notice of Preparation for the Quarry Innovation Center Project (Aug 5, 2026; SCH 2022060358)"),
        "sourceLabel": "San Mateo County parcels",
        "sourceUrl": LANDING,
        "query": SPEC["url"],
        "documents": [CEQANET, NOP_URL, LANDING],
        "documentSha256": NOP_SHA,
        "accuracy": "approximate",
        "accuracyNote": (
            "The seven parcels the City's notice of preparation record lists, as the County of San Mateo maps them: "
            f"{acres:,.1f} acres as drawn. The notice gives the project site as approximately {STATED_ACRES} acres "
            "(154 on the CEQAnet record): the quarry property and portions of Quarry Road. The parcels stand in for "
            "the Project Site Boundary of the notice's Figure 2, which was not traced. Most of the site stays open: "
            "the notice says 82 acres would be preserved as open space, and the building, garage and substation sit "
            "on the quarry floor."),
        "license": "Public Domain (County of San Mateo)",
        "features_used": int(len(utm)),
        "parcelAcres": per,
        "parts": parts,
    })
    print(f"[{PROJECT}] {len(utm)} features, {acres:,.1f} acres vs {STATED_ACRES} stated; parcels {per}; parts {parts}")


def main() -> None:
    build()


if __name__ == "__main__":
    main()

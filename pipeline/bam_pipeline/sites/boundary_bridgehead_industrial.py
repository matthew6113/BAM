"""Bridgehead Industrial (Oakley): the project site as Contra Costa County's parcels for its three APNs.

The City of Oakley's Notice of Preparation of an EIR (May 10, 2024, CEQAnet SCH 2024050471, p. 1) names
the site: "The approximately 164-acre project site, identified by Assessor's Parcel Numbers (APNs)
037-020-007, 037-040-007, and -015 ... split into an approximately 87.6-acre North Development Area (APN
037-020-007) and an approximately 76.4-acre South Development Area (APNs 037-040-007 and -015)". The
Notice of Availability of the Draft EIR (Sept 19, 2025) repeats the three APNs. The boundary is the union
of those three parcels in the Contra Costa County Assessor's parcel layer (gis.cccounty.us, CCMAP
Assessment Parcels). The BNSF railroad between the two areas is not part of the site, so the site is two
polygons.

    uv run --directory pipeline python -m bam_pipeline.sites.boundary_bridgehead_industrial
"""

from __future__ import annotations

import shapely

from . import official_boundaries as ob
from . import traced_boundaries as tb
from .boundary_santa_clara_station_area import parcel_site

PROJECT = "bridgehead-industrial"
CEQANET = "https://ceqanet.lci.ca.gov/2024050471"
NOP_URL = "https://ceqanet.lci.ca.gov/2024050471/Attachment/uIyp7E"
CCC_PARCELS = "https://gis.cccounty.us/arcgis/rest/services/CCMAP/Assessment_Parcels_ArcPro/MapServer/0"
NORTH_APNS = ["037020007"]  # North Development Area, "approximately 87.6-acre" (NOP p. 1)
SOUTH_APNS = ["037040007", "037040015"]  # South Development Area, "approximately 76.4-acre"
APNS = NORTH_APNS + SOUTH_APNS
STATED_ACRES = 164  # NOP p. 1 and CEQAnet "Total Acres"
STATED_NORTH, STATED_SOUTH = 87.6, 76.4
PARCELS = ob.arcgis(CCC_PARCELS, f"APN in ({ob._sql_list(APNS)})")


def build() -> None:
    fc = ob.fetch(PROJECT, PARCELS)
    got = sorted(f["properties"]["APN"] for f in fc["features"])
    if got != sorted(APNS):
        raise SystemExit(f"[{PROJECT}] expected parcels {sorted(APNS)}, the County layer returned {got}")
    site, n = parcel_site(PROJECT, PARCELS)
    utm = ob._utm_shapes(fc)
    by_apn = {f["properties"]["APN"]: g for f, g in zip(fc["features"], utm)}
    north = shapely.union_all([by_apn[a] for a in NORTH_APNS]).area / tb.ACRE_M2
    south = shapely.union_all([by_apn[a] for a in SOUTH_APNS]).area / tb.ACRE_M2
    assessor = {f["properties"]["parcel_dashes"]: f["properties"]["ACREAGE"] for f in fc["features"]}
    acres = site.area / tb.ACRE_M2
    tb.write(PROJECT, site, {
        "source": ("Contra Costa County Assessor's parcels (gis.cccounty.us, CCMAP Assessment Parcels): APNs "
                   "037-020-007, 037-040-007 and 037-040-015, the three parcels the City of Oakley's Notice of "
                   "Preparation (May 10, 2024; CEQAnet SCH 2024050471, p. 1) names for the Bridgehead Industrial "
                   "Project site"),
        "sourceLabel": "Contra Costa County Assessor's parcels",
        "sourceUrl": CCC_PARCELS,
        "query": PARCELS["url"],
        "documents": [CEQANET, NOP_URL, CCC_PARCELS],
        "accuracy": "official",
        "accuracyNote": (
            "The three parcels the Notice of Preparation names (between Bridgehead Road, Big Break Road and Main "
            "Street, either side of the BNSF railroad; \"approximately 164-acre\"), as the Contra Costa County "
            f"Assessor maps them. {acres:,.1f} acres as drawn: {north:,.1f} acres north of the railroad (the notice "
            f"says approximately {STATED_NORTH}) and {south:,.1f} acres south of it (approximately {STATED_SOUTH}). "
            f"The Assessor's own acreage for the three parcels totals {sum(assessor.values()):,.1f}. The railroad "
            "right-of-way between the two areas is not part of the site. The County calls the layer \"for "
            "demonstrative purposes only\"."),
        "license": ("Contra Costa County Assessor's Office (public record; the service states no license and "
                    "describes the layer as \"for demonstrative purposes only\")"),
        "features_used": n,
        "assessorAcres": assessor,
    })
    print(f"[{PROJECT}] parcels: {n} features, {acres:,.1f} acres vs {STATED_ACRES} stated "
          f"(north {north:,.1f} vs {STATED_NORTH}; south {south:,.1f} vs {STATED_SOUTH})")


def main() -> None:
    build()


if __name__ == "__main__":
    main()

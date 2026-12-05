"""San Carlos Northeast Area Specific Plan: the plan area as the County of San Mateo's parcels for its APNs.

The City of San Carlos publishes the plan's parcels as a list, "Northeast Area Specific Plan - APNs"
(44 blocks, 87 assessor's parcel numbers), attached to its Final EIR filing and to both notices of
determination on CEQAnet (SCH 2024070063; the copy read here is the one with the notice of June 25, 2026).
The City's own GIS and the plan's website can't be reached from the pipeline, so the boundary is built
from that list:

1. The APNs are read from the PDF (pinned by hash) and all 87 are fetched from the County of San Mateo
   parcel layer (data.smcgov.org nr6j-72z7, Public Domain).
2. The parcels are joined into one area. A plan area includes its streets (Industrial Road, Quarry Road,
   Bragato Road, Taylor Way, Glenn Way) and the parcels don't, so the gaps between parcels are closed
   (a closing of CLOSE_M metres, which fills gaps up to twice that wide: the widest is Industrial Road
   where it leaves the area at Belmont Creek) and what the joined parcels enclose is filled. The plan's
   boundary map (Draft EIR Figure 2.1-3) is one closed line with nothing left out inside it.

The file reports the acreage of the parcels alone and of the closed area against the City's "approximately
145 acres" (Draft EIR p. 4).

    uv run --directory pipeline python -m bam_pipeline.sites.boundary_san_carlos_northeast_area
"""

from __future__ import annotations

import re
import urllib.parse

import pdfplumber
import shapely

from .. import trace
from . import official_boundaries as ob
from . import traced_boundaries as tb

PROJECT = "san-carlos-northeast-area"
CEQANET = "https://ceqanet.lci.ca.gov/2024070063/5"
APNS_URL = "https://ceqanet.lci.ca.gov/2024070063/5/Attachment/VrAgFO"
APNS_SHA = "b55ba1338ca21ee1e34b7e75060eec4c29e90e67f534522d3637f2d90fa0c65e"
APNS_PDF = tb.DOCS / "san-carlos-neasp-apns-2026-05.pdf"
N_APNS = 87
STATED_ACRES = 145  # Draft EIR p. 4, both notices of determination, CEQAnet "Total Acres"
CLOSE_M = 34.0  # closes gaps up to 68 m wide: the streets inside the plan area
LANDING = f"{ob.SMC_PARCELS[0]}/d/{ob.SMC_PARCELS[1]}"


def listed_apns() -> list[str]:
    trace.fetch_document(APNS_URL, APNS_PDF, APNS_SHA)
    text = "\n".join(p.extract_text() or "" for p in pdfplumber.open(str(APNS_PDF)).pages)
    apns = sorted({a.replace("-", "") for a in re.findall(r"\b\d{3}-\d{3}-\d{3}\b", text)})
    if len(apns) != N_APNS:
        raise SystemExit(f"[{PROJECT}] expected {N_APNS} APNs in the City's list, read {len(apns)}")
    return apns


def build() -> None:
    apns = listed_apns()
    spec = {
        "label": "San Mateo County parcels",
        "url": f"{ob.SMC_PARCELS[0]}/resource/{ob.SMC_PARCELS[1]}.json?"
               + urllib.parse.urlencode({"$where": f"apn in ({ob._sql_list(apns)})", "$limit": 5000}),
        "landing": LANDING,
        "wkt": {"field": "shape", "crs": "EPSG:2227"},
    }
    utm = ob._utm_shapes(ob.fetch(PROJECT, spec))
    if len(utm) < N_APNS:
        raise SystemExit(f"[{PROJECT}] the County layer returned {len(utm)} shapes for {N_APNS} APNs")
    parcels = shapely.union_all(utm.buffer(0.5).to_numpy()).buffer(-0.5)
    closed = parcels.buffer(CLOSE_M, join_style="mitre").buffer(-CLOSE_M, join_style="mitre")
    closed = shapely.union_all([closed, parcels])
    parts = sorted(shapely.get_parts(closed), key=lambda g: -g.area)
    if len(parts) != 1:
        raise SystemExit(f"[{PROJECT}] the parcels did not join into one area: {len(parts)} parts")
    site = shapely.Polygon(parts[0].exterior).simplify(1.0, preserve_topology=True)  # holes filled
    added = sorted((round(g.area / tb.ACRE_M2, 2) for g in shapely.get_parts(site.difference(parcels.buffer(1.0)))),
                   reverse=True)
    parcel_acres = parcels.area / tb.ACRE_M2
    acres = site.area / tb.ACRE_M2
    tb.write(PROJECT, site, {
        "source": ("County of San Mateo parcels (data.smcgov.org nr6j-72z7) for the 87 assessor's parcel numbers in the "
                   "City of San Carlos's list \"Northeast Area Specific Plan - APNs\" (attached to the notices of "
                   "determination of June 9 and June 25, 2026; CEQAnet SCH 2024070063), joined across the streets "
                   "between them"),
        "sourceLabel": "San Mateo County parcels",
        "sourceUrl": LANDING,
        "query": spec["url"],
        "documents": [CEQANET, APNS_URL, LANDING],
        "documentSha256": APNS_SHA,
        "accuracy": "approximate",
        "accuracyNote": (
            f"The 87 parcels the City lists for the plan area, as the County of San Mateo maps them "
            f"({parcel_acres:,.1f} acres of parcels), joined across the streets inside the area (streets and the land the parcels enclose are filled): {acres:,.1f} acres as "
            f"drawn. The City gives the plan area as approximately {STATED_ACRES} acres. It stands in for the plan's "
            "own boundary map (Draft EIR Figure 2.1-3), which runs along Belmont Creek, U.S. 101, the rear lot lines of "
            "the homes on Northwood and Fairfield drives and Old County Road: the drawn edge follows parcel lines, so "
            "it leaves out the bordering half-streets and any creek or highway land the plan boundary takes in."),
        "license": "Public Domain (County of San Mateo)",
        "features_used": int(len(utm)),
        "parcelAcres": round(parcel_acres, 1),
        "closing_m": CLOSE_M,
        "addedBetweenParcelsAcres": added[:12],
    })
    print(f"[{PROJECT}] {len(utm)} parcels, {parcel_acres:,.1f} acres; closed {acres:,.1f} acres vs {STATED_ACRES} stated; "
          f"added between parcels {added[:12]}")


def main() -> None:
    build()


if __name__ == "__main__":
    main()

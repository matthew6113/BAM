"""County Administration Center Redevelopment (Santa Rosa): the project boundary traced from the Draft EIR.

The County of Sonoma's Draft EIR (received July 15, 2026; CEQAnet SCH 2024121124) says the project "would
occur on a portion of the existing County Administration Center (CAC), located on Sonoma County Assessor's
Parcel Number (APN) 180-030-012" (p. 2-1). The campus is one assessor's parcel and the project takes only
its southern part, so the parcel can't stand in for the site. The boundary is the yellow "Project Boundary"
of Figure 2-2, Project Site Location (PDF p. 43), an aerial photo (one 1797 x 1293 px image) with the line
drawn into it.

1. The yellow line is picked by colour, closed over the street labels that cross it, and the area it
   encloses is grown to the middle of the line.
2. The photo is north-up with a 0-300 ft scale bar. It is placed by matching it to OpenStreetMap building
   footprints (line_georef.register_buildings: a coarse search over scale and rotation, then a tile-by-tile
   fit whose residuals are reported), starting from the scale bar and the crossing of Ventura Avenue and
   Fiscal Drive in OpenStreetMap.
3. As a check, the traced site is compared with the County's parcel for APN 180-030-012 (Sonoma County
   parcels, CRAPublic/ParcelsPublicShapeFile): how much of the site falls inside it.

    uv run --directory pipeline python -m bam_pipeline.sites.boundary_sonoma_county_administration_center
"""

from __future__ import annotations

import cv2
import numpy as np
import shapely
from shapely.geometry import Polygon

from .. import trace
from . import line_georef as lg
from . import official_boundaries as ob
from . import traced_boundaries as tb

PROJECT = "sonoma-county-administration-center"
DEIR_URL = "https://ceqanet.lci.ca.gov/2024121124/4/Attachment/GDKLEz"
DEIR_SHA = "3f4cbf75cb7427d514ce275686be29648d6190b66d1ab39f9e569f44d6debf70"
DEIR = tb.DOCS / "sonoma-cac-deir-2026-07.pdf"
CEQANET = "https://ceqanet.lci.ca.gov/2024121124/4"
PAGE = 42  # zero-based: PDF p. 43, Figure 2-2 (document p. 2-4)
IMAGE_SIZE = (1797, 1293)
LEGEND_PX = (0, 1090, 320, 1293)  # legend, scale bar and north arrow (x0, y0, x1, y1)
SCALE_M_PER_PX = 300 * 0.3048 / 207.0  # 0-300 ft scale bar, about 207 px long: a start for the search
ANCHOR_PX = (648.0, 620.0)  # roughly where Ventura Avenue crosses Fiscal Drive
APN = "180-030-012"
RESIDENTIAL_ACRES = 14.6  # Draft EIR p. ES-1 and 2-6: the residential site; no acreage is given for the whole site
BBOX = (-122.735, 38.455, -122.710, 38.472)


def _yellow(rgb: np.ndarray) -> np.ndarray:
    r, g, b = (rgb[..., i].astype(int) for i in range(3))
    m = ((r > 215) & (g > 215) & (b < 110)).astype(np.uint8) * 255
    x0, y0, x1, y1 = LEGEND_PX
    m[y0:y1, x0:x1] = 0
    return m


def traced_px(rgb: np.ndarray) -> tuple[Polygon, dict]:
    """The area inside the yellow line, in image pixels, grown to the line's centre."""
    line = _yellow(rgb)
    stroke = 2.0 * cv2.distanceTransform(line, cv2.DIST_L2, 5).max()
    k = 2 * int(round(stroke)) + 1
    closed = cv2.morphologyEx(line, cv2.MORPH_CLOSE, np.ones((k, k), np.uint8))  # labels break the line
    n, lab = cv2.connectedComponents((closed == 0).astype(np.uint8), connectivity=4)
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])))
    inside = [(int((lab == i).sum()), i) for i in range(1, n) if i not in border]
    if not inside:
        raise SystemExit(f"[{PROJECT}] the yellow boundary did not close")
    px, i = max(inside)
    cs, _ = cv2.findContours((lab == i).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    c = max(cs, key=cv2.contourArea)
    poly = shapely.make_valid(Polygon(c[:, 0, :].astype(float))).buffer(stroke / 2, join_style="mitre")
    return trace.largest_polygon(poly), {"line_px": int((line > 0).sum()), "stroke_px": round(float(stroke), 1),
                                         "enclosed_px": px, "other_enclosed_regions": len(inside) - 1}


def georeference(rgb: np.ndarray):
    streets = tb.streets("sonoma_cac", BBOX)
    buildings = tb.buildings("sonoma_cac", BBOX)
    anchor = tb.intersection(streets, "Ventura Avenue", "Fiscal Drive")
    init = lg.anchored(ANCHOR_PX, anchor, SCALE_M_PER_PX, 0.0)
    return lg.register_buildings(rgb, buildings, init, exclude=[LEGEND_PX], scale_range=0.08, rot_range=1.0,
                                 pad=250, tile=160, search=20)


def parcel_check(site) -> dict:
    """How the traced site sits in the County's parcel for the APN the Draft EIR names."""
    fc = ob.fetch(f"{PROJECT}-parcel", {"label": "Sonoma County parcels",
                                        **ob.arcgis(ob.SONOMA_PARCELS, f"APN = '{APN}'")})
    shapes = ob._utm_shapes(fc)
    parcel = shapely.union_all(shapes.to_numpy())
    return {"apn": APN, "parcel_features": len(shapes), "parcel_acres": round(parcel.area / tb.ACRE_M2, 1),
            "site_inside_parcel_pct": round(100 * site.intersection(parcel).area / site.area, 1),
            "site_outside_parcel_acres": round(site.difference(parcel).area / tb.ACRE_M2, 2),
            "layer": ob.SONOMA_PARCELS}


def build() -> None:
    trace.fetch_document(DEIR_URL, DEIR, DEIR_SHA)
    rgb = lg.pdf_image(DEIR, PAGE, IMAGE_SIZE)
    poly, ident = traced_px(rgb)
    sim, rep = georeference(rgb)
    site = sim.geometry(poly).simplify(0.5, preserve_topology=True)
    acres = site.area / tb.ACRE_M2
    try:
        check = parcel_check(site)
    except Exception as e:  # the County's server can't always be reached; the trace does not depend on it
        check = {"apn": APN, "error": f"parcel layer not reachable: {type(e).__name__}"}
    inside = (f" {check['site_inside_parcel_pct']}% of it lies inside the County's parcel for APN {APN} "
              f"({check['parcel_acres']} acres, the whole campus)." if "parcel_acres" in check else "")
    tb.write(PROJECT, site, {
        "source": ("traced: County of Sonoma, County Administration Center Redevelopment Project Draft EIR (July 2026; "
                   "CEQAnet SCH 2024121124), Figure 2-2, Project Site Location (PDF p. 43, document p. 2-4): the "
                   "yellow Project Boundary"),
        "sourceLabel": "Draft EIR, Figure 2-2 (July 2026)",
        "sourceUrl": DEIR_URL,
        "query": None,
        "documents": [CEQANET, DEIR_URL],
        "documentSha256": DEIR_SHA,
        "accuracy": "traced",
        "accuracyNote": (
            "Traced from the yellow Project Boundary in the Draft EIR's Figure 2-2: the office site north and east of "
            "Administration Drive and the residential site between Ventura Avenue and Mendocino Avenue, a part of the "
            f"County campus (APN {APN}). {acres:,.1f} acres as drawn. The Draft EIR gives no acreage for the whole "
            f"project site; it gives approximately {RESIDENTIAL_ACRES} acres for the residential site, and CEQAnet "
            f"lists {RESIDENTIAL_ACRES} total acres.{inside} The photo is placed on OpenStreetMap building footprints "
            f"(fit RMS {rep['rms_m']:.1f} m)."),
        "license": ("Traced facts from a public County of Sonoma document (the PDF is not redistributed). "
                    f"Georeference: {tb.OSM_LICENSE}."),
        "features_used": 1,
        "identification": ident,
        "parcelCheck": check,
        "georeference": {"method": "fitted to OpenStreetMap building footprints (line_georef.register_buildings)",
                         "start_m_per_px": round(SCALE_M_PER_PX, 4), **rep},
    })
    print(f"[{PROJECT}] {acres:,.1f} acres; {ident}; fit {rep}; parcel {check}")


def main() -> None:
    build()


if __name__ == "__main__":
    main()

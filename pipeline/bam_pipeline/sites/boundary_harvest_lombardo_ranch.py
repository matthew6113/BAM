"""Harvest and Lombardo Ranch master plans (Dixon): the two master plan sites traced from the City's NOP.

Solano County's parcel service and the City of Dixon's site can't be reached from here, and the City
publishes no GIS layer for the project. Its reissued Notice of Preparation of a Draft EIR (June 26, 2026,
CEQAnet SCH 2025070838) draws the project in Figure 1 (PDF p. 15, "Revised: 06/26/2026"): one 600-dpi
raster of a street base map with the "Harvest at Dixon" site hatched in green-cyan, "Lombardo Ranch"
hatched in purple, the non-participating parcels in orange, the "Proposed Southeast Annexation Area"
outlined in red, and the sphere-of-influence areas (which get no development) in yellow and green.

The site drawn is the two master plan sites, the only land the notice proposes to build on: Harvest at
Dixon (999 acres in the notice's Table 1) and Lombardo Ranch (147 acres). The non-participating parcels
(887 acres, annexed with "no immediate land-use changes") and the sphere-of-influence areas are left out.

1. The page's embedded image is read as it is (5100 x 6600 px, about 3.1 m per pixel).
2. The two hatches are picked by hue and closed into areas. The purple "Pedrick Parkway SOI" line, the
   same colour as the Lombardo Ranch hatch, is a solid stripe some 16 px wide and is taken out first.
   The red annexation outline and that stripe are drawn over the sites' edges, so each area is grown
   to about the middle of whichever of them borders it.
3. The base map's grey street lines are fitted to OpenStreetMap street centrelines (trimmed ICP,
   line_georef.register_roads), starting from Pedrick Road at Midway Road and the spacing of Sievers
   Road and Midway Road.

As a check, the orange non-participating parcels are measured the same way and the whole annexation
area's acreage is reported beside the notice's 2,033 acres.

    uv run --directory pipeline python -m bam_pipeline.sites.boundary_harvest_lombardo_ranch
"""

from __future__ import annotations

import cv2
import numpy as np
import pypdfium2 as pdfium
import shapely
from shapely.geometry import Polygon

from .. import trace
from . import line_georef as lg
from . import traced_boundaries as tb

PROJECT = "harvest-lombardo-ranch"
NOP_URL = "https://ceqanet.lci.ca.gov/2025070838/3/Attachment/sdMAss"
NOP_SHA = "85d8cb48f5f25296806857688c8e07c4176f89039f5fea0bef91f643a7d4e9d9"
NOP = tb.DOCS / "harvest-dixon-nop-2026-06.pdf"
CEQANET = "https://ceqanet.lci.ca.gov/2025070838/3"
PAGE = 14  # zero-based: PDF p. 15, Figure 1
IMAGE_SIZE = (5100, 6600)
LEGEND = (0, 4650, 2200, 6600)  # legend panel (x0, y0, x1, y1), image pixels
REVISED = (5000, 6350, 5100, 6600)  # the "Revised: 06/26/2026" note
# Starting transform: Pedrick Road at Midway Road, and Sievers Road's row, in image pixels
PEDRICK_MIDWAY_PX = (3133.0, 4453.0)
SIEVERS_ROW_PX = 1351.0
HATCH_CLOSE = 41  # px; the hatch lines are about 25 px apart
EDGE_REACH = 8  # px; half the width of the red outline (about 10 px) and the purple stripe (16 px), plus the gap
STATED = {"Harvest at Dixon": 999, "Lombardo Ranch": 147, "Non-participating parcels": 887,
          "Southeast Annexation Area": 2033}  # NOP Table 1, approximate acres
BBOX = (-121.92, 38.36, -121.72, 38.53)
ROAD_CLASSES = ["motorway", "trunk", "primary", "secondary", "tertiary", "residential", "unclassified"]


def _image() -> np.ndarray:
    trace.fetch_document(NOP_URL, NOP, NOP_SHA)
    for obj in pdfium.PdfDocument(str(NOP))[PAGE].get_objects():
        if obj.type == 3:  # image
            rgb = np.asarray(obj.get_bitmap(render=False).to_pil().convert("RGB"))
            if rgb.shape[1::-1] == IMAGE_SIZE:
                return rgb
    raise SystemExit("Figure 1 image not found")


def _blank(mask: np.ndarray) -> np.ndarray:
    for x0, y0, x1, y1 in (LEGEND, REVISED):
        mask[y0:y1, x0:x1] = 0
    return mask


def _polygons(mask: np.ndarray, min_px: int = 20000, min_hole_px: int = 3000) -> list[Polygon]:
    """Areas over `min_px`, keeping holes over `min_hole_px` (a non-participating parcel sits inside Harvest)."""
    cs, hier = cv2.findContours(mask, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    ring = lambda c: c[:, 0, :].astype(float) + 0.5
    out = []
    for i, c in enumerate(cs):
        if hier[0][i][3] != -1 or cv2.contourArea(c) < min_px:
            continue
        holes = [ring(h) for j, h in enumerate(cs) if hier[0][j][3] == i and cv2.contourArea(h) >= min_hole_px]
        out.append(shapely.make_valid(Polygon(ring(c), holes)).simplify(1.5))
    return out


def _hatched(lines: np.ndarray, edges: np.ndarray) -> np.ndarray:
    """The area a hatch covers, grown to the middle of any outline drawn over its edge (the red
    annexation outline and the Pedrick Parkway stripe sit on top of the sites' edges)."""
    k = np.ones((HATCH_CLOSE, HATCH_CLOSE), np.uint8)
    area = cv2.morphologyEx(lines, cv2.MORPH_CLOSE, k)
    area = cv2.morphologyEx(area, cv2.MORPH_OPEN, k)
    reach = cv2.dilate(area, np.ones((2 * EDGE_REACH + 1, 2 * EDGE_REACH + 1), np.uint8))
    return cv2.morphologyEx(area | (edges & reach), cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))


def areas(rgb: np.ndarray) -> dict[str, list[Polygon]]:
    """Pixel polygons of the two hatched sites and the orange non-participating parcels."""
    hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV)
    strong = (hsv[..., 1] > 110) & (hsv[..., 2] > 120)
    cyan = _blank(((hsv[..., 0] >= 80) & (hsv[..., 0] <= 95) & strong).astype(np.uint8))
    purple = _blank(((hsv[..., 0] >= 140) & (hsv[..., 0] <= 160) & strong).astype(np.uint8))
    # the solid Pedrick Parkway stripe survives an 11 px opening; the 5 px hatch lines don't
    stripe = cv2.dilate(cv2.morphologyEx(purple, cv2.MORPH_OPEN, np.ones((11, 11), np.uint8)),
                        np.ones((7, 7), np.uint8))
    stripe[:, :3000] = 0  # the stripe runs down Pedrick Road only; dense hatch crossings elsewhere are not it
    red = _blank((((hsv[..., 0] <= 4) | (hsv[..., 0] >= 176)) & (hsv[..., 1] > 200) & (hsv[..., 2] > 180)).astype(np.uint8))
    edges = red | stripe
    a = rgb.astype(int)
    orange = _blank((np.abs(a - np.array([250, 180, 44])).max(axis=2) < 28).astype(np.uint8))
    orange = cv2.morphologyEx(orange, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))
    orange = cv2.morphologyEx(orange, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8))  # the "113" shield, parcel lines
    return {
        "Harvest at Dixon": _polygons(_hatched(cyan, edges)),
        "Lombardo Ranch": _polygons(_hatched(purple & ~stripe, edges)),
        "Non-participating parcels": _polygons(orange),
    }


def _areas_only(g):
    """Polygon parts over half an acre: make_valid leaves line debris where a pixel contour touches itself."""
    return shapely.union_all([p for p in shapely.get_parts(g, return_index=False)
                              if p.geom_type == "Polygon" and p.area > 0.5 * tb.ACRE_M2])


def georeference(rgb: np.ndarray):
    """image pixels -> UTM, fitted to OpenStreetMap street centrelines."""
    g = tb.streets("harvest_dixon", BBOX)
    roads = g[g["class"].isin(ROAD_CLASSES)]
    target = shapely.union_all(roads.geometry.to_numpy())
    anchor = tb.intersection(g, "Pedrick Road", "Midway Road")
    sievers = shapely.union_all(g[g["name"] == "Sievers Road"].geometry.to_numpy())
    # Sievers Road runs east-west: its northing against Midway Road's gives the starting scale
    scale = (sievers.centroid.y - anchor[1]) / (PEDRICK_MIDWAY_PX[1] - SIEVERS_ROW_PX)
    init = lg.anchored(PEDRICK_MIDWAY_PX, anchor, scale, 0.0)
    px = lg.street_pixels(rgb, [LEGEND, REVISED], n=20000)
    sim, rep = lg.register_roads(px, target, init, keep=0.6, what="base-map street lines vs OpenStreetMap")
    rep["start"] = {"m_per_px": round(scale, 4), "anchor": "Pedrick Road at Midway Road"}
    return sim, rep


def build() -> None:
    rgb = _image()
    px = areas(rgb)
    sim, rep = georeference(rgb)
    utm = {k: shapely.union_all([sim.geometry(p) for p in v]) for k, v in px.items()}
    for k in ("Harvest at Dixon", "Lombardo Ranch"):
        if utm[k].is_empty:
            raise SystemExit(f"[{PROJECT}] no area found for {k}")
    acres = {k: round(v.area / tb.ACRE_M2, 1) for k, v in utm.items()}
    utm = {k: _areas_only(v) for k, v in utm.items()}
    site = _areas_only(shapely.union_all([utm["Harvest at Dixon"], utm["Lombardo Ranch"]]).simplify(2.0, preserve_topology=True))
    total = site.area / tb.ACRE_M2
    annex = round(sum(acres.values()), 1)
    tb.write(PROJECT, site, {
        "source": ("traced: City of Dixon, Notice of Preparation, Harvest Master Plan, Lombardo Ranch Master Plan, "
                   "Southeast Annexation, and General Plan Amendment Project Draft EIR (reissued June 26, 2026; "
                   "CEQAnet SCH 2025070838), Figure 1 (PDF p. 15)"),
        "sourceLabel": "Notice of Preparation, Figure 1 (June 2026)",
        "sourceUrl": NOP_URL,
        "documents": [CEQANET, NOP_URL],
        "documentSha256": NOP_SHA,
        "accuracy": "approximate",
        "accuracyNote": (
            "Approximate boundary: the hatched Harvest at Dixon and Lombardo Ranch sites traced from the Notice of "
            f"Preparation's Figure 1, a raster map at about {sim.scale:.1f} m per pixel, placed on OpenStreetMap street "
            f"centrelines (trimmed RMS {rep['rms_m']:.1f} m, median {rep['median_m']:.1f} m). As drawn, Harvest at Dixon "
            f"is {acres['Harvest at Dixon']:,.0f} acres (the notice says approximately {STATED['Harvest at Dixon']}) and "
            f"Lombardo Ranch {acres['Lombardo Ranch']:,.0f} (approximately {STATED['Lombardo Ranch']}); {total:,.0f} "
            "acres in all. The rest of the proposed 2,033-acre Southeast Annexation Area, the non-participating "
            "parcels where nothing is proposed, is not drawn, nor are the sphere-of-influence areas or Pond C. "
            "Harvest at Dixon lies on both sides of Pedrick Road, which the figure covers with the Pedrick Parkway "
            "line; the outline is taken to the middle of that line from each side, and to the middle of the red "
            "annexation outline where that runs along a site's edge."),
        "license": ("Traced facts from a public City of Dixon CEQA notice (the PDF is not redistributed). "
                    f"Georeference: {tb.OSM_LICENSE}."),
        "areas": acres,
        "officialAcres": STATED,
        "annexationCheck": {"drawn_acres": annex, "stated_acres": STATED["Southeast Annexation Area"],
                            "note": "Harvest, Lombardo Ranch and the orange non-participating parcels as traced; "
                                    "road rights-of-way between them are not counted"},
        "georeference": {"method": "trimmed ICP of base-map street pixels on OpenStreetMap street centrelines "
                                   "(line_georef.register_roads)", **rep},
    })
    print(f"[{PROJECT}] {total:,.1f} acres: {acres}; annexation {annex}; fit {rep}")


if __name__ == "__main__":
    build()

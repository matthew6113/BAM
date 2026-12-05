"""East of Leisure Town Specific Plan (Vacaville): the project site traced from the City's NOP.

Solano County's parcel service and the City of Vacaville's site can't be reached from here. The City's
Notice of Preparation of an EIR (Nov 21, 2025, CEQAnet SCH 2025110955) is a four-page scan; its Figure 1
(PDF p. 3) is a small location map on a parcel base map with the "Project Site" filled dark grey (the
Rayson's-Chen, Donaldson-Ramos and A&P Children properties) and the "Non-Participating Properties"
hatched in blue-grey. Together they are the 601-acre project site: a block east of Leisure Town Road
north of Hawkins Road, and a second one south of Fry Road beside the railroad.

1. The page is rendered at 300 px per inch (the scan's own resolution; about 4.4 m per pixel on the
   ground) and the grey fill and the hatch are picked by colour inside the map frame (hatch counts only between a grey site and the sphere-of-influence line east of it).
2. The sphere-of-influence line (magenta, about 16 px wide) and the dashed city-limit line (black, about
   7 px) are drawn along the site's edges, outside the fill, so the area is grown to about the middle of
   whichever line borders it.
3. The base map draws main roads as thin pink lines. Those pixels are fitted to OpenStreetMap
   centrelines of the main roads (trimmed ICP, line_georef.register_roads), starting from Leisure Town
   Road at Elmira Road.

The figure is small and the lines on the site's edges are 30 to 70 m wide on the ground, so the outline
is approximate: good to a few tens of metres.

    uv run --directory pipeline python -m bam_pipeline.sites.boundary_east_of_leisure_town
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

PROJECT = "east-of-leisure-town"
NOP_URL = "https://ceqanet.lci.ca.gov/2025110955/Attachment/eOCgoO"
NOP_SHA = "2aa7fc1b7a00c7e50d4fd3280d778cd8d667c37ebdfce53a8313f2155c300c86"
NOP = tb.DOCS / "east-of-leisure-town-nop-2025-11.pdf"
CEQANET = "https://ceqanet.lci.ca.gov/2025110955"
PAGE = 2  # zero-based: PDF p. 3, Figure 1
K = 300 / 72  # render scale, px per PDF point
FRAME = (304, 1116, 2246, 2912)  # inside the map frame (x0, y0, x1, y1), render pixels
LEGEND = (1700, 1100, 2250, 1480)  # the legend box
LEISURE_ELMIRA_PX = (1078.0, 2258.0)  # Leisure Town Road at Elmira Road (a start for the fit)
START_M_PER_PX = 4.3
MAGENTA_REACH = 14  # px: half the sphere-of-influence line (16 px) plus the 6 px gap to the fill
BLACK_REACH = 5  # px: half the dashed city-limit line (7 px) plus the gap
STATED_ACRES = 601  # NOP p. 1 and CEQAnet "Total Acres"
STATED_PARTS = {"Rayson's-Chen": 127.3, "Donaldson-Ramos": 247.8, "A&P Children Investments": 133.1,
                "Non-participating parcels": 93}  # NOP table and text (508.1 + about 93)
BBOX = (-122.02, 38.31, -121.88, 38.41)
MAIN_ROADS = ["motorway", "trunk", "primary", "secondary", "tertiary"]


def _render() -> np.ndarray:
    trace.fetch_document(NOP_URL, NOP, NOP_SHA)
    return np.asarray(pdfium.PdfDocument(str(NOP))[PAGE].render(scale=K).to_pil().convert("RGB")).copy()


def _in_map(mask: np.ndarray) -> np.ndarray:
    out = np.zeros_like(mask)
    x0, y0, x1, y1 = FRAME
    out[y0:y1, x0:x1] = mask[y0:y1, x0:x1]
    lx0, ly0, lx1, ly1 = LEGEND
    out[ly0:ly1, lx0:lx1] = 0
    return out


def _filled(mask: np.ndarray, min_px: int) -> np.ndarray:
    """Components over `min_px`, with their holes (labels, parcel lines) filled."""
    cs, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    out = np.zeros_like(mask)
    cv2.drawContours(out, [c for c in cs if cv2.contourArea(c) >= min_px], -1, 1, cv2.FILLED)
    return out


def masks(rgb: np.ndarray) -> dict[str, np.ndarray]:
    a = rgb.astype(int)
    sat, v = a.max(2) - a.min(2), a.mean(2)
    grey = _in_map(((sat < 14) & (v > 85) & (v < 125)).astype(np.uint8))
    grey = cv2.morphologyEx(grey, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))  # text edges, the arrows' fringes
    # a 25 px closing seals the slit where the "A&P Children" label nearly reaches the site's edge
    grey = _filled(cv2.morphologyEx(grey, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)), 5000)
    magenta = ((a[..., 0] > 200) & (a[..., 1] < 90) & (a[..., 2] > 140)).astype(np.uint8)
    # the hatch: pale blue-grey stripes (blue above red) on white; the scan blurs their hue
    lines = _in_map(((a[..., 2] - a[..., 0] >= 6) & (v > 110) & (v < 235) & (sat < 110)).astype(np.uint8))
    # Non-participating parcels lie between a grey site and the sphere-of-influence line to its east,
    # within the site's own rows: only hatch found there counts (the scan's colour fringes along the
    # magenta line and under the arrows read as hatch too).
    allowed = np.zeros_like(grey)
    n, lab = cv2.connectedComponents(grey)
    for i in range(1, n):
        ys = np.nonzero((lab == i).any(axis=1))[0]
        for y in range(ys.min(), ys.max() + 1):
            gx = np.nonzero(lab[y] == i)[0]
            if not len(gx):
                continue
            mx = np.nonzero(magenta[y, gx.max():])[0]
            if len(mx):
                allowed[y, gx.max() + 1:gx.max() + mx.min()] = 1
    hatch = cv2.morphologyEx(lines, cv2.MORPH_CLOSE, np.ones((35, 35), np.uint8)) & allowed
    hatch = _filled(cv2.morphologyEx(hatch, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)), 300)
    # a hatched block runs from the grey site to the line: fill each of its rows across
    filled = np.zeros_like(hatch)
    for y in np.nonzero(hatch.any(axis=1))[0]:
        ax = np.nonzero(allowed[y])[0]
        hx = np.nonzero(hatch[y])[0]
        if len(hx) > 0.5 * len(ax):
            filled[y, ax] = 1
    hatch = _filled(cv2.morphologyEx(filled, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)), 300)
    black = _in_map((v < 60).astype(np.uint8))
    return {"grey": grey, "hatch": hatch, "magenta": magenta, "black": black}


def site_mask(m: dict[str, np.ndarray]) -> np.ndarray:
    area = cv2.morphologyEx(m["grey"] | m["hatch"], cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    grow = lambda line, r: line & cv2.dilate(area, np.ones((2 * r + 1, 2 * r + 1), np.uint8))
    # the black arrows that point at the hatched parcels are not the city-limit line: keep them out
    black = m["black"] & (1 - cv2.dilate(m["hatch"], np.ones((25, 25), np.uint8)))
    # join the dashes along their own direction, so the edge they mark is grown evenly
    black = (cv2.morphologyEx(black, cv2.MORPH_CLOSE, np.ones((1, 41), np.uint8))
             | cv2.morphologyEx(black, cv2.MORPH_CLOSE, np.ones((41, 1), np.uint8)))
    grown = area | grow(m["magenta"], MAGENTA_REACH) | grow(black, BLACK_REACH)
    grown = cv2.morphologyEx(grown, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    grown = cv2.morphologyEx(grown, cv2.MORPH_OPEN, np.ones((15, 15), np.uint8))  # spurs running off along a line
    # Both blocks are plain, nearly convex shapes: a wide closing seals what the labels and arrows cut
    # into them (the arrowhead on the northern hatch, the "A&P Children" label at the south block's edge)
    grown = cv2.morphologyEx(_filled(grown, 5000), cv2.MORPH_CLOSE, np.ones((61, 61), np.uint8))
    return _filled(grown, 5000)


def _polygons(mask: np.ndarray) -> list[Polygon]:
    cs, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    return [shapely.make_valid(Polygon(c[:, 0, :].astype(float) + 0.5)).simplify(1.0) for c in cs
            if cv2.contourArea(c) >= 1500]


def _areas_only(g):
    """Polygon parts over half an acre: make_valid leaves line debris where a pixel contour touches itself."""
    return shapely.union_all([p for p in shapely.get_parts(g, return_index=False)
                              if p.geom_type == "Polygon" and p.area > 0.5 * tb.ACRE_M2])


def georeference(rgb: np.ndarray, magenta: np.ndarray):
    """render pixels -> UTM, fitted to OpenStreetMap main-road centrelines."""
    g = tb.streets("elt_vacaville", BBOX)
    target = shapely.union_all(g[g["class"].isin(MAIN_ROADS)].geometry.to_numpy())
    anchor = tb.intersection(g, "Leisure Town Road", "Elmira Road")
    init = lg.anchored(LEISURE_ELMIRA_PX, anchor, START_M_PER_PX, 0.0)
    a = rgb.astype(int)
    pink = ((a[..., 0] - a[..., 1] > 25) & (a[..., 0] - a[..., 1] < 90) & (np.abs(a[..., 1] - a[..., 2]) < 25)
            & (a.mean(2) > 150)).astype(np.uint8)
    pink = _in_map(pink) & (1 - cv2.dilate(magenta, np.ones((9, 9), np.uint8)))  # not the magenta line's fringe
    ys, xs = np.nonzero(pink)
    px = np.c_[xs, ys].astype(float)
    sim, rep = lg.register_roads(px, target, init, keep=0.7, what="base-map main-road lines vs OpenStreetMap")
    rep["start"] = {"m_per_px": START_M_PER_PX, "anchor": "Leisure Town Road at Elmira Road"}
    return sim, rep


def build() -> None:
    rgb = _render()
    m = masks(rgb)
    sim, rep = georeference(rgb, m["magenta"])
    px_area = sim.scale ** 2 / tb.ACRE_M2
    parts = [sim.geometry(p) for p in _polygons(site_mask(m))]
    if len(parts) != 2:
        raise SystemExit(f"[{PROJECT}] expected the north and south blocks, found {len(parts)} areas")
    parts = [_areas_only(p) for p in parts]
    site = _areas_only(shapely.union_all(parts).simplify(3.0, preserve_topology=True))
    acres = site.area / tb.ACRE_M2
    by_block = sorted((round(p.area / tb.ACRE_M2, 1) for p in parts), reverse=True)
    inside = {"participating (grey fill)": round(float(m["grey"].sum()) * px_area, 1),
              "non-participating (hatched)": round(float(m["hatch"].sum()) * px_area, 1)}
    tb.write(PROJECT, site, {
        "source": ("traced: City of Vacaville, Notice of Preparation, Environmental Impact Report, East of Leisure "
                   "Town Specific Plan Project (Nov 21, 2025; CEQAnet SCH 2025110955), Figure 1 (PDF p. 3)"),
        "sourceLabel": "Notice of Preparation, Figure 1 (Nov 2025)",
        "sourceUrl": NOP_URL,
        "documents": [CEQANET, NOP_URL],
        "documentSha256": NOP_SHA,
        "accuracy": "approximate",
        "accuracyNote": (
            "Approximate boundary: the Project Site and Non-Participating Properties traced from the Notice of "
            f"Preparation's Figure 1, a small scanned location map (about {sim.scale:.1f} m per pixel), placed on "
            f"OpenStreetMap main-road centrelines (trimmed RMS {rep['rms_m']:.1f} m, median {rep['median_m']:.1f} m). "
            f"{acres:,.0f} acres as drawn, in two blocks ({by_block[0]:,.0f} acres north of Hawkins Road and "
            f"{by_block[1]:,.0f} south of Fry Road); the notice says approximately {STATED_ACRES} acres, of which the "
            "developers' three properties are about 508 and the non-participating parcels about 93. The figure draws "
            "the sphere-of-influence and city-limit lines, 30 to 70 m wide at this scale, along the site's edges; the "
            "outline runs down the middle of them, so it is good to a few tens of metres."),
        "license": ("Traced facts from a public City of Vacaville CEQA notice (the PDF is not redistributed). "
                    f"Georeference: {tb.OSM_LICENSE}."),
        "areas": {"blocks": by_block, "fills_before_growing_to_the_lines": inside},
        "officialAcres": {"site": STATED_ACRES, **STATED_PARTS},
        "georeference": {"method": "trimmed ICP of the base map's pink main-road pixels on OpenStreetMap "
                                   "centrelines (line_georef.register_roads)", **rep},
    })
    print(f"[{PROJECT}] {acres:,.1f} acres, blocks {by_block}, fills {inside}; fit {rep}")


if __name__ == "__main__":
    build()

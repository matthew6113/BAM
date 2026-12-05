"""Suisun Logistics Center (Suisun City): the project site traced from the City's recirculated Draft EIR.

Solano County's parcel service and the City of Suisun City's site could not be reached when this was
written, and the EIR's project description names no parcel numbers. The City's Partially Recirculated
Draft EIR (July 2026, CEQAnet SCH 2021010044) draws the "Project Site" as a yellow outline on a Bing
aerial photo in Exhibit 2-4, Conservation Easement (PDF p. 35; scale bar 1 inch = 1,000 ft), the
largest-scale of its site maps, with the Petersen Ranch West Conservation Easement hatched in green in
the site's southern corner.

1. The page is rendered at 300 dpi (the figure's own resolution; the outline is part of the image, not
   a vector) and cropped to the map frame.
2. The yellow outline is picked by colour; the largest area it encloses is the site, grown by half the
   line's width to the line's centre.
3. The photo is north-up. It is placed by matching it to OpenStreetMap building footprints (the
   neighbourhoods west and north of the site; line_georef.register_buildings: a coarse search over scale
   and rotation, then a tile-by-tile fit whose residuals are reported), starting from the scale bar and
   the corner of Walters Road and Petersen Road in OpenStreetMap.

The easement's hatching is not traced: only the site outline is drawn.

    uv run --directory pipeline python -m bam_pipeline.sites.boundary_suisun_logistics_center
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

PROJECT = "suisun-logistics-center"
EIR_URL = "https://ceqanet.lci.ca.gov/2021010044/4/Attachment/xzN3-o"
EIR_SHA = "ca6596ea28bdb0e04ac2f83192aab5da51b879a4b6b55f0e442d3a524e2abffe"
EIR = tb.DOCS / "suisun-logistics-center-prdeir-2026-07.pdf"
CEQANET = "https://ceqanet.lci.ca.gov/2021010044/4"
PAGE = 34  # zero-based: PDF p. 35, Exhibit 2-4
K = 300 / 72  # render scale, px per PDF point
FRAME_PT = (54.0, 35.0, 576.0, 690.0)  # the map frame (x0, top, x1, bottom), PDF points
LEGEND_PT = (56.0, 588.0, 280.0, 672.0)  # legend box (its yellow sample is not the site)
SCALE_M_PER_PT = 1000 * 0.3048 / 72.0  # scale bar: 0 to 1,000 ft is 260.4 to 332.4 pt
LINE_PX = 11  # the outline is 2.64 pt wide
CORNER_PT = (258.0, 204.0)  # roughly where Walters Road meets Petersen Road (a start for the search)
STATED_ACRES = 167.43
BBOX = (-122.02, 38.215, -121.955, 38.26)


def _render() -> np.ndarray:
    trace.fetch_document(EIR_URL, EIR, EIR_SHA)
    page = np.asarray(pdfium.PdfDocument(str(EIR))[PAGE].render(scale=K).to_pil().convert("RGB"))
    x0, t0, x1, b0 = (round(v * K) for v in FRAME_PT)
    return page[t0:b0, x0:x1].copy()


def _legend_px() -> tuple[int, int, int, int]:
    x0, t, x1, b = LEGEND_PT
    return (int((x0 - FRAME_PT[0]) * K), int((t - FRAME_PT[1]) * K), int((x1 - FRAME_PT[0]) * K), int((b - FRAME_PT[1]) * K))


def outline(rgb: np.ndarray) -> tuple[Polygon, dict]:
    """The site in crop pixels: the largest area the yellow line encloses, out to the line's centre."""
    hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV)
    yellow = ((hsv[..., 0] >= 24) & (hsv[..., 0] <= 36) & (hsv[..., 1] > 150) & (hsv[..., 2] > 180)).astype(np.uint8) * 255
    lx0, lt, lx1, lb = _legend_px()
    yellow[lt:lb, lx0:lx1] = 0
    barrier = cv2.morphologyEx(yellow, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
    n, lab, stats, _ = cv2.connectedComponentsWithStats((barrier == 0).astype(np.uint8), connectivity=4)
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])))
    inside = [(int(stats[i, cv2.CC_STAT_AREA]), i) for i in range(1, n) if i not in border]
    if not inside:
        raise SystemExit(f"[{PROJECT}] the yellow outline encloses nothing")
    inside.sort(reverse=True)
    px, i = inside[0]
    region = (lab == i).astype(np.uint8)
    cs, _ = cv2.findContours(region, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    c = max(cs, key=cv2.contourArea)
    poly = shapely.make_valid(Polygon(c[:, 0, :].astype(float))).buffer(LINE_PX / 2, join_style="mitre")
    return trace.largest_polygon(poly), {
        "yellow_px": int((yellow > 0).sum()), "enclosed_px": px,
        "other_enclosed_px": [a for a, _ in inside[1:4]],
    }


def georeference(rgb: np.ndarray):
    """crop pixels -> UTM, fitted to OpenStreetMap building footprints on the photo at half resolution."""
    streets = tb.streets("suisun_logistics", BBOX)
    buildings = tb.buildings("suisun_logistics", BBOX)
    corner = tb.intersection(streets, "Walters Road", "Petersen Road")
    small = cv2.resize(rgb, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)
    start_px = ((CORNER_PT[0] - FRAME_PT[0]) * K / 2, (CORNER_PT[1] - FRAME_PT[1]) * K / 2)
    init = lg.anchored(start_px, corner, 2 * SCALE_M_PER_PT / K, 0.0)
    legend = tuple(v // 2 for v in _legend_px())
    half, rep = lg.register_buildings(small, buildings, init, exclude=[legend], scale_range=0.06, rot_range=1.0,
                                      pad=200, tile=120, search=15)
    sim = trace.Similarity(half.scale / 2, half.rotation, half.tx, half.ty)  # back to full-resolution pixels
    return sim, rep


def build() -> None:
    rgb = _render()
    site_px, ident = outline(rgb)
    sim, rep = georeference(rgb)
    site = sim.geometry(site_px).simplify(1.0, preserve_topology=True)
    acres = site.area / tb.ACRE_M2
    bar = SCALE_M_PER_PT / K
    tb.write(PROJECT, site, {
        "source": ("traced: City of Suisun City, Suisun Logistics Center Project Partially Recirculated Draft EIR "
                   "(July 2026; CEQAnet SCH 2021010044), Exhibit 2-4, Conservation Easement (PDF p. 35), the yellow "
                   "\"Project Site\" outline"),
        "sourceLabel": "Partially Recirculated Draft EIR, Exhibit 2-4 (July 2026)",
        "sourceUrl": EIR_URL,
        "query": None,
        "documents": [CEQANET, EIR_URL],
        "documentSha256": EIR_SHA,
        "accuracy": "traced",
        "accuracyNote": (
            "Traced from the yellow \"Project Site\" outline in the recirculated Draft EIR's Exhibit 2-4 (a Bing aerial "
            "photo at about 1 m per pixel), between Walters Road, Petersen Road and State Route 12, placed on "
            f"OpenStreetMap building footprints (fit RMS {rep['rms_m']:.1f} m over {rep['tiles_used']} tiles; the "
            f"fitted scale is {sim.scale:.4f} m per pixel, the scale bar gives {bar:.4f}). {acres:,.1f} acres as "
            "drawn; the EIR states 167.43 acres. The outline is the whole site to be annexed, including the 47 acres "
            "in its southern corner that stay open space; the Petersen Road right-of-way, also to be annexed, is "
            "outside it. Solano County's parcel layer could not be reached to check it."),
        "license": ("Traced facts from a public City of Suisun City CEQA document (the PDF is not redistributed). "
                    f"Georeference: {tb.OSM_LICENSE}."),
        "features_used": 1,
        "identification": ident,
        "georeference": {"method": "fitted to OpenStreetMap building footprints (line_georef.register_buildings)",
                         "scale_bar_m_per_px": round(bar, 4),
                         "fitted_on": "the photo at 150 dpi (scale_m_per_unit is per pixel at that size)",
                         **rep},
    })
    print(f"[{PROJECT}] {acres:,.1f} acres vs {STATED_ACRES} stated; fit {sim.scale:.4f} m/px (bar {bar:.4f}), "
          f"rot {np.degrees(sim.rotation):.2f} deg; {rep}; {ident}")


def main() -> None:
    build()


if __name__ == "__main__":
    main()

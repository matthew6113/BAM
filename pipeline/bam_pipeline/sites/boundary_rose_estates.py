"""Rose Estates (Benicia): the project site traced from the City's Notice of Preparation.

Solano County's parcel service and the City of Benicia's site could not be reached when this was written,
so the 13 parcels the notice names (APNs 0080-010-030, -110, -120, 0080-020-010, -120, 0080-030-060, -070,
-100, -140, -160, 0083-220-080, 0181-260-060 and -070) could not be drawn from the Assessor's layer.
The City's Notice of Preparation of an EIR (June 25, 2026, CEQAnet SCH 2026061114) draws the proposal in
Figure 3, Proposed Site Plan (PDF p. 7; "Source: Wood Rodgers, January, 2026"): the applicant's CAD plan,
as vectors, over an aerial photo. Its land-use table totals 527.38 acres, the villages, lots, open space
and streets together.

1. The plan's filled shapes are read straight from the PDF. A grey fill lies under the whole plan and the
   villages, lots, parks, basins and open space are coloured on top of it; the site is the outer edge of
   all of them together (the streets between them are inside it).
2. The photo is north-up. It is placed by matching the page, rendered at 3 px per PDF point, to
   OpenStreetMap building footprints (line_georef.register_buildings: a coarse search over scale and
   rotation, then a tile-by-tile fit whose residuals are reported), starting from the figure's 0-1,200 ft
   scale bar and CEQAnet's coordinates for the project. The plan's colours are left out of the match.

The fitted scale is checked against the scale bar, and the drawn acreage against the table's 527.38.

    uv run --directory pipeline python -m bam_pipeline.sites.boundary_rose_estates
"""

from __future__ import annotations

import numpy as np
import pdfplumber
import pypdfium2 as pdfium
import shapely
from shapely.geometry import Polygon, box

from .. import trace
from . import line_georef as lg
from . import traced_boundaries as tb

PROJECT = "rose-estates"
NOP_URL = "https://ceqanet.lci.ca.gov/2026061114/Attachment/0fQTpD"
NOP_SHA = "99b829771d0a76fe468145d11ddb58e62a59059b5c69df435b5893b8165b9e4d"
NOP = tb.DOCS / "rose-estates-nop-2026-06.pdf"
CEQANET = "https://ceqanet.lci.ca.gov/2026061114"
PAGE = 6  # zero-based: PDF p. 7, Figure 3
K = 3.0  # render scale, px per PDF point
FRAME_PT = (89.0, 82.0, 704.0, 516.0)  # the map frame (x0, top, x1, bottom), PDF points
TABLE_PT = (89.0, 375.0, 298.0, 533.0)  # the land-use table (an image) and its legend swatches
TITLE_PT = (245.0, 82.0, 412.0, 128.0)  # the plan's title box
SCALE_M_PER_PT = 1200 * 0.3048 / (329.9 - 272.8)  # 0-1,200 ft scale bar, 272.8 to 329.9 pt
GREY = (0.839, 0.839, 0.839)  # the fill under the whole plan
SKIP = {(0.0, 0.0, 0.0), (1.0,), (0.0, 0.0, 0.0, 0.0), (0.0, 0.0, 0.0, 1.0)}  # black and white: text, arrows, page
CEQANET_LONLAT = (-(122 + 7 / 60 + 42.4 / 3600), 38 + 5 / 60 + 6 / 3600)  # "38°5'6"N 122°7'42.4"W"
STATED_ACRES = 527.38  # Figure 3 table, "TOTAL 527.38 AC."
BBOX = (-122.17, 38.06, -122.09, 38.11)


def plan_shapes() -> tuple[Polygon, dict]:
    """The site in PDF points: the outer edge of the plan's grey base and coloured lots, and what went in."""
    page = pdfplumber.open(str(NOP)).pages[PAGE]
    frame, table, title = box(*FRAME_PT), box(*TABLE_PT), box(*TITLE_PT)
    grey, colour = [], []
    for o in page.curves + page.rects:
        if not o.get("fill"):
            continue
        c = o.get("non_stroking_color")
        c = tuple(round(v, 3) for v in c) if isinstance(c, (list, tuple)) else (c,)
        if c in SKIP:
            continue
        pts = o.get("pts") or [(o["x0"], o["top"]), (o["x1"], o["top"]), (o["x1"], o["bottom"]), (o["x0"], o["bottom"])]
        if len(pts) < 3:
            continue
        g = shapely.make_valid(Polygon(pts))
        if not frame.contains(g) or g.intersects(table) or g.intersects(title):
            continue
        (grey if c == GREY else colour).append(g)
    base = shapely.union_all(grey)
    lots = shapely.union_all(colour)
    both = shapely.union_all([base, lots]).buffer(0.3).buffer(-0.3)  # close hairlines between neighbours
    parts = sorted(shapely.get_parts(both), key=lambda p: -p.area)
    site = Polygon(parts[0].exterior)  # the streets and any gaps inside the outer edge are part of the site
    return site, {
        "grey_shapes": len(grey), "coloured_shapes": len(colour),
        "coloured_share_of_site": round(lots.intersection(site).area / site.area, 3),
        "coloured_outside_grey_share": round(lots.difference(base.buffer(0.3)).area / site.area, 4),
        "other_parts_dropped_share": round(sum(p.area for p in parts[1:]) / site.area, 4),
    }


def georeference():
    """PDF points -> UTM, fitted to OpenStreetMap building footprints on the page render."""
    page = np.asarray(pdfium.PdfDocument(str(NOP))[PAGE].render(scale=K).to_pil().convert("RGB"))
    fx0, ft, fx1, fb = (round(v * K) for v in FRAME_PT)
    rgb = page[ft:fb, fx0:fx1]
    to_px = lambda xy: ((xy[0] - FRAME_PT[0]) * K, (xy[1] - FRAME_PT[1]) * K)
    exclude = []
    for x0, t, x1, b in (TABLE_PT, TITLE_PT):
        (a, c), (d, e) = to_px((x0, t)), to_px((x1, b))
        exclude.append((int(max(a, 0)), int(max(c, 0)), int(d), int(min(e, rgb.shape[0]))))
    buildings = tb.buildings("rose_estates", BBOX)
    site_pt, _ = plan_shapes()
    start = lg.wgs_to_utm(shapely.Point(CEQANET_LONLAT))
    init = lg.anchored(to_px((site_pt.centroid.x, site_pt.centroid.y)), (start.x, start.y), SCALE_M_PER_PT / K, 0.0)
    sim_px, rep = lg.register_buildings(rgb, buildings, init, exclude=exclude, scale_range=0.12, rot_range=2.0,
                                        pad=450, tile=160, search=16)
    # PDF points -> crop pixels -> UTM
    sim = trace.Similarity(sim_px.scale * K, sim_px.rotation, 0.0, 0.0)
    o = sim_px.apply([to_px((0.0, 0.0))])[0]
    sim.tx, sim.ty = o[0], o[1]
    return sim, rep


def build() -> None:
    trace.fetch_document(NOP_URL, NOP, NOP_SHA)
    site_pt, shapes = plan_shapes()
    sim, rep = georeference()
    site = sim.geometry(site_pt).simplify(1.0, preserve_topology=True)
    acres = site.area / tb.ACRE_M2
    bar_acres = site_pt.area * SCALE_M_PER_PT ** 2 / tb.ACRE_M2
    tb.write(PROJECT, site, {
        "source": ("traced: City of Benicia, Notice of Preparation of an Environmental Impact Report, Rose Estates "
                   "Mixed-Use Project (June 25, 2026; CEQAnet SCH 2026061114), Figure 3, Proposed Site Plan (PDF p. 7; "
                   "Wood Rodgers, January 2026)"),
        "sourceLabel": "Notice of Preparation, Figure 3 (June 2026)",
        "sourceUrl": NOP_URL,
        "query": None,
        "documents": [CEQANET, NOP_URL],
        "documentSha256": NOP_SHA,
        "accuracy": "traced",
        "accuracyNote": (
            "Traced from the Notice of Preparation's Figure 3, Proposed Site Plan: the outer edge of the applicant's "
            "plan (villages, lots, parks, basins, open space and the streets between them), read from the PDF's "
            f"vectors and placed on OpenStreetMap building footprints (fit RMS {rep['rms_m']:.1f} m over "
            f"{rep['tiles_used']} tiles). {acres:,.1f} acres as drawn; the figure's table totals 527.38 acres. "
            f"The fitted scale is {sim.scale:.3f} m per PDF point; the figure's own scale bar gives "
            f"{SCALE_M_PER_PT:.3f}, which would make the same outline {bar_acres:,.0f} acres. Solano County's parcel "
            "layer could not be reached to check it against the 13 parcels the notice names. The plan is the "
            "applicant's proposal under environmental review, not an approved map."),
        "license": ("Traced facts from a public City of Benicia CEQA notice (the PDF is not redistributed). "
                    f"Georeference: {tb.OSM_LICENSE}."),
        "features_used": shapes["grey_shapes"] + shapes["coloured_shapes"],
        "shapes": shapes,
        "georeference": {"method": "fitted to OpenStreetMap building footprints (line_georef.register_buildings)",
                         "scale_bar_m_per_pt": round(SCALE_M_PER_PT, 4),
                         "fitted_m_per_pt": round(sim.scale, 4),
                         "fitted_on": f"the page at {K:g} px per point (scale_m_per_unit is per pixel at that size)",
                         **rep},
    })
    print(f"[{PROJECT}] {acres:,.1f} acres vs {STATED_ACRES} stated ({bar_acres:,.1f} by the scale bar); "
          f"fit {sim.scale:.4f} m/pt, rot {np.degrees(sim.rotation):.2f} deg; {rep}; {shapes}")


def main() -> None:
    build()


if __name__ == "__main__":
    main()

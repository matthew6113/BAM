"""One Oak (1500-1540 Market Street): the approved podium and tower, traced from the 2026 plan set.

Sources:
- Planning Commission packet for Record No. 2024-005509 (One Oak, hearing March 19, 2026), the project sponsor's
  plans dated Feb 27, 2026 (vector drawings at 1" = 20'-0"):
  - "Lot coverage" (plan page 15 of 45, PDF p. 150): the site boundary, the outline of the building at ground
    level, the outline of the building above and the "outline of podium above (shown dashed)", with "SITE AREA:
    18,219 SF", "BUILDING FOOTPRINT: 18,030 SF" and "RESIDENTIAL LEVEL FOOTPRINT: 15,423 SF".
  - "Tower plan measurement and area" (plan page 19 of 45, PDF p. 154): the tower's floor plate, "TOWER FOOTPRINT:
    11,742 SF", with lot 005 (66'-0" wide) drawn dashed at the west end of the site.
  - Building sections (PDF pp. 168-171): "LEVEL 02 EL: 16' - 4"", "LEVEL 15 EL: 138' - 8"" (the amenity level on
    top of the 14-story podium), "LEVEL RF EL: 400' - 0"", "T.O. CROWN EL: 437' - 0"".
- The Planning Commission's agenda of March 19, 2026 (items 7a-7e): "a tower over podium design containing 541
  dwelling units. The podium portion of the building is 14 stories high, with a roof height of approximately 139
  feet, while the tower extends to 41 stories, reaching a roof height of 400 feet". SF Planning's project record
  (DataSF qvu5-m3a2, 2024-005509PRJ) gives the decision as approved on 2026-03-19.

How it's drawn:
- The lot coverage plan's four site-boundary corners are matched to the corners of the DataSF parcels (block 0836
  lots 001-005, the boundary file) by a least-squares similarity; the RMS is reported. The plan's own dimensions
  (177'-0" on Oak Street, 39'-2" on Van Ness Avenue, 166'-8" on the west side) check the reading of the sheet.
- Tower: the union of the filled rooms, corridors and cores of the tower plan (PDF p. 154), moved onto the lot
  coverage plan by the offset between the two sheets' north-west site corners (same scale, same orientation),
  and extruded from the ground to the 400-ft roof. Its area is checked against the plan's 11,742 sq ft.
- Podium: the building's outline (its ground-level outline with the parts of the building above that overhang
  it) less the court on the west side that the plan marks as "outline of podium above", less the tower, to the
  level-15 floor at 138 ft 8 in. Its area with the tower is checked against the plan's 15,423 sq ft.
- Base: the ground floor under that court, to the level-2 floor at 16 ft 4 in.
- The crown and rooftop equipment (to 437 ft), balconies, the wind canopy and the plaza in Oak Street aren't
  drawn. Illustrative.

Stage: approved (March 19, 2026); no construction permit has been issued (DBI site permit application
201612094535, for the 2017 design, is still "filed"), so the volumes are drawn as "entitled".

    uv run --directory pipeline python -m bam_pipeline.sites.massing_one_oak
"""

from __future__ import annotations

import json

import geopandas as gpd
import numpy as np
import pdfplumber
import shapely
from shapely.geometry import Polygon, mapping

from .. import config, trace
from . import boundary_sf_scan_sites as scan
from . import official_boundaries as ob

PROJECT_ID = "one-oak"
UTM = ob.UTM
FT = 0.3048
SQFT = 10.7639
PT_PER_FT = 72 / 20  # the plans' scale, 1" = 20'-0"
PT2_PER_SQFT = PT_PER_FT**2

PACKET = {
    "title": "Planning Commission packet, Record No. 2024-005509 (One Oak), hearing March 19, 2026",
    "url": ("https://citypln-m-extnl.sfgov.org/Commissions/CPC/3_19_2026/Commission%20Packet/"
            "2024-005509ENVMAPDNXVARSHD_REV1.pdf"),
    "sha256": "15ac226b7a13a0ce8bea131dc94816b750174e51ed2db34b6cb77c5c0dc13052",
    "file": "2024-005509ENVMAPDNXVARSHD_REV1.pdf",
    "coverage_page": 150,
    "tower_page": 154,
}
AGENDA_2026 = "https://sfplanning.org/sites/default/files/agendas/2026-03/20260319_cpc%20%28ID%201559820%29.pdf"

# Site-boundary corners on the lot coverage plan (PDF p. 150; points, y down): the ends of the red dashed site
# boundary. Each has a point near the same corner of the parcels (UTM 10N); the code snaps to the nearest vertex.
CORNERS = [
    ("Oak Street, west end of the site (lot 005)", (260.8, 66.4), (551067.8, 4181036.4)),
    ("Oak Street and Van Ness Avenue (lot 001)", (898.9, 66.4), (551120.9, 4181045.2)),
    ("Van Ness Avenue and Market Street (lot 001)", (898.9, 207.6), (551122.9, 4181033.0)),
    ("Market Street, west end of the site (lot 005)", (260.8, 667.1), (551076.2, 4180985.9)),
]
# Plan dimensions between those corners, in feet, to check the reading of the sheet.
PLAN_DIMS_FT = {"Oak Street": 177.0, "Van Ness Avenue": 39 + 2 / 12, "west side": 166 + 8 / 12}
# The same north-west site corner on the tower plan (PDF p. 154), where lot 005 is drawn dashed.
TOWER_PLAN_NW = (295.3, 74.9)

# The court on the west side of the podium levels: the "outline of podium above (shown dashed)" on the lot
# coverage plan, read at the centres of its dashes, closed along the west site boundary.
PODIUM_COURT = [
    (260.8, 207.0), (350.2, 207.7), (365.8, 210.1), (368.0, 226.1), (367.7, 299.3), (378.0, 419.9), (377.7, 436.0),
    (362.5, 449.1), (345.4, 461.4), (328.3, 472.2), (311.4, 473.7), (260.8, 473.7),
]
GROUND_FILL = (0.67, 0.67, 0.67)  # "outline of building at ground level"
ABOVE_FILL = (0.91, 0.91, 0.91)  # "outline of building above (shown light-gray)"
# Fill tints (CMYK) of the tower plan's floor plate: rooms, corridors, cores.
TOWER_FILLS = [
    (0.06, 0.05, 0.05, 0.0), (0.15, 0.13, 0.13, 0.0), (0.16, 0.13, 0.13, 0.0), (0.22, 0.18, 0.18, 0.0),
    (0.02, 0.02, 0.02, 0.0),
]
PLAN_AREAS_SQFT = {"tower": 11_742, "residential levels": 15_423, "building": 18_030}

TOWER_ROOF_FT = 400
PODIUM_FT = 138.67  # level 15, 138 ft 8 in
BASE_FT = 16.33  # level 2, 16 ft 4 in


def _is(colour, target) -> bool:
    return colour is not None and len(colour) == len(target) and max(abs(a - b) for a, b in zip(colour, target)) < 0.011


def _poly(o) -> Polygon:
    pts = o.get("pts") or [(o["x0"], o["top"]), (o["x1"], o["top"]), (o["x1"], o["bottom"]), (o["x0"], o["bottom"])]
    return shapely.make_valid(Polygon(pts)) if len(pts) >= 3 else Polygon()


def building_outline_pt(page) -> Polygon:
    """The building's outline on the lot coverage plan: at ground level, with the parts above that overhang it."""
    ground = [_poly(o) for o in page.curves if o.get("fill") and _is(o.get("non_stroking_color"), GROUND_FILL)
              and o["x1"] - o["x0"] > 400]
    above = [_poly(o) for o in page.curves if o.get("fill") and _is(o.get("non_stroking_color"), ABOVE_FILL)
             and o["x1"] - o["x0"] > 50]
    if len(ground) != 1 or not above:
        raise SystemExit("One Oak: the lot coverage plan's building outlines weren't found")
    return trace.largest_polygon(shapely.union_all(ground + above).buffer(0))


def tower_outline_pt(page) -> Polygon:
    polys = []
    for o in page.curves + page.rects:
        if o.get("fill") and any(_is(o.get("non_stroking_color"), k) for k in TOWER_FILLS):
            g = _poly(o)
            if g.area > 0:
                polys.append(g)
    u = shapely.union_all([g.buffer(1.5) for g in polys]).buffer(-1.5)
    return Polygon(trace.largest_polygon(u).exterior)


def check_dims() -> None:
    (_, nw, _), (_, ne, _), (_, se, _), (_, sw, _) = CORNERS
    got = {"Oak Street": ne[0] - nw[0], "Van Ness Avenue": se[1] - ne[1], "west side": sw[1] - nw[1]}
    for k, pt in got.items():
        ft = pt / PT_PER_FT
        if abs(ft - PLAN_DIMS_FT[k]) > 1.0:
            raise SystemExit(f"One Oak: {k} reads {ft:.1f} ft on the sheet, plan says {PLAN_DIMS_FT[k]:.1f} ft")


def check_area(name: str, sqft: float, tolerance: float) -> None:
    plan = PLAN_AREAS_SQFT[name]
    print(f"[one-oak] {name}: {sqft:,.0f} sq ft as traced, {plan:,} on the plan ({(sqft / plan - 1) * 100:+.1f}%)")
    if abs(sqft / plan - 1) > tolerance:
        raise SystemExit(f"One Oak: the traced {name} outline is more than {tolerance:.0%} off the plan's area")


def lots_utm() -> Polygon:
    fc = ob.fetch(PROJECT_ID, scan.SPECS[PROJECT_ID])
    utm = ob._utm_shapes(fc)
    g = shapely.union_all(utm.buffer(0.5).to_numpy()).buffer(-0.5)
    return trace.largest_polygon(g)


def fit(lot: Polygon) -> trace.Similarity:
    vertices = shapely.get_coordinates(lot.boundary)
    src, dst, labels = [], [], []
    for label, fig, near in CORNERS:
        d = np.linalg.norm(vertices - near, axis=1)
        if d.min() > 3:
            raise SystemExit(f"One Oak: no parcel vertex within 3 m of '{label}'")
        src.append(fig)
        dst.append(vertices[d.argmin()])
        labels.append(label)
    return trace.fit_similarity(np.array(src, float), np.array(dst, float), labels)


def main() -> None:
    pdf = trace.fetch_document(PACKET["url"], config.ROOT / "data" / "raw" / "docs" / PACKET["file"], PACKET["sha256"])
    check_dims()
    with pdfplumber.open(pdf) as doc:
        building_pt = building_outline_pt(doc.pages[PACKET["coverage_page"] - 1])
        tower_pt = tower_outline_pt(doc.pages[PACKET["tower_page"] - 1])
    nw = CORNERS[0][1]
    tower_pt = shapely.affinity.translate(tower_pt, nw[0] - TOWER_PLAN_NW[0], nw[1] - TOWER_PLAN_NW[1])
    court_pt = Polygon(PODIUM_COURT)
    levels_pt = building_pt.difference(court_pt)
    check_area("tower", tower_pt.area / PT2_PER_SQFT, 0.03)
    check_area("residential levels", levels_pt.area / PT2_PER_SQFT, 0.05)
    check_area("building", building_pt.area / PT2_PER_SQFT, 0.03)

    lot = lots_utm()
    sim = fit(lot)
    print(f"[one-oak] plan p. {PACKET['coverage_page']} -> parcels: RMS {sim.rms_m:.2f} m over {len(CORNERS)} "
          f"corners, scale {sim.scale / FT:.4f} ft/pt (plan 1\" = 20' gives {1 / PT_PER_FT:.4f})")

    def to_map(g):
        g = shapely.make_valid(sim.geometry(g)).buffer(0)
        return trace.largest_polygon(g.intersection(lot))

    tower = to_map(tower_pt)
    off = shapely.make_valid(sim.geometry(tower_pt)).difference(lot.buffer(0.5)).area
    podium = to_map(levels_pt.difference(tower_pt.buffer(0.5)))
    base = to_map(building_pt.intersection(court_pt))
    print(f"[one-oak] lots {lot.area * SQFT:,.0f} sq ft; tower {tower.area * SQFT:,.0f} sq ft "
          f"({off * SQFT:,.0f} sq ft outside the lots); podium beside it {podium.area * SQFT:,.0f} sq ft; "
          f"base under the court {base.area * SQFT:,.0f} sq ft")

    plans = f"{PACKET['title']}, the project sponsor's plans dated Feb 27, 2026"
    parts = [
        ("Base", base, BASE_FT, "Loading, parking entry and building services",
         (f"illustrative: the ground floor under the west court, from the {plans}, lot coverage plan (PDF p. "
          f"{PACKET['coverage_page']}); height from the building sections (PDF pp. 168-171)"),
         ("The ground floor where the podium above steps back from the west property line, to the level-2 floor "
          "at 16 ft 4 in.")),
        ("Podium", podium, PODIUM_FT, "Homes, lobby, leasing office and community room",
         (f"illustrative: the building's outline less its west court and the tower, from the {plans}, lot coverage "
          f"plan (PDF p. {PACKET['coverage_page']}); height from the building sections (PDF pp. 168-171)"),
         ("A 14-story podium: the roof is the level-15 floor at 138 ft 8 in, which the Planning Commission's agenda "
          "gives as approximately 139 ft. Balconies and the wind canopy aren't drawn.")),
        ("Tower", tower, TOWER_ROOF_FT, "Homes (541 in the building), with amenity space on level 15",
         (f"illustrative: the tower's floor plate from the {plans}, tower plan measurement and area (PDF p. "
          f"{PACKET['tower_page']}), placed by the plans' site corners; roof height from the building sections "
          "(PDF pp. 168-171)"),
         ("Roof at 400 ft, 41 stories; the plans give the tower's footprint as 11,742 sq ft. The crown and the "
          "elevator overrun rise to about 437 ft and aren't drawn.")),
    ]
    features = []
    for label, geom, h, use, source, note in parts:
        wgs = gpd.GeoSeries([geom.simplify(0.2)], crs=UTM).to_crs(4326).iloc[0]
        features.append({
            "type": "Feature",
            "properties": {
                "kind": "building", "label": label, "stage": "entitled", "height_ft": h, "podium_ft": None,
                "base_ft": 0, "use": use, "phase": None, "illustrative": True, "source": source, "note": note,
            },
            "geometry": mapping(wgs),
        })

    fc = {
        "type": "FeatureCollection",
        "properties": {
            "project": PROJECT_ID,
            "illustrative": True,
            "summary": ("Illustrative massing: the 41-story tower and 14-story podium approved in 2026, traced from "
                        "the plan set of that approval: the tower's floor plate to its 400-ft roof, the podium to "
                        "about 139 ft with its court on the west side, and the ground floor under that court. The "
                        "crown and rooftop equipment (to about 437 ft), balconies and the plaza in Oak Street aren't "
                        "drawn."),
            "note": "The approved building as simple volumes at its floor and roof heights, not the final design.",
            "sourceUrl": PACKET["url"],
            "sourceLabel": "Planning Commission packet, March 2026 (PDF)",
            "heightSourceUrl": AGENDA_2026,
            "georeference": {
                "plan": sim.report(),
                "method": ("The lot coverage plan's four site-boundary corners matched to the DataSF parcel corners "
                           "(least-squares similarity); the tower plan moved onto it by the two sheets' north-west "
                           "site corners."),
            },
            "license": ("Outlines: traced from a public SF Planning document. Lots: DataSF parcels (ODC-PDDL)."),
        },
        "features": features,
    }
    for f in fc["features"]:
        if not shapely.geometry.shape(ob._round(f)["geometry"]).is_valid:
            raise SystemExit(f"invalid geometry: {f['properties']['label']}")
    out = config.ROOT / "data" / "massing" / f"{PROJECT_ID}.geojson"
    out.write_text(json.dumps(ob._round(fc), indent=1) + "\n")
    print(f"[one-oak] wrote {out.relative_to(config.ROOT)} ({out.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()

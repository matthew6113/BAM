"""98 Franklin Street: the approved podium and tower as two simple volumes, from the 2023 plan set.

Sources:
- The Planning Commission packet for Record No. 2016-014802DNX-02/PCA/MAP/DVA/SHD-02 (hearing March 30, 2023;
  the plan set by Skidmore, Owings & Merrill, "Section 309 Downtown Authorization Amendment", Feb 2023). PDF
  p. 118, "L8-20 Floor Plan" (scale 1/32" = 1'-0", a vector drawing, reduced to about 94 percent in the packet),
  dimensions the tower at 133'-6" along Oak Street and 110'-0" along Franklin Street, and the lot at 141'-9" on
  Oak Street and 125'-0" on Franklin Street. The elevations and sections (PDF pp. 102-105) give "TOP OF ROOF:
  400'-0"", "TOP OF PARAPET: 424'-3"" and "TOP OF PODIUM ROOF: 68'-0"". The L33-36 plan (PDF p. 120) notes: "The
  Project's tower average floor size is 11,988sf with a maximum plan length is 133'6" and the maximum diagonal
  dimension is 173'. The gross floor area of the top one-third of the height of the tower is not reduced".
- The same packet's executive summary and draft motion: "a new 38-story mixed-use building reaching a roof height
  up to 400 feet tall (431'6" inclusive of rooftop screening/mechanical equipment) ... 385 dwelling units situated
  on floors 6 through 38 ... atop a 5-story podium containing approximately 84,991 square feet of school use
  (French American International High School) and approximately 2,978 square feet of retail"; "a rooftop parapet
  reaching 424'3" feet tall ... and an elevator penthouse machine room reaching 431' 6""; "a 5-story podium
  reaching a maximum height of 68'".
- The Planning Commission's agenda of March 30, 2023 (items 14a-14d).

How it's drawn:
- The plan's three property-line corners (the ends of its lot dimension lines: Oak and Franklin, the east end of
  the 141'-9" Oak Street frontage, the south end of the 125'-0" Franklin Street frontage) are matched to the same
  corners of the DataSF parcels (block 0836 lots 008, 009 and 013, the boundary file) by a least-squares
  similarity; the RMS is reported. The sheet's scale is taken from those two lot dimensions.
- Tower: the outline of the L8-20 floor, the closed heavy line of the plan (the curtain wall, with its faces set
  in at the middle and the balconies at the corners), carried to the map, trimmed to the lots (it reaches about
  2 ft past the Franklin Street property line) and extruded from the ground to the 400-ft roof. The plans say
  the upper floors aren't reduced, so one outline serves the whole tower. The parapet (424 ft 3 in) and the
  elevator penthouse (431 ft 6 in) aren't drawn.
- Podium: the rest of the lots at 68 ft. The motion describes a "full lot coverage podium"; its roof terraces
  aren't drawn. Illustrative.

Which design: the 2023 modification, at Matthew's request (2026-12-05). The Planning Commission first approved a
36-story, 365-ft building with 345 homes on May 28, 2020 (Motions 20726-20728); the 2023 modification's zoning
map change and Downtown Project Authorization closed as approved in July and August 2023, and the Board of
Supervisors passed its development agreement on July 25, 2023 (Ordinance 152-23). The earlier version of this
script traced the 2020 plans (packet for the May 28, 2020 hearing, PDF p. 126).

Stage: approved; the site is still a parking lot and DBI's site permit application 202102184905 (filed Feb 18,
2021) hasn't been issued, so both volumes are drawn as "entitled".

    uv run --directory pipeline python -m bam_pipeline.sites.massing_98_franklin
"""

from __future__ import annotations

import json

import geopandas as gpd
import numpy as np
import pdfplumber
import shapely
from shapely.geometry import LineString, Polygon, mapping, shape

from .. import config, trace
from . import boundary_sf_scan_sites as scan
from . import official_boundaries as ob

PROJECT_ID = "98-franklin"
UTM = ob.UTM
FT = 0.3048
SQFT = 10.7639
PACKET = {
    "title": ("Planning Commission packet, Record No. 2016-014802DNX-02/PCA/MAP/DVA/SHD-02 (98 Franklin Street), "
              "hearing March 30, 2023"),
    "url": ("https://citypln-m-extnl.sfgov.org/Commissions/CPC/3_30_2023/Commission%20Packet/"
            "2016-014802DNX-02PCAMAPDVASHD-02.pdf"),
    "sha256": "cffe1d92d877d3bfecf78332ccf8b5da587411aab6aae90f8411390b047aba65",
    "file": "2016-014802DNX-02PCAMAPDVASHD-02.pdf",
    "page": 118,
}
AGENDA_2023 = "https://sfplanning.org/sites/default/files/agendas/2023-03/20230330_cal%20%28ID%201361438%29.pdf"

# Property-line corners on PDF p. 118 (points, y down), at the ends of the lot dimension lines' extension lines,
# each with a point near the same corner of the parcels (UTM 10N); the code snaps to the nearest parcel vertex.
CORNERS = [
    ("Oak Street and Franklin Street (lot 013)", (275.59, 163.36), (551005.4, 4181026.0)),
    ("Oak Street, east end of the site (lot 008)", (575.14, 163.36), (551048.0, 4181033.1)),
    ("Franklin Street, south end of the site's frontage (lot 013)", (275.59, 427.65), (551011.6, 4180988.4)),
]
# Plan dimensions, in feet: the lot's two frontages give the sheet's scale (the 1/32" = 1'-0" sheet is reduced in
# the packet), and the tower's two sides check the reading.
LOT_DIMS_FT = {"Oak Street": 141 + 9 / 12, "Franklin Street": 125.0}
TOWER_DIMS_FT = {"along Oak Street": 133.5, "along Franklin Street": 110.0}
# The tower dimension lines' extension lines: 133'-6" from x = 272.04 to 554.17, 110'-0" from the Oak Street
# property line (y = 163.36) to y = 395.96.
TOWER_WEST_PT, TOWER_EAST_PT, TOWER_SOUTH_PT = 272.04, 554.17, 395.96
PT_PER_FT = ((CORNERS[1][1][0] - CORNERS[0][1][0]) / LOT_DIMS_FT["Oak Street"]
             + (CORNERS[2][1][1] - CORNERS[0][1][1]) / LOT_DIMS_FT["Franklin Street"]) / 2

WALL_LW = 0.75  # the heavy line weight on the sheet (0.79 pt): the tower's outline, dimension lines and cores
TOWER_BOX = (262, 150, 580, 415)  # x0, top, x1, bottom on the sheet: the floor plate, not the street or dimensions
TOWER_AREA_SQFT = (11_000, 13_500)  # expected outline area, as a check against a changed PDF

TOWER_ROOF_FT = 400
PARAPET_FT = 424.25
PENTHOUSE_FT = 431.5
PODIUM_FT = 68


def check_dims() -> None:
    (_, nw, _), (_, ne, _), (_, sw, _) = CORNERS
    got = {"Oak Street": ne[0] - nw[0], "Franklin Street": sw[1] - nw[1]}
    for k, pt in got.items():
        ft = pt / PT_PER_FT
        if abs(ft - LOT_DIMS_FT[k]) > 0.5:
            raise SystemExit(f"98 Franklin: {k} reads {ft:.1f} ft on the sheet, plan says {LOT_DIMS_FT[k]:.1f} ft")
    tower = {"along Oak Street": TOWER_EAST_PT - TOWER_WEST_PT, "along Franklin Street": TOWER_SOUTH_PT - nw[1]}
    for k, pt in tower.items():
        ft = pt / PT_PER_FT
        if abs(ft - TOWER_DIMS_FT[k]) > 0.5:
            raise SystemExit(f"98 Franklin: the tower {k} reads {ft:.1f} ft, plan says {TOWER_DIMS_FT[k]:.1f} ft")


def tower_outline_pt(page) -> Polygon:
    """The floor plate: the area inside the plan's closed heavy outline (the largest closed heavy curve)."""
    x0, top, x1, bottom = TOWER_BOX
    best = None
    for o in page.curves:
        pts = o.get("pts") or []
        if (o.get("linewidth") or 0) < WALL_LW or o.get("fill") or len(pts) < 8 or pts[0] != pts[-1]:
            continue
        if o["x0"] < x0 or o["x1"] > x1 or o["top"] < top or o["bottom"] > bottom:
            continue
        # The outline doubles back on itself at the balcony corners, so its faces are polygonized and joined.
        faces = shapely.get_parts(shapely.polygonize([shapely.union_all([LineString(pts)])]))
        if len(faces) == 0:
            continue
        plate = Polygon(trace.largest_polygon(shapely.union_all(list(faces)).buffer(0)).exterior)
        if best is None or plate.area > best.area:
            best = plate
    if best is None:
        raise SystemExit("98 Franklin: the tower's outline wasn't found on the sheet")
    area = best.area / PT_PER_FT**2
    if not TOWER_AREA_SQFT[0] <= area <= TOWER_AREA_SQFT[1]:
        raise SystemExit(f"98 Franklin: the tower outline is {area:,.0f} sq ft on the sheet, outside the range")
    w, h = best.bounds[2] - best.bounds[0], best.bounds[3] - best.bounds[1]
    if abs(w - (TOWER_EAST_PT - TOWER_WEST_PT)) > 1 or abs(h - (TOWER_SOUTH_PT - CORNERS[0][1][1])) > 1:
        raise SystemExit("98 Franklin: the tower outline doesn't span the plan's 133'-6\" by 110'-0\" dimensions")
    return best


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
            raise SystemExit(f"98 Franklin: no parcel vertex within 3 m of '{label}'")
        src.append(fig)
        dst.append(vertices[d.argmin()])
        labels.append(label)
    return trace.fit_similarity(np.array(src, float), np.array(dst, float), labels)


def clean(g, min_m2: float = 1.0):
    """Drop slivers and spikes, then simplify; keeps every part over min_m2 (the podium's wedges between the
    tower's inset faces and the street lines are separate parts). The result must be valid."""
    g = shapely.make_valid(g).buffer(-0.01, join_style="mitre").buffer(0.01, join_style="mitre")
    parts = [p.simplify(0.2) for p in trace.as_multipolygon(shapely.make_valid(g)).geoms if p.area >= min_m2]
    g = parts[0] if len(parts) == 1 else shapely.MultiPolygon(parts)
    if not g.is_valid:
        raise SystemExit("98 Franklin: a massing polygon is invalid after cleaning")
    return g


def main() -> None:
    pdf = trace.fetch_document(PACKET["url"], config.ROOT / "data" / "raw" / "docs" / PACKET["file"], PACKET["sha256"])
    check_dims()
    with pdfplumber.open(pdf) as doc:
        plate_pt = tower_outline_pt(doc.pages[PACKET["page"] - 1])

    lot = lots_utm()
    sim = fit(lot)
    print(f"[98-franklin] plan p. {PACKET['page']} -> parcels: RMS {sim.rms_m:.2f} m over {len(CORNERS)} corners, "
          f"scale {sim.scale / FT:.4f} ft/pt (the plan's lot dimensions give {1 / PT_PER_FT:.4f})")

    tower = shapely.make_valid(sim.geometry(plate_pt)).buffer(0)
    off = tower.difference(lot.buffer(0.5)).area
    tower = clean(tower.intersection(lot))
    # A 2-cm gap keeps the podium's parts from touching at the tower's corners once coordinates are rounded.
    podium = clean(lot.difference(tower.buffer(0.02, join_style="mitre")))
    print(f"[98-franklin] lots {lot.area * SQFT:,.0f} sq ft; tower {tower.area * SQFT:,.0f} sq ft "
          f"({off * SQFT:,.0f} sq ft trimmed outside the lots; {plate_pt.area / PT_PER_FT**2:,.0f} on the sheet, "
          f"11,988 average in the plans); podium {podium.area * SQFT:,.0f} sq ft")

    plan = f"{PACKET['title']}, plan set of Feb 2023, PDF p. {PACKET['page']} (L8-20 floor plan)"
    parts = [
        ("Podium", podium, PODIUM_FT, "High school (French American International School), shops, lobbies",
         ("illustrative: the lots (DataSF parcels, block 0836 lots 008, 009 and 013) less the tower, at the podium "
          f"height in the {PACKET['title']}, draft motion and elevations (PDF pp. 102-105)"),
         ("A five-story podium, 68 ft to the roof (2023 approval), over the whole site: about 84,991 sq ft for the "
          "International High School of the French American International School and about 2,978 sq ft of retail. "
          "Its roof terraces aren't drawn.")),
        ("Tower", tower, TOWER_ROOF_FT, "Homes (385 in the building, on floors 6 to 38)",
         (f"illustrative: the L8-20 floor outline from the {plan}, registered to the parcel corners; roof height "
          "from the same packet's elevations (PDF pp. 102-105) and the Planning Commission agenda of March 30, 2023"),
         ("Roof at 400 ft, 38 stories; 424 ft 3 in to the parapet and 431 ft 6 in to the elevator penthouse (2023 "
          "approval). The outline, set in at the middle of each face, is the same up the tower: the plans give an "
          "average floor of 11,988 sq ft, 133 ft 6 in by 110 ft. The 2020 approval was a 36-story, 365-ft "
          "building.")),
    ]
    features = []
    for label, geom, h, use, source, note in parts:
        wgs = gpd.GeoSeries([geom], crs=UTM).to_crs(4326).iloc[0]
        feature = {
            "type": "Feature",
            "properties": {
                "kind": "building", "label": label, "stage": "entitled", "height_ft": h, "podium_ft": None,
                "base_ft": 0, "use": use, "phase": None, "illustrative": True, "source": source, "note": note,
            },
            "geometry": mapping(wgs),
        }
        if not shape(ob._round(feature)["geometry"]).is_valid:
            raise SystemExit(f"98 Franklin: the {label.lower()} polygon is invalid after rounding")
        features.append(feature)

    fc = {
        "type": "FeatureCollection",
        "properties": {
            "project": PROJECT_ID,
            "illustrative": True,
            "summary": ("Illustrative massing: the 38-story, 400-ft tower and 68-ft podium of the 2023 approval, as "
                        "two simple volumes. The tower's outline is the L8-20 floor from the approved plans, "
                        "registered to the parcel corners; the parapet (424 ft 3 in), the elevator penthouse (431 "
                        "ft 6 in) and the podium's terraces aren't drawn."),
            "note": "The approved building as simple volumes at its podium and roof heights, not the final design.",
            "sourceUrl": PACKET["url"],
            "sourceLabel": "Planning Commission packet, March 2023 (PDF)",
            "heightSourceUrl": AGENDA_2023,
            "georeference": {
                "plan": sim.report(),
                "method": ("The plan's three property-line corners matched to the DataSF parcel corners "
                           "(least-squares similarity)."),
            },
            "license": ("Tower outline: traced from a public SF Planning document. Lots: DataSF parcels "
                        "(ODC-PDDL)."),
        },
        "features": features,
    }
    out = config.ROOT / "data" / "massing" / f"{PROJECT_ID}.geojson"
    out.write_text(json.dumps(ob._round(fc), indent=1) + "\n")
    print(f"[98-franklin] wrote {out.relative_to(config.ROOT)} ({out.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()

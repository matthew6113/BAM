"""725-765 Harrison Street: the approved 14-story office building, traced from the 2022 plan set's floor plans.

Sources:
- Planning Commission packet for Record No. 2005.0759ENX/OFA/CUA-02/VAR-03 (725 Harrison Street, hearing June 16,
  2022), the environmental checklist's Exhibits 7, 9, 11 and 13 (PDF pp. 260, 262, 264 and 266): the architects'
  "759 study" floor plans of the Revised Project, two plans a sheet (levels 2 and 3, 6 and 7, 10 and 11, 14 and
  roof), with the office floors filled in light blue. The exhibits are images of the sheets, so the blue floor
  fill is traced from a 180-dpi render. Exhibit 4 (PDF p. 257) compares the two approvals: the Revised Project
  fills the gap the 2019 design left around 759 Harrison Street (lot 113).
- The same packet's draft motion (PDF p. 9 on): "new construction of a 14-story, 185-ft tall, mixed-use building
  approximately 981,000 gross square feet in total"; "one structure that has two separate massing components: the
  larger, oblong-shaped structure with the massing towards Harrison and Fourth Streets (western portion), and a
  smaller spheroid-shaped structure ... fronting the mid-block paseo (eastern portion). The structure will be
  approximately 185 feet tall, with a 20-foot-tall mechanical screen at the western portion, for a total height
  of 205 feet, and an 13-foot-tall mechanical screen at the eastern portion, for a total height of 198 feet." The
  Harrison Street elevation (Exhibit 14, PDF p. 267) labels the roof at 185'-0" over levels 1 to 14.
- Planning Commission minutes of June 16, 2022 (Motion 21128), which approved the Revised Project.
- Planning Commission packet for the original approval (Record No. 2005.0759ENX/OFA/VAR-02, hearing Dec 12, 2019),
  used only to place and level the 2022 plans: its floor plans (PDF pp. 361-367) are the same sheets at full size
  with the property lines drawn, and its building section (PDF p. 356) gives the floor levels: level 7 at
  80'-1", level 11 at 132'-1", level 14 at 171'-1" and the roof at 185'-0". The 2022 elevation keeps the same
  14 levels under the same roof.

How it's drawn:
- Each 2022 floor plate is fitted to the extent of the same floor plate in the 2019 plans (the building's ends
  on 4th Street and the paseo and its Harrison and Perry street faces are the same in both), which puts it in the
  2019 sheets' coordinates; the two scale factors of each fit are reported and must agree within 2 percent.
- The 2019 sheets are registered to the DataSF parcels by a least-squares similarity on three points on their
  property lines: the corners at 4th and Harrison streets and at 4th and Perry streets (lot 152), and the middle
  of the Harrison Street frontage of the former lot 113 (759 Harrison Street). The RMS is reported.
- Four tiers, each drawn at the height of the floor where the next one begins: level 3 (the full floors 2 to 6) to
  80 ft, level 7 (floors 7 to 10) to 132 ft, level 11 (floors 11 to 13) to 171 ft and level 14 to the 185-ft roof.
  Each tier is split into the western and eastern portions through the middle of the former lot 113.
  Ground-floor open spaces, terraces and the rooftop mechanical screens are not modelled. Illustrative.
- The lot to be given to the City for affordable housing (lot 149) has no design, so nothing is drawn on it.

Stage: approved in 2019 and modified in 2022; the approvals were extended to March 24, 2028 (record 2005.0759ENX-03,
closed approved Sept 29, 2026). No site permit has been issued, so all volumes are "entitled".

    uv run --directory pipeline python -m bam_pipeline.sites.massing_725_harrison
"""

from __future__ import annotations

import json

import geopandas as gpd
import numpy as np
import shapely
from shapely.geometry import Polygon, box, mapping, shape

from .. import config, trace
from . import boundary_sf_scan_sites as scan
from . import official_boundaries as ob

PROJECT_ID = "725-harrison"
UTM = ob.UTM
SQFT = 10.7639
SCALE_2019 = 2  # render at 144 dpi: 6.75 px to the foot at 3/64" = 1'-0"
SCALE_2022 = 2.5  # render at 180 dpi, about the resolution of the exhibit images
PX_SQFT = (SCALE_2019 * 3.375) ** 2  # px² in a square foot, in the 2019 sheets' coordinates

PACKET = {
    "title": ("Planning Commission packet, Record No. 2005.0759ENX/OFA/CUA-02/VAR-03 (725 Harrison Street), hearing "
              "June 16, 2022"),
    "url": ("https://citypln-m-extnl.sfgov.org/Commissions/CPC/6_16_2022/Commission%20Packet/"
            "2005.0759ENXOFACUA-02VAR-03.pdf"),
    "sha256": "390ddad9a1e1989924ae5824dc70107bfdce3fc6a89531a657cc201dd4f9827f",
    "file": "2005.0759ENXOFACUA-02VAR-03.pdf",
}
PACKET_2019 = {
    "title": "Planning Commission packet, Record No. 2005.0759ENX/OFA/VAR-02 (725 Harrison Street), hearing Dec 12, 2019",
    "url": "https://sfplanning.s3.amazonaws.com/commissions/cpcpackets/2005.0759ENXOFAVAR.pdf",
    "sha256": "0d7057a75291e4197726b577a2db201d69df3f3d44e37977900084254354b980",
    "file": "2005.0759ENXOFAVAR.pdf",
}
MINUTES_URL = "https://sfplanning.s3.amazonaws.com/commissions/cpcpackets/20220616_cal_min.pdf"
LOT_113 = ob.socrata(ob.DATASF, ob.SF_PARCELS, "blklot = '3762113'")  # retired in 2022, merged into lot 152

BLUE = (185, 220, 255)  # office floor fill
# Each 2019 sheet holds two plans, the upper one 1440 px (720 pt) above the lower one at its render scale.
SHEET_SHIFT_2019 = 1440
# Floor plates: (2022 page, 2019 page, upper or lower plan in both, level).
PLANS = {
    "L3": (260, 361, "lower", "level 3 (floors 2 to 6 are the same)"),
    "L7": (262, 363, "lower", "level 7"),
    "L11": (264, 365, "lower", "level 11"),
    "L14": (266, 367, "upper", "level 14"),
}
# Property-line points in the 2019 lower plan (px at SCALE_2019, y down): read from the render, where the 4th Street
# property line is the dashed line at x = 455.5, the Perry Street property line the dashed line at y = 2834 and the
# Harrison Street frontage the line at y = 1755.5; the notch the 2019 plans leave around lot 113 runs from x = 2628
# to 2845.
CONTROLS = [
    ("4th and Harrison streets (lot 152)", (455.5, 1755.5), "3762152", (552886.7, 4181663.4)),
    ("4th and Perry streets (lot 152)", (455.5, 2834.0), "3762152", (552921.5, 4181628.9)),
    ("Harrison Street frontage of the former lot 113, midpoint", (2736.5, 1755.5), "3762113", None),
]
SPLIT_X = 2736.5  # western | eastern portion, through the middle of the former lot 113
CORE_INLET_FT = 24  # inlets narrower than this are closed over, which takes in the cores the blue fill leaves out


def _valid(g):
    """A valid polygon without slivers: a tiny mitred inward and outward buffer."""
    g = shapely.make_valid(g).buffer(0)
    return g.buffer(-0.01, join_style="mitre").buffer(0.01, join_style="mitre")


def _clean(g, open_px: float, min_area: float):
    """Drop strips narrower than 2 x open_px and parts smaller than min_area (px and px²)."""
    if open_px:
        g = g.buffer(-open_px, join_style="mitre").buffer(open_px, join_style="mitre")
    parts = [p for p in getattr(_valid(g), "geoms", [_valid(g)]) if isinstance(p, Polygon) and p.area >= min_area]
    return _valid(shapely.union_all(parts)) if parts else Polygon()


def _with_cores(g):
    """The plate with its stair and elevator cores, which the blue fill leaves out: inlets narrower than about 24 ft
    are closed over (the cores open onto the terraces through a stair door) and enclosed gaps are filled."""
    px_ft = SCALE_2019 * 3.375
    g = g.buffer(3 * px_ft).buffer(-3 * px_ft)  # nicks under 6 ft wide, where a column marker crosses the outline
    r = CORE_INLET_FT / 2 * px_ft
    closed = g.buffer(r, join_style="mitre", mitre_limit=2).buffer(-r, join_style="mitre", mitre_limit=2)
    parts = [Polygon(p.exterior) for p in getattr(closed, "geoms", [closed]) if isinstance(p, Polygon)]
    return _valid(shapely.union_all(parts))


def render(pdf_path, page: int, scale: float) -> np.ndarray:
    import pypdfium2 as pdfium

    doc = pdfium.PdfDocument(str(pdf_path))
    return np.asarray(doc[page - 1].render(scale=scale).to_pil().convert("RGB"))


def floor_plate(rgb: np.ndarray, half: str, *, tolerance: int, close_px: int, epsilon: float, min_area: float,
                split_y: float):
    """The blue floor plate of one plan on a sheet, outer outline only (cores and text closed over), in sheet px."""
    import cv2

    mask = (np.abs(rgb.astype(int) - np.array(BLUE)).max(axis=2) <= tolerance).astype(np.uint8) * 255
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, np.ones((close_px, close_px), np.uint8))
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    parts = []
    for c in contours:
        shell = cv2.approxPolyDP(c, epsilon, True).reshape(-1, 2)
        if len(shell) < 3:
            continue
        p = shapely.make_valid(Polygon(shell))
        if p.area < min_area:
            continue
        if (half == "upper") == (p.centroid.y < split_y):
            parts.append(p)
    if not parts:
        raise SystemExit(f"no floor plate found in the {half} plan")
    return _valid(shapely.union_all(parts))


def plate_2019(pdf, page: int, half: str):
    """A 2019 floor plate in the lower plan's coordinates."""
    g = floor_plate(render(pdf, page, SCALE_2019), half, tolerance=12, close_px=9, epsilon=2.0, min_area=20000,
                    split_y=1500)
    return shapely.affinity.translate(g, 0, SHEET_SHIFT_2019) if half == "upper" else g


def plate_2022(pdf, page: int, half: str, onto) -> tuple:
    """A 2022 floor plate, moved into the 2019 sheets' coordinates by fitting its extent to the 2019 plate's."""
    g = floor_plate(render(pdf, page, SCALE_2022), half, tolerance=22, close_px=5, epsilon=0.7, min_area=3000,
                    split_y=750)
    x0, y0, x1, y1 = g.bounds
    X0, Y0, X1, Y1 = onto.bounds
    sx, sy = (X1 - X0) / (x1 - x0), (Y1 - Y0) / (y1 - y0)
    if abs(sx / sy - 1) > 0.02:
        raise SystemExit(f"725 Harrison: p. {page} fits the 2019 plate with scales {sx:.4f} and {sy:.4f}, over 2% apart")
    moved = _valid(shapely.affinity.affine_transform(g, [sx, 0, 0, sy, X0 - sx * x0, Y0 - sy * y0]))
    return _with_cores(moved), sx, sy


def fit(fc: dict, lot113: dict) -> trace.Similarity:
    lots = {}
    for f in fc["features"] + lot113["features"]:
        g = gpd.GeoSeries([shapely.make_valid(shape(f["geometry"]))], crs=4326).to_crs(UTM).iloc[0]
        lots[f["properties"]["blklot"]] = g
    src, dst, labels = [], [], []
    for label, fig, lot, near in CONTROLS:
        g = lots[lot]
        if near is None:  # the midpoint of lot 113's Harrison Street frontage: its two most north-westerly vertices
            v = shapely.get_coordinates(g.exterior if g.geom_type == "Polygon" else g.geoms[0].exterior)[:-1]
            score = v[:, 1] - v[:, 0]  # north-west is +y, -x
            front = v[np.argsort(-score)[:2]]
            point = front.mean(axis=0)
        else:
            v = shapely.get_coordinates(g.boundary)
            d = np.linalg.norm(v - np.array(near), axis=1)
            if d.min() > 3:
                raise SystemExit(f"no vertex of lot {lot} within 3 m of the control '{label}'")
            point = v[d.argmin()]
        src.append(fig)
        dst.append(point)
        labels.append(label)
    return trace.fit_similarity(np.array(src, float), np.array(dst, float), labels)


def main() -> None:
    docs = config.ROOT / "data" / "raw" / "docs"
    pdf = trace.fetch_document(PACKET["url"], docs / PACKET["file"], PACKET["sha256"])
    pdf_2019 = trace.fetch_document(PACKET_2019["url"], docs / PACKET_2019["file"], PACKET_2019["sha256"])
    plates, fits = {}, {}
    for key, (page, page_2019, half, _) in PLANS.items():
        old = plate_2019(pdf_2019, page_2019, half)
        plates[key], sx, sy = plate_2022(pdf, page, half, old)
        fits[key] = {"page": page, "page_2019": page_2019, "scale_x": round(sx, 4), "scale_y": round(sy, 4)}
        added = plates[key].difference(old.buffer(8)).area / PX_SQFT
        lost = old.difference(plates[key].buffer(8)).area / PX_SQFT
        print(f"[725-harrison] {key}: 2022 p. {page} on 2019 p. {page_2019} ({half} plan), scales {sx:.4f} x "
              f"{sy:.4f}; {plates[key].area / PX_SQFT:,.0f} sq ft against {old.area / PX_SQFT:,.0f} in 2019 "
              f"(+{added:,.0f} beyond the 2019 plate, -{lost:,.0f} short of it)")
    fc_lots = ob.fetch(PROJECT_ID, scan.SPECS[PROJECT_ID])
    lot113 = ob.fetch(f"{PROJECT_ID}-lot113", LOT_113)
    sim = fit(fc_lots, lot113)
    ft_per_px = sim.scale / 0.3048
    print(f"[725-harrison] 2019 sheets -> parcels: RMS {sim.rms_m:.2f} m over {len(CONTROLS)} points, scale "
          f"{ft_per_px:.4f} ft/px (drawing scale 3/64\" = 1'-0\" at {SCALE_2019 * 72} dpi is {1 / (SCALE_2019 * 3.375):.4f})")

    tiers = [  # (plate, the plate above it, roof of this tier in ft, floors)
        ("L3", "L7", 80, "floors 1 to 6"),
        ("L7", "L11", 132, "floors 7 to 10"),
        ("L11", "L14", 171, "floors 11 to 13"),
        ("L14", None, 185, "floor 14"),
    ]
    west = box(-1e5, -1e5, SPLIT_X, 1e5)
    east = box(SPLIT_X, -1e5, 1e5, 1e5)
    site = ob._utm_shapes(fc_lots).union_all()
    src = (f"{PACKET['title']}, environmental checklist Exhibits 7, 9, 11 and 13 (PDF pp. 260-266, floor plans of the "
           "Revised Project)")
    motion = (f"{PACKET['title']}, draft motion and Harrison Street elevation (PDF p. 267), approved June 16, 2022 "
              f"(Motion 21128); floor levels from the building section of the {PACKET_2019['title']} (PDF p. 356)")
    features = []
    for key, above, h, floors in tiers:
        # The part of this plate outside the one above; strips under about 2 ft wide, where the two outlines run
        # together, are dropped rather than drawn as slivers.
        ring = plates[key] if above is None else plates[key].difference(plates[above].buffer(6.0))
        ring = _clean(ring, 6.0, 100 * PX_SQFT)
        for side, half, screen in [("west", west, "205"), ("east", east, "198")]:
            part = _clean(ring.intersection(half), 0.0, 100 * PX_SQFT)
            if part.is_empty:
                continue
            geom = _valid(sim.geometry(part))
            off = geom.difference(site.buffer(1.0)).area
            label = f"{'Western' if side == 'west' else 'Eastern'} portion, {floors}"
            print(f"[725-harrison] {label}: {geom.area * SQFT:,.0f} sq ft, {h} ft, {off * SQFT:,.0f} sq ft outside the lots")
            wgs = gpd.GeoSeries([_valid(geom.simplify(0.3))], crs=UTM).to_crs(4326).iloc[0]
            features.append({
                "type": "Feature",
                "properties": {
                    "kind": "building", "label": label, "stage": "entitled", "height_ft": h, "podium_ft": None,
                    "base_ft": 0, "use": "Office, with PDR space, shops, child care and indoor public open space",
                    "phase": None, "illustrative": True,
                    "source": (f"illustrative: the {PLANS[key][3]} floor plate traced from the {src}; heights from the "
                               f"{motion}"),
                    "note": (f"The {side}ern portion of the 14-story, 185-ft office building, {floors}, drawn as the "
                             f"{PLANS[key][3]} plate up to {h} ft." if above else
                             f"The top floor of the {side}ern portion of the building, up to the 185-ft roof; the "
                             f"mechanical screen above it rises to {screen} ft."),
                },
                "geometry": mapping(wgs),
            })

    fc = {
        "type": "FeatureCollection",
        "properties": {
            "project": PROJECT_ID,
            "illustrative": True,
            "summary": ("Illustrative massing: the approved 14-story, 185-ft office building traced from the floor "
                        "plates of the plan set approved in June 2022, in four tiers that step back from Harrison "
                        "Street, as its western and eastern portions. The 2022 plans fill the gap the 2019 design "
                        "left at 759 Harrison Street. Terraces, open spaces and mechanical screens (to 205 and 198 "
                        "ft) are not drawn, and nothing is drawn on the affordable housing lot."),
            "note": "The approved building as simple volumes at its floor and roof heights, not the final design.",
            "sourceUrl": PACKET["url"],
            "sourceLabel": "Planning Commission packet, June 2022 (PDF)",
            "approvalSourceUrl": MINUTES_URL,
            "registrationSourceUrl": PACKET_2019["url"],
            "georeference": {
                "floor_plans": sim.report(),
                "feet_per_px": round(ft_per_px, 4),
                "render_dpi": SCALE_2019 * 72,
                "plates_2022_on_2019": fits,
                "method": ("Each 2022 floor plate fitted to the extent of the same plate in the 2019 plan set (same "
                           "sheets, full size); the 2019 sheets' 4th Street, Harrison Street and Perry Street property "
                           "lines and the notch around lot 113 matched to DataSF parcel vertices (lot 152, and lot "
                           "113 before its 2022 merger) by a least-squares similarity."),
            },
            "license": ("Footprints: traced from public SF Planning documents. Georeference: DataSF parcels "
                        "(ODC-PDDL)."),
        },
        "features": features,
    }
    for f in fc["features"]:
        if not shape(f["geometry"]).is_valid:
            raise SystemExit(f"invalid geometry: {f['properties']['label']}")
    out = config.ROOT / "data" / "massing" / f"{PROJECT_ID}.geojson"
    out.write_text(json.dumps(ob._round(fc), indent=1) + "\n")
    print(f"[725-harrison] wrote {out.relative_to(config.ROOT)} ({out.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()

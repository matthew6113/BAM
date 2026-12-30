"""Thirteen San Francisco housing sites added Dec 30, 2026 (Matthew's list, from a Chronicle article).

Each site is the lots the project's Planning Department records name, from DataSF. The research and
sources are in docs/official-research/candidates-sf-housing-2026-12-30.md.

    uv run --directory pipeline python -m bam_pipeline.sites.boundary_sf_dec_2026_sites
"""

from __future__ import annotations

from . import official_boundaries as ob

LICENSE = "ODC Public Domain Dedication and License (DataSF)"

# project: (lots, accuracy, how the lots were chosen)
SITES: dict[str, tuple[list[str], str, str]] = {
    "2550-taylor": (
        ["0030008", "0030009", "0030010", "0030011", "0030011A", "0030012", "0030013"], "official",
        "The lots the preliminary application names (2026-011016PPS): \"Assessor Block/Lots 0030/12, 11, 11A, 013, "
        "008, 009, and 0010\", an \"approximately 1.5-acre site\"."),
    "1301-van-ness": (
        ["0671002"], "official",
        "The lot the project record names (2026-009027PRJ, block 0671 lot 002). No site area is given in the records read."),
    "95-hawthorne": (
        ["3735012"], "official",
        "The lot the project record names (2026-010924PRJ, block 3735 lot 012). No site area is given in the records read."),
    "88-first-street": (
        ["3708008", "3708009", "3708010"], "approximate",
        "The preliminary application (2026-010654PPS) names lot 3708/008 and three buildings: 82-84 First Street, 88 First "
        "Street and 510 Mission Street. The parcel map puts the first two on lots 008 and 009; lot 010, which it addresses "
        "as 512 Mission Street, is taken as the third. Lots 009 and 010 are also inside the approved Oceanwide Center "
        "site, so the two outlines overlap."),
    "428-3rd-street": (
        ["3762003"], "official",
        "The lot the preliminary applications name (2026-010459PPS and 2026-010461PPS, block 3762 lot 003). No site area "
        "is given in the records read."),
    "180-hawthorne": (
        ["3750009"], "official",
        "\"The Site is one parcel (Block 3750 / Lot 009) with a parcel area of 11,090 SF\" (2017-004921PRJ)."),
    "598-bryant": (
        ["3762032", "3762121"], "approximate",
        "The two lots the project's records name: 3762/032 (2018-014043PRJ and its environmental record) and 3762/121 "
        "(2018-014043ENX, CUA and PRV). No record read lists the whole site or its area."),
    "1111-sutter": (
        ["0692030"], "official",
        "The lot created on May 7, 2025 by merging lots 001 and 019 of block 0692, the two the approvals name; the parcel "
        "map addresses it as 1111 Sutter Street. The environmental record gives an approximately 29,700-sq-ft site."),
    "321-florida": (
        ["3965022"], "official",
        "The lot the project record and the Planning Commission's Feb 25, 2021 minutes name (block 3965 lot 022)."),
    "360-5th-street": (
        ["3753005", "3753006A", "3753007", "3753057", "3753058", "3753059", "3753100", "3753101", "3753147"], "official",
        "The lots the Planning Commission's Dec 3, 2026 approval names: \"Block 3753, Lots 005-007, 057-059, 100-101, "
        "and 147\". Lot 006 is 006A in the parcel map and in the packet's environmental record; the packet gives a "
        "total lot area of 25,125 sq ft."),
    "85-west-portal": (
        ["2979A012A", "2979A019", "2979A024A"], "official",
        "The lots the preliminary applications name (2026-007785PPS and 2026-007786PPS): \"three adjoining lots (Block "
        "2979a, Lots 24a, 12a and 019)\"."),
    "2670-geary": (
        ["1071003"], "official",
        "The lot the project record names (2014-002181PRJ, block 1071 lot 003). The Planning Commission's Sept 7, 2017 "
        "packet gives a lot area of 12,730 sq ft."),
    "1939-market": (
        ["3501015"], "official",
        "The lot created on Mar 24, 2025 by merging lots 006 and 007 of block 3501, the two the project record names "
        "(2022-009171PRJ)."),
}


def main() -> None:
    for project, (lots, accuracy, note) in SITES.items():
        quoted = ", ".join(f"'{lot}'" for lot in lots)
        ob.SPECS[project] = {
            "label": "DataSF parcels",
            **ob.socrata(ob.DATASF, ob.SF_PARCELS, f"blklot in ({quoted})"),
            "layer": f"DataSF Parcels – Active and Retired, lots {', '.join(lots)}",
            "accuracy": accuracy,
            "note": note,
            "license": LICENSE,
        }
        ob.build(project)


if __name__ == "__main__":
    main()

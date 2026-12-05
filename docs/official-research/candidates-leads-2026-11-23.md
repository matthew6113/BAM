# New projects from the Nov 23, 2026 lead scan

Matthew asked on Nov 23, 2026 to add all ten leads in `docs/upkeep/leads-2026-11-23.md`. One research note per project follows: each fact with its official source and a short verbatim quote, the boundary source, and what couldn't be opened.


---

<a id="apple-north-san-jose"></a>

# Official-source findings: Apple North San José campus (`apple-north-san-jose`)

Checked 2026-11-23. Local copies: `data/raw/official/new-2026-11-23/apple-north-san-jose/` (git-ignored).
Page numbers are the documents' printed pages.

URL shorthand:
- `FILE` = `https://sanjose.legistar.com/LegislationDetail.aspx?ID=8301116&GUID=DCEF5BD1-1E76-465D-9C5C-CD3D54005480`
  (City Council file 26-1159, item 10.2, Nov 10, 2026; status "Agenda Ready", no action recorded)
- `MEMO` = `https://legistar.granicus.com/sanjose/attachments/33a546b0-cfda-4031-8f27-5211a4e444f3.pdf`
  (Planning Commission secretary's memorandum to Council, Nov 5, 2026, with the Planning Commission staff
  report of Oct 28, 2026 attached; sha256 `0097e06e…8886`)
- `ORD` = `https://legistar.granicus.com/sanjose/attachments/6152432a-f33a-49bf-bf97-f98fc306b390.pdf`
  (draft ordinance with the First Amendment as Exhibit A, 34 pp.)
- `RES` = `https://legistar.granicus.com/sanjose/attachments/ed225f83-37b3-442e-ac49-d6cb34fb6150.pdf` (draft CEQA resolution)
- `MAYOR` = `https://legistar.granicus.com/sanjose/attachments/31bc55b8-bb1c-4ec9-bc73-56ff960d9190.pdf`
  (memorandum from Mayor Mahan and Councilmembers Cohen and Mulcahy, Nov 6, 2026)
- `FINAL` = `https://sanjose.legistar.com/LegislationDetail.aspx?ID=8315001&GUID=73E969DD-B0DA-4BBE-A050-7A4987235C6E`
  (file 26-1210, "Final Adoption of Ordinances", Council consent agenda item 2.2, Nov 17, 2026)
- `MTG1117` = `https://sanjose.legistar.com/MeetingDetail.aspx?LEGID=8124&GID=317&G=920296E4-80BE-4CA2-A78F-32C5EFCF78AF`
- Legistar API (same records, machine-readable): `https://webapi.legistar.com/v1/sanjose/matters/16440`,
  `/matters/16440/histories` (empty), `/events/8123/eventitems`, `/events/8124/eventitems`

## What the Council did on Nov 10, 2026

**Confirmed: the ordinance was passed for publication (first reading) on Nov 10, 2026.** `FINAL` lists, for
final adoption on Nov 17: "(a) Ordinance No. 31369 - An Ordinance of the City of San José Approving a First
Amendment to the Amended and Restated Development Agreement with Apple Inc. ... [Passed for Publication on
11/10/2026 - Item 10.2(b) (26-1159)]".

Not confirmed: the vote counts; whether resolution 10.2(a) (CEQA addendum) and the street vacation resolution
(item 3.4, file 26-1152, "to be heard after item 10.2") were adopted; whether the Mayor's memo was folded into
the motion; and whether the ordinance was finally adopted on Nov 17. Legistar shows file 26-1159 as "Agenda
Ready" with action "Not available", the API's histories are empty, and the Nov 10 and Nov 17 minutes are
"Draft" with no file. The stage stays "entitled" (it rests on the 2016 agreement either way).

## Facts

| Fact | Value | Source | Quote |
|---|---|---|---|
| Property | 6 APNs, 86.35 gross acres | MEMO, staff report p. 2 | "Assessor Parcel No. APNs 101-03-004, 007, 008; 101-02-011, -016, -017" ... "Acreage 86.35 gross acres" |
| Allowed floor area | approx. 4,151,350 sq ft | MEMO, staff report p. 3; ORD s. 5(a) | "The conveyance will not diminish Apple's ability to develop approximately 4,151,350 square feet of industrial/office/research and development use on the remaining subject property" / "up to 4,151,350 square feet of research and development, industrial, office, manufacturing and ancillary uses" |
| Agreement term | 15 years, to March 2031 | MEMO, staff report p. 3 | "which has a 15-year term and expires in March 2031" |
| 2016 approval | Ord. 29685, Feb 2, 2016; entered Mar 4, 2016; recorded June 13, 2016 | ORD ss. 2, 5(d) | "On February 2, 2016, the City Council adopted Ordinance No. 29685" / "entered into the AGREEMENT as of March 4, 2016 ... recorded ... on June 13, 2016, as Document No. 23332999" |
| Acquisition | 2015, four sites, about 86.4 acres | MEMO, staff report p. 4 | "four development sites consisting of about 86.4 acres which Apple acquired in 2015" |
| North First Street/Component site | approx. 43 acres; approx. 2.8M sq ft; heights to 210 ft | staff report p. 4 | "All together, these approvals entitle approximately 2.8 million square feet of office and R&D uses." |
| Legacy site | approx. 16.4 acres; 398,350 sq ft; 199,175 built | staff report p. 4 | "To date, a 199,175-square-foot building has been constructed under these approvals." |
| Ellis I site | approx. 15.1 acres; 291,000 sq ft entitled; 287,000 built | staff report p. 5 | "A 287,000-square-foot building was subsequently constructed pursuant to that approval." |
| Ellis II site | approx. 11.1 acres; up to 666,000 sq ft; undeveloped | staff report p. 5 | "The site is undeveloped but was graded in 2013" |
| Built share | about 12% | staff report p. 7 | "Only about 12% of the allowed building area under the Development Agreement has been built to date" |
| PG&E parcel | approx. 9.7 acres (9.7064), part of APN 101-02-011 | staff report p. 3; ORD Exhibit 1 | "a parcel of approximately 9.7 acres with frontage on N. First Street that is planned for conveyance to PG&E" / "CONTAINING 422,811 SQUARE FEET, OR 9.7064 ACRES" |
| Amendment's effective date | execution + ordinance effective + conveyance recorded | ORD, First Amendment s. 1 | "the date upon which APPLE completes the conveyance of the PG&E Parcel to PG&E, as evidenced by recordation of a grant deed" |
| Street vacations | Orchard Place (all) and Orchard Parkway between Orchard Place and Component Drive; conditional; streets stay open until triggers met | ORD, First Amendment s. 5 | "will continue to be open to all thoroughfare traffic ... and will not be abandoned until APPLE provides notice and submits applications" |
| Community benefits | $2.5M Trimble crossing; Class IV bike lanes on Component Drive; $90,000 signal fund | MEMO p. 2 | "Apple will contribute a base amount of $2.5 million toward installation of a bike and pedestrian signal trail crossing" |
| Planning Commission | Oct 28, 2026, 8-0-3 | MEMO p. 1 | "The Planning Commission voted 8-0-3 (Nguyen, Rosario, and Oliverio absent) to recommend" |
| Certificate of compliance | applied May 13, 2026 | ORD s. 5(e) | "on May 13, 2026, DEVELOPER applied for a Certificate of Compliance" |
| No current plans | master plan and permit amendment to come | staff report p. 3; MAYOR | "Apple intends to seek an amendment to the Master Planned Development Permit" / "Apple plans to spend some time developing a master plan for their property." |
| First reading | Nov 10, 2026, Ord. No. 31369 | FINAL | "[Passed for Publication on 11/10/2026 - Item 10.2(b) (26-1159)]" |

## Boundary

`data/boundaries/apple-north-san-jose.geojson`, from `pipeline/bam_pipeline/sites/boundary_apple_north_san_jose.py`:
Santa Clara County parcels (`https://data.sccgov.org/d/ubcd-cewv`) for the six APNs; all six found (42.91, 8.03,
8.33, 15.08, 5.31 and 6.48 acres). **86.1 acres drawn against the City's 86.35 gross acres.** Accuracy "official".
MultiPolygon (Orchard Parkway and Orchard Place separate the parts; not drawn). It still includes the 9.7-acre
PG&E parcel, which is part of APN 101-02-011; the ordinance's Exhibit 1 (legal description with courses) and
Exhibit 2 (plat) could be used to cut it out once the conveyance is recorded.

## Hosts to add to `src/projects/official.ts`

- `legistar.granicus.com`: the file store for the City of San José's Legistar attachments (staff memos,
  ordinances; every attachment link on `sanjose.legistar.com` points there). Needed for MEMO, ORD, RES, MAYOR.
  Narrower alternative: cite only the `sanjose.legistar.com` file pages (already accepted) and drop the PDFs.
- `webapi.legistar.com` is not cited in the record (only used to read the same records).

## Credits

None new: Santa Clara County parcels are already used (Related Santa Clara, The Rise, Santa Clara Station Area);
add this project to that entry in `data/CREDITS.md`.

## Could not open / open questions

- Nov 10 and Nov 17 Council minutes or action synopsis (not posted); vote counts; the vacation resolution's outcome.
- The 2016 agreement itself (Ordinance No. 29685) and the 2026 addendum (ER26-132) were not opened.
- Stage: "entitled" vs "partial" (two pre-existing buildings, about 12% of the allowed area).
- Staff report site figures sum to 4,155,350 sq ft / about 85.6 acres vs the agreement's 4,151,350 / 86.35.


---

<a id="river-oaks-station"></a>

# Official-source findings: River Oaks Station transit-oriented development (`river-oaks-station`)

Checked 2026-11-23. Local copies: `data/raw/official/new-2026-11-23/river-oaks-station/` (git-ignored).

URL shorthand:
- `PAGE` = `https://www.vta.org/projects/river-oaks-station-transit-oriented-development` (VTA project page)
- `STUDY` = `https://www.vta.org/sites/default/files/2026-04/VTA-RiverOaks-Final-Report-3-25-26.pdf`
  (River Oaks Station Access Study, final report, Mar 25, 2026; sha256 `e05f8db9…5799`)
- `BOARDS` = `https://www.vta.org/sites/default/files/2026-03/River-Oaks-January-2026-Open-House-Display-Boards.pdf.pdf`
  (Eden Housing open house boards, Jan 31, 2026, posted by VTA)
- `FS` = `https://www.vta.org/sites/default/files/2025-02/FS-RiverOaksTOD-ENG%20%281%29.pdf` (VTA fact sheet, Jan 2025)
- `MEMO` = `https://santaclaravta.iqm2.com/Citizens/Detail_LegiFile.aspx?Frame=&MeetingID=4418&MediaPosition=&ID=9730&CssClass=`
  (Board Action 9730, "Developer Selection for River Oaks TOD Negotiations", approved Oct 2, 2025)
- `MIN` = `https://santaclaravta.iqm2.com/Citizens/FileOpen.aspx?Type=15&ID=3040&Inline=True` (Board minutes, Oct 2, 2025)

## Facts

| Fact | Value | Source | Quote |
|---|---|---|---|
| Site | VTA HQ and park-and-ride, N First St at River Oaks Pkwy | PAGE | "an 18-acre property located at the corner of North First Street and River Oaks Parkway in North San José" |
| Address | 3331 North First Street | FS | "The River Oaks campus is located at 3331 North First Street in San Jose, California." |
| Acres | 17 (STUDY, FS) or 18 (PAGE) | STUDY p. 1; FS; PAGE | "VTA plans to develop their 17-acre headquarters site and park-and-ride lot" / "the 17-acre River Oaks site" |
| Full build-out | 1,095 homes; 333,150 sq ft office; 20,990 sq ft commercial | STUDY printed p. 24 (PDF p. 27) | "VTA envisions that the full build-out of the TOD site will include 1,095 residential units, 333,150 square feet of office space, and 20,990 square feet of commercial space." |
| Phase 1 | Eden Housing, 328 homes, southwest of site, park extension | STUDY p. 24 | "Eden Housing's proposal includes 328 residential units in Phase 1, along with a southward extension of Riverview Park to the parcel boundary." |
| Phase 1 detail | 328 homes, 100% affordable, two buildings, about 99 units/acre, 30%-70% AMI, 67 parking spaces | MEMO | "Eden Housing proposes a 328-unit, 100% affordable housing development across two buildings, delivered in two phases." |
| Phase 1 area | approx. three acres | MEMO | "a Request for Proposals (RFP) for an approximately three-acre portion of the site at the April 3, 2025, Board meeting" |
| Later phases | market-rate homes, retail, commercial | MEMO | "Future phases of development at River Oaks are expected to include market-rate residential use, retail, and commercial uses." |
| Affordability rule | 25% of homes on a site | FS | "25% of housing on a particular site must be affordable" |
| Board action | Oct 2, 2025: ENA with Eden, 12 months + two 6-month options; Mercy Housing alternate; ayes 12, noes 0 | MIN p. 11; MEMO | "M/S/C (Cohen/Foley) to authorize the General Manager/CEO to enter into an Exclusive Negotiations Agreement (ENA) with Eden Housing for a term of twelve (12) months with two optional six (6) month extensions" |
| TOD site since | 2009 | MEMO | "The Board of Directors added the site to VTA's TOD portfolio in 2009." |
| HQ move | new HQ acquired May 2025; move anticipated 2026; buildings to be demolished | MEMO | "In May 2025, VTA acquired its new headquarters in Downtown San José ... the existing structures at River Oaks will be demolished" |
| Open houses | Feb 13, 2025 (VTA); Jan 31, 2026 (Eden) | PAGE | "Eden Housing hosted a community open house on January 31, 2026, at the River Oaks Cafe" |
| Schedule | entitlements hoped mid-2027; permits and financing through 2029; construction through 2031; occupancy 2032 | BOARDS | "We hope to receive entitlements approval by mid 2027. ... We expect building occupancy in 2032." |
| Boards' Phase 1 size | up to 350 apartments, 100% affordable rental; park-and-ride stays open | BOARDS | "Up to 350 apartments" / "Park & Ride to remain open during these phases" |

## Boundary

`data/boundaries/river-oaks-station.geojson`, from `pipeline/bam_pipeline/sites/boundary_river_oaks_station.py`:
the Santa Clara County parcel (`https://data.sccgov.org/d/ubcd-cewv`) with situs 3331 N 1st St, APN 097-06-032.
**17.5 acres drawn against VTA's 17 acres (STUDY, FS) / 18 acres (PAGE).** Accuracy "approximate": the parcel is
matched by VTA's address and by the layout in STUDY Figure 9 (site between North First Street and the Guadalupe
River); no VTA document read names the APN or gives a surveyed map.

## Hosts to add

None (`vta.org`, `santaclaravta.iqm2.com` and `sccgov.org` are accepted).

## Credits

None new: Santa Clara County parcels are already credited; add this project to that entry in `data/CREDITS.md`.

## Could not open / open questions

- The City of San José's permit system was not searched; no City application was found in what was read.
- The Board memo's attachments (review panel summary, comparison matrix, proposal imagery, slides) were not opened.
- Source of the full build-out numbers ("VTA envisions"); STUDY cites no plan. The affordable count (328) is Phase 1 only.
- 17 vs 18 acres; 328 vs "up to 350" homes in Phase 1; whether the ENA is signed.
- The Oct 2, 2025 minutes head item 8.1 "Developer Selection for Great Mall" while the motion and agenda are River Oaks.
- The lead file cites the build-out quote at "p. 23"; it is on printed p. 24 (PDF p. 27).


---

<a id="sonoma-county-administration-center"></a>

# Official-source findings: County Administration Center Redevelopment (Santa Rosa; County of Sonoma)

Checked 2026-11-23. Record: `sonoma-county-administration-center.json`. Boundary:
`data/boundaries/sonoma-county-administration-center.geojson`, written by
`pipeline/bam_pipeline/sites/boundary_sonoma_county_administration_center.py`. **Include**, stage
**entitlement** (Draft EIR out, Final EIR and approval pending). Boundary only; no massing.

How it was read. Reachable: CEQAnet (records and attachments), `permitsonoma.org` (the "Significant EIRs"
page), the Legistar web API for the County (`webapi.legistar.com/v1/sonoma-county/`: matters, texts,
histories, attachment lists) and the County's parcel service (`socogis.sonomacounty.ca.gov`). Not reachable:
`sonoma-county.legistar.com` (the public Legistar pages) and `sonoma-county.legistar1.com` (attachment PDFs:
staff "Summary Report" PDFs, presentations, the ZGF concept report), `share.sonoma-county.org` (EIR
appendices). The Board items were therefore read as the staff-report text the API returns
(`MatterTextPlain`), not as PDFs. Local copies: `data/raw/official/new-2026-11-23/sonoma-county-administration-center/`
(git-ignored). Page numbers are PDF pages unless a document page is given.

URL shorthand:
- `CEQA` = `https://ceqanet.lci.ca.gov/2024121124/4` (Draft EIR record, received 7/15/2026)
- `NOA` = `https://ceqanet.lci.ca.gov/2024121124/4/Attachment/WUGexa` (notice of availability, 6 pp.)
- `DEIR` = `https://ceqanet.lci.ca.gov/2024121124/4/Attachment/GDKLEz` (Draft EIR, 437 pp.; sha256 `3f4cbf75…f5849`)
- `NOP2` = `https://ceqanet.lci.ca.gov/2024121124/2/Attachment/TEuoU5` (recirculated NOP, June 10, 2025); record `https://ceqanet.lci.ca.gov/2024121124/2`
- `NOP1` = `https://ceqanet.lci.ca.gov/2024121124` (first NOP record, received 12/24/2024)
- `PS` = `https://permitsonoma.org/divisions/planning/projectreview/significanteirs`
- `LEG/<id>` = `https://webapi.legistar.com/v1/sonoma-county/matters/<id>` (and `/texts/<n>`, `/histories`)

## Hosts to add to `src/projects/official.ts`

- Prefix `webapi.legistar.com/v1/sonoma-county/`: the County of Sonoma Board of Supervisors' Legistar
  (the same vendor API already accepted for sfgov, santaclara, bart, solano). Needed for the five Board
  items in the record's `sources`. If the editor prefers the public pages, `sonoma-county.legistar.com`
  would be the host, but it could not be opened from here, so no such URL is in the record.
- `socogis.sonomacounty.ca.gov` (County of Sonoma GIS; already used by the pipeline as `SONOMA_PARCELS`
  for Esmeralda) is used only as a check and is not in `sources`; nothing to add for it.
- `permitsonoma.org` is already listed.

## Lead check

| lead said | official | verdict |
|---|---|---|
| up to 1,500 homes, up to seven stories | "up to 1,500 residential units ... Residential buildings would be up to seven stories in height" (NOA p. 2) | confirmed |
| approx. 250,000 sq ft office building | "an approximately 250,000-square-foot County office building, including a Board of Supervisors chamber" (NOA p. 2) | confirmed; the Oct 6, 2026 staff report now says "approximately 241,320 square feet" |
| 7,000 to 13,000 sq ft ECC | "a 7,000- to 13,000-square-foot Emergency Coordination Center" (NOA p. 2) | confirmed |
| up to 20,000 sq ft retail | "up to 20,000 square feet of retail/commercial space" (NOA p. 2) | confirmed |
| on 14.6 acres of the campus | "up to approximately 1,500 residential units and 20,000 square feet of retail/commercial space over 14.6 acres" (DEIR p. 45, doc p. 2-6); "in an area of the site measuring approximately 14.6 acres" (DEIR p. 32) | **corrected**: 14.6 acres is the residential site only. CEQAnet "Total Acres 14.6". The whole Project Boundary traces to 27.2 acres |
| Draft EIR July 15, 2026; comments to Aug 28; hearing Aug 18 | "Public Review Period: July 15, 2026 through August 28, 2026"; "A public hearing will be held before the Board of Supervisors on Tuesday, August 18, 2026" (NOA p. 1) | confirmed; the hearing was held ("Approved as recommended", LEG/14923/histories) |
| beside a SMART line | CEQAnet lists "Railways: Sonoma-Marin Area Rail Transit"; an objective is to "Provide access to public transportation and SMART from County Administration Center" (DEIR p. 51) | not stated as adjacent; left out of the record |

## Official values

| fact | value | source | quote |
|---|---|---|---|
| lead agency / sponsor | County of Sonoma; Sonoma County Public Infrastructure | DEIR p. 40 (2-1) | "2.1 Project Sponsor Sonoma County Public Infrastructure" |
| location, APN | part of the County Administration Center, APN 180-030-012 | DEIR p. 40 | "would occur on a portion of the existing County Administration Center (CAC), located on Sonoma County Assessor's Parcel Number (APN) 180-030-012" (the 2025 NOP record's "180-030-012" matches; the Draft EIR record on CEQAnet has "120-030-012", a typo) |
| who approves | the County, not Santa Rosa | DEIR p. 41 | "even though the County-owned property is located within the City of Santa Rosa, the City's General Plan and zoning ordinances do not apply to the project site" |
| office building | approx. 250,000 sq ft, no more than five stories, 3,500 sq ft chamber, up to about 1,200 employees | DEIR pp. 44-45 | "an approximately 250,000-square-foot office building ... The building would be no more than five stories." |
| County buildings in all | up to 263,000 sq ft | DEIR p. 46, Table 2-1 | "Building Square Footage 185,500 up to 263,000" |
| demolition | five buildings, 185,500 sq ft | DEIR p. 49; Table 2-1 | "the demolition of five existing buildings on the project site" |
| homes | up to 1,500, max seven stories, 25 residential buildings | DEIR p. 45; Table 2-1 | "up to approximately 1,500 residential units"; "Total Residential Buildings N/A 25" |
| retail | 20,000 sq ft | DEIR p. 45 | "20,000 square feet of retail/commercial space" |
| affordability | "up to 70 percent" | LEG/14923/texts/17790 | "up to 1,500 residential units with up to 70 percent being affordable residential units" |
| Housing Element | 200 homes, at least 180 affordable | DEIR p. 44 | "to accommodate development of 200 housing units ... at least 180 units affordable to lower-income households" |
| parking | approx. 1,050 stalls, 5.5 acres, under a 1 MW solar microgrid | DEIR p. 51 | "approximately 5.5 acres of surface parking, comprising approximately 1,050 parking stalls" |
| level of review | offices project-level, housing programmatic | NOA p. 2 | "The residential and retail/commercial component is analyzed at a programmatic level because future residential development applications, building layouts, and detailed design characteristics have not yet been determined." |
| construction | 2027 at the earliest; housing by 2031 (EIR assumption) | DEIR p. 49 | "Construction would commence in 2027 at the earliest."; "development of all 1,500 residential units ... by 2031" (an analysis assumption; not put in the timeline) |
| first NOP | received 12/24/2024: 300,000 sq ft office, up to 1,000 homes | NOP1 | "a 300,000- square-foot office building ... up to 1,000 residential units" |
| recirculated NOP | June 10, 2025; comments to July 10; scoping June 24 | NOP2 p. 1 | "This Recirculated NOP will supersede the original NOP"; "on June 24, 2025 from 6:00 p.m. to 8:00 p.m." |
| original jurisdiction | May 13, 2025 | LEG/14923 text; LEG/13507 | "On May 13, 2025 the Board of Supervisors exercised original jurisdiction over the environmental review of the proposed project" |
| scope decision | July 23, 2024 ("Approved as amended") | LEG/12238; LEG/14710 text | "July 23, 2024 (2024-0759) Approval of project scope refinements and direction to proceed with environmental" |
| architect | ZGF Architects, contract Dec 10, 2024 | LEG/14923 text | "December 10, 2024 - Board awarded Architectural & Engineering contract for the new County Government Center to ZGF Architects, LLP" |
| CMAR | McCarthy, Oct 6, 2026, preconstruction not to exceed $675,000 | LEG/14710 text and histories | "Award a contract for Construction Manager at Risk ... to McCarthy Building Companies, Inc. ... for an amount not to exceed $675,000"; history "Approved as recommended", 2026-10-06 |
| current office size | approx. 241,320 sq ft, about 890 employees | LEG/14710 text | "currently planned to include approximately 241,320 square feet and accommodate about 890 full-time employees" |
| next | hearing on the Final EIR and project "scheduled" for December 2026; staff back Jan/Feb 2027 on costs | LEG/14923 text; LEG/14710 text | "a hearing is scheduled to be held in December 2026 where the Board will decide to certify the Final EIR and approve the Project"; "Staff will return to the Board in January/February of 2027" |

## Boundary

Traced from DEIR Figure 2-2, "Project Site Location" (PDF p. 43, doc p. 2-4): one 1797 x 1293 px aerial image
with a yellow "Project Boundary". The line is picked by colour and closed; the photo is placed on
OpenStreetMap building footprints with `line_georef.register_buildings` (117 tiles used, 11 dropped; RMS
1.25 m, median 1.07 m, max 3.07 m; scale 0.445 m/px against 0.442 from the 0-300 ft scale bar; rotation
0.6°). **27.2 acres** as drawn. Check against the County's parcel for APN 180-030-012
(`socogis.sonomacounty.ca.gov/map/rest/services/CRAPublic/ParcelsPublicShapeFile/FeatureServer/0`): one
feature, 47.9 acres (the whole campus); 99.7% of the traced site lies inside it (0.09 acre outside). The
parcel is not the site, so `accuracy` is "traced". Official acreage: none for the whole site; 14.6 acres for
the residential site (Figure 2-4 shows it as roughly the eastern half, which fits).

Credits to add to `data/CREDITS.md`: none new for a dataset. The boundary is "traced facts from a public
County of Sonoma document", georeferenced on OpenStreetMap footprints via Overture (ODbL), like the other
traced boundaries. If the parcel check is to be credited: Sonoma County parcels (already credited for
Esmeralda, if listed there).

## Could not be opened

- `sonoma-county.legistar.com` and `sonoma-county.legistar1.com` (public agenda pages, staff report PDFs,
  presentations, the ZGF Concept Report); `share.sonoma-county.org` (EIR appendices).
- The permitsonoma.org copies of the NOA and Draft EIR were not downloaded (same documents as on CEQAnet).

## Open questions

- Whether the December 2026 hearing on the Final EIR and project approval is still on schedule.
- Whole-site acreage (no official figure).
- Affordable share ("up to 70 percent" appears only in the staff report).
- Office size: 250,000 (Draft EIR) vs approximately 241,320 sq ft (Oct 2026 staff report).
- The name: CEQAnet's title is "County Administration Center Redevelopment Project"; the Draft EIR's own
  header and the Board items call it the "Sonoma County Government Center Project".


---

<a id="san-carlos-northeast-area"></a>

# Official-source findings: San Carlos Northeast Area Specific Plan (City of San Carlos)

Checked 2026-11-23. Record: `san-carlos-northeast-area.json` (a plan-scale record like `moffett-park`).
Boundary: `data/boundaries/san-carlos-northeast-area.geojson`, written by
`pipeline/bam_pipeline/sites/boundary_san_carlos_northeast_area.py`. Stage **entitled** (plan adopted June
2026). Boundary only; no massing.

How it was read. Reachable: CEQAnet (five records and their attachments) and `data.smcgov.org` (County
parcels). Refused by the proxy: `www.cityofsancarlos.org`, `www.sancarlosnortheastplan.com` (the plan's
website, where the notices say the Final EIR and the record of approval are), `sancarlosca.legistar.com`,
`gis.cityofsancarlos.org`, `www.arcgis.com`. So the adopted plan, the staff reports, resolutions and
ordinance were **not** read; everything below is from the CEQA filings. Local copies:
`data/raw/official/new-2026-11-23/san-carlos-northeast-area/` (git-ignored). Page numbers are PDF pages
unless a document page is given.

URL shorthand (all `https://ceqanet.lci.ca.gov/2024070063...`):
- `NOD2` = `/5` (record, received 6/25/2026) and `/5/Attachment/KoW7AA` (the notice, signed June 23, 2026)
- `APNS` = `/5/Attachment/VrAgFO` ("Northeast Area Specific Plan - APNs", 4 pp.; sha256 `b55ba133…c65e`)
- `NOD1` = `/4` (record, received 6/9/2026) and `/4/Attachment/jd6Zt5` (the notice, signed June 9, 2026)
- `FEIR` = `/3` (record, received 5/7/2026), `/3/Attachment/wRC42Y` (Final EIR, May 2026, 66 pp.),
  `/3/Attachment/W5ABj7` (notice of completion)
- `DEIR` = `/2` (record, received 2/26/2026), `/2/Attachment/8egJZ1` (Draft EIR, March 2026, 370 pp.; sha256
  `8cb7df9f…f5849`), `/2/Attachment/GWY7Rc` (notice of availability, Mar 2, 2026)
- `NOP` = the bare record (received 7/2/2024)

## Hosts to add to `src/projects/official.ts`

None. Every source is on `ceqanet.lci.ca.gov` or `data.smcgov.org` (`smcgov.org` is listed). If a later
pass can reach them, the City's hosts would be `cityofsancarlos.org` and `sancarlosnortheastplan.com` (the
City's plan website, named in both notices of determination as where the Final EIR is available).

## Lead check

| lead said | official | verdict |
|---|---|---|
| net increase of 1,890 homes over about 20 years | "would be built out over an approximate 20-year period and would allow for a net increase of 1,890 residential units (no residential units exist within the Plan area currently)" (NOD2 record) | confirmed |
| 145 acres | "145 acres in the northeast portion of San Carlos (San Mateo County)" (NOD1, NOD2); "approximately 145 acres" (DEIR p. 35, doc p. 4) | confirmed |
| 4,248,000 sq ft industrial/R&D, 180,000 office, 80,000 commercial | FEIR notice of completion: "Office: Sq.ft. 180,000 ... Commercial: Sq.ft. 80,000 ... Industrial: Sq.ft. 4,248,000"; DEIR record: "Industrial (includes R&D)(Sq. Ft. 4248000 ...)" | confirmed; they sum to the DEIR's 4,508,000 |
| heights up to 155 ft | "a bonus maximum building height of 155 feet through a community benefits program for certain land use designations" (DEIR NOA p. 2); "a maximum height allowance of 155 feet above mean sea level" (DEIR p. 47) | confirmed, with the "above mean sea level" qualifier |
| adopted; NODs June 9 and June 25, 2026 | NOD1: approved "6/8/26", signed "June 9, 2026"; NOD2: approved "6/22/26", signed "June 23, 2026", received 6/25/2026 | confirmed |
| Draft EIR Feb 26, 2026 | CEQAnet received 2/26/2026; review "commencing on March 2, 2026, and ending at 5:00 p.m. on April 16, 2026" (NOA p. 1) | confirmed (timeline uses the release date, Mar 2) |

## Official values

| fact | value | source | quote |
|---|---|---|---|
| lead agency / sponsor | City of San Carlos | NOA p. 1 | "Project Sponsor: City of San Carlos" |
| bounds | Belmont Creek, U.S. 101, rear lot lines on Northwood and Fairfield drives, PAMF's southeast line, Old County Road | DEIR p. 35 | "roughly bound by Belmont Creek, U.S. Highway 101 (U.S. 101), the western property lines of the residential parcels along Northwood Drive ... and Old County Road" |
| capacity | 1,890 homes; 4,508,000 sq ft non-residential (net increase) | DEIR p. 41, Table 2.4-1 | "Non-Residential 4,508,000; Residential 1,890,000 (1,890 units, assuming 1,000 sq.ft./unit)" |
| horizon | about 20 years, through 2045 | DEIR p. 41 | "over an approximate 20-year period, through 2045" |
| mixed-use land | about 28 acres at 75-90 du/acre | DEIR p. 41 | "portions of the Plan (approximately 28 acres) would be reclassified to Mixed-Use, 75-90 du/acre" |
| heights | 75 to 100 ft base; 155 ft above mean sea level with bonus; 35 ft stepdown | DEIR p. 47 | "a height ranging from 75 to 100 feet from finished grade"; "all buildings within 130 feet of the rear lot line of a single-family residential property would be required to stepdown to 35 feet" |
| open space rule | 15% of site on properties over one acre | DEIR p. 63, Table 2.4-7 | "new development shall dedicate 15 percent of the total site area toward open space" (not put in `openSpaceAcres`) |
| General Plan Reset | May 27, 2025 | DEIR p. 41 | "On May 27, 2025, the City Council certified the 2045 General Plan Reset Final EIR and adopted the 2045 General Plan Reset." |
| Final EIR | May 2026; filed 5/7/2026 | FEIR record; FEIR p. 3 | "Draft EIR ... was circulated ... for a 46-day review period from March 2, 2026 through April 16" |
| approvals | June 8 and June 22, 2026 | NOD1, NOD2 | "has approved the above described project on 6/8/26"; "... on 6/22/26" |
| findings | significant effect; EIR; mitigation; overriding considerations adopted | NOD1, NOD2 | "A statement of Overriding Considerations [was] adopted for this project." |
| significant impacts | air quality, greenhouse gases | NOA p. 2 | "Significant and Unavoidable: Air Quality, Greenhouse Gas Emissions" |
| anticipated adoption | June 2026 | NOA p. 1 | "consideration of approval of the proposed Northeast Area Specific Plan (NEASP), anticipated in June 2026" |

Program fields: `homes` 1,890; `commercialSqftTotal` 4,508,000 (the DEIR's stated non-residential total).
`officeLabSqft` is left null because no document states an office-plus-lab figure (the split is 4,248,000
industrial including R&D, 180,000 office, 80,000 commercial). If the editor wants the Moffett Park
treatment ("office, industrial and R&D" in `officeLabSqft`), the sum of the first two is 4,428,000, which
is arithmetic, not a quoted number.

## Boundary

No City plan-area layer could be reached. The boundary is the County of San Mateo's parcels
(`https://data.smcgov.org/d/nr6j-72z7`, Public Domain) for the City's own APN list (`APNS`): 87 APNs in 44
blocks, all 87 found in the County layer. Parcels alone: 124.3 acres. Joined across the streets inside the
area (a 34 m closing, which fills gaps up to 68 m, the widest being Industrial Road at Belmont Creek) and
with enclosed street land filled: **140.0 acres** against the City's "approximately 145 acres". The
difference is the bordering half-streets, creek and highway edge that a plan line takes in and parcel
lines don't. Checked by eye against DEIR Figure 2.1-3, "Aerial photograph of the project site" (PDF p. 38):
same outline. `accuracy`: "approximate" (parcels standing in for the plan line). A trace of Figure 2.1-3
was not needed.

Credits to add to `data/CREDITS.md`: San Mateo County parcels are already credited (Redwood Life, Tanforan,
Redwood City ferry); add this project to that entry's list. License: Public Domain (County of San Mateo).

## Could not be opened

- The adopted specific plan, the Council and Planning and Transportation Commission staff reports,
  resolutions and ordinance (City website, plan website, agenda system all refused).
- The DEIR appendices (not needed).

## Open questions

- What exactly was approved on June 8 vs June 22, 2026, and the resolution/ordinance numbers.
- Whether the adopted plan differs from the Draft EIR's project (capacity, heights, land use map).
- Affordable housing requirements under the plan.
- Projects filed under the plan since adoption (none looked for: no City source reachable).


---

<a id="guadalupe-quarry-innovation-center"></a>

# Official-source findings: Guadalupe Quarry Innovation Center (Brisbane, San Mateo County)

Documents downloaded 2026-11-23; read, and CEQAnet and the City page re-checked, 2026-12-01 (the record's
`lastVerified` is therefore 2026-12-01, not the brief's 2026-11-23). Record:
`guadalupe-quarry-innovation-center.json`. Boundary: `data/boundaries/guadalupe-quarry-innovation-center.geojson`,
written by `pipeline/bam_pipeline/sites/boundary_guadalupe_quarry_innovation_center.py`. Stage
**entitlement** (revised NOP, recirculated Draft EIR pending). Boundary only; no massing.

How it was read. Reachable: CEQAnet, `www.brisbaneca.gov` (the City's project page, HTML),
`data.smcgov.org`. Not tried: the City's DocumentCenter PDFs and CivicClerk agendas. Overture's S3 release
used by `traced_boundaries.streets` was no longer there on 2026-12-01, which is one reason Figure 2 was not
traced. Local copies: `data/raw/official/new-2026-11-23/guadalupe-quarry-innovation-center/` (git-ignored).

URL shorthand:
- `REC5` = `https://ceqanet.lci.ca.gov/2022060358/5` (record, NOP received 8/5/2026)
- `NOP` = `https://ceqanet.lci.ca.gov/2022060358/5/Attachment/WghDjT` (corrected revised NOP, 6 pp.; sha256 `30404f40…cbc9`)
- `NOC` = `https://ceqanet.lci.ca.gov/2022060358/5/Attachment/Ay3Zwd` (notice of completion)
- `REC3` = `https://ceqanet.lci.ca.gov/2022060358/3` (Draft EIR of 10/7/2024, warehouse scheme)
- `REC2` = `https://ceqanet.lci.ca.gov/2022060358/2` (NOP of 12/15/2022); `REC1` = the bare record (NOP of 6/16/2022)
- `CITY` = `https://www.brisbaneca.gov/Facilities/Facility/Details/Guadalupe-Quarry-Redevelopment-Project-29`

## Hosts to add to `src/projects/official.ts`

None. `www.brisbaneca.gov` passes the `.gov` rule; `ceqanet.lci.ca.gov` and `smcgov.org` are listed.

## Lead check

| lead said | official | verdict |
|---|---|---|
| approx. 895,000 sq ft two-story light fabrication building, max height approx. 86 ft | "The proposed two-story light fabrication building would have a footprint of approximately 448,000 square feet, with a total area of approximately 895,000 square feet, and a maximum height of approximately 86 feet." (NOP p. 2) | confirmed; CITY says "894,718 square foot" |
| 213,476 sq ft parking garage | "a 213,476 square-foot three level parking garage" (NOP p. 1) | confirmed |
| 49.9 MW substation | "a 49.9-megawatt electrical substation and switching station" (NOP p. 1) | confirmed |
| about 153 acres, 82 kept as open space | "a total of approximately 153 acres"; "the Project would preserve 82 acres of the Project site as dedicated public open space ... or conserved habitat under a conservation easement" (NOP pp. 2-3) | confirmed; REC5 lists "Total Acres 154" |
| revised NOP Aug 5, 2026, corrected Aug 6, comments to Sept 8 | "First Issued on August 5, 2026 and corrected on August 6, 2026"; "began on August 6, 2026, and ends on September 8, 2026, at 5:00 p.m." (NOP pp. 1, 4) | confirmed |
| earlier 1,319,000 sq ft warehouse, 2024 Draft EIR, suspended Feb 2025 | "a total area of approximately 1,319,000 square feet" (REC2); "In October 2024, the City circulated a Draft EIR ... In February 2025, the application and EIR processes were suspended at the direction of the applicant" (NOP p. 2) | confirmed |

## Official values

| fact | value | source | quote |
|---|---|---|---|
| applicant | Orchard Partners, LLC | NOP p. 2; CITY | "In November 2025, Orchard Partners, LLC, filed applications with the City to construct and operate the Proposed Project" |
| lead agency | City of Brisbane | NOP p. 1 | "Lead Agency: City of Brisbane" |
| address | 1 Quarry Road | NOP p. 1 | "Project Location: 1 Quarry Road, Brisbane, San Mateo County" |
| jurisdiction | unincorporated County, Brisbane sphere of influence | NOP p. 2 | "located in unincorporated San Mateo County and within the City of Brisbane's Sphere of Influence" |
| quarry property | approx. 146 acres | NOP p. 2 | "the approximately 146-acre existing quarry property" |
| annexation | approx. 104 acres, 36 of them open space under easement | NOP p. 3 | "annexation of approximately 104 acres of the Project site into the City of Brisbane, of which 36 acres would be designated open space protected via a conservation easement" |
| County open space | 46 acres | CITY | "an additional 46 acres would be offered for dedication to the County as public open space" |
| substation site | approx. 2.6 acres | NOP pp. 2-3 | "on an approximately 2.6-acre area in the western portion of the site" |
| towers | three, approx. 200 ft, one off-site | NOP p. 3 | "a new approximately 200-foot-tall electrical transmission tower at the western end of an existing PG&E natural gas easement" |
| no data center | stated | NOP p. 1 | "The Proposed Project would not include a data center." |
| employees | 1,694 | REC5 | "Commercial (Acreage includes access improvements)(Sq. Ft. 895000, Acres 69, Employees 1694)" |
| applications | GPA and pre-zoning July 2021; design permit Nov 2022; revised Nov 2025 | CITY; NOP p. 2 | "submitted a General Plan Amendment and a Pre-Zoning application with the City in July 2021"; "November 4, 2025 The project applicant ... submitted a revised scope" |
| scoping | Sept 1, 2026, 6:30 p.m. | NOP p. 1 | "A scoping session will be held on September 1, 2026, at 6:30 p.m." (scheduled; that it took place was not confirmed) |
| status | "Under Review" | CITY | "Project Status: Under Review" |
| Draft EIR timing | anticipated fall 2026 (Nov 2025 update) | CITY | "the release of the Draft EIR is anticipated for the fall of 2026" |
| may change | stated | NOP p. 2, footnote 1 | "elements of the Proposed Project may be subject to continued refinement" |

Program fields: `commercialSqftTotal` 895,000 (the building; the garage is separate), `openSpaceAcres` 82.
`officeLabSqft` is null: office and R&D are accessory uses with no figure.

## Boundary

CEQAnet (REC5) lists seven APNs: 005-270-110, -100, -090, -080, -070, 005-260-480, -470. The notice of
completion lists four (005-270-110, -090, -080, -070), the same as the 2022 record. In the County of San
Mateo parcel layer (`https://data.smcgov.org/d/nr6j-72z7`, Public Domain): 005-270-110 135.36 acres, -070
5.70, -080 2.23, -090 1.04 (the quarry property, **144.3 acres**); 005-270-100 7.92 (a utility strip
running north-west), 005-260-480 19.47 and 005-260-470 9.79 (parcels east of the quarry that Quarry Road
crosses). All seven: 181.6 acres, well over the stated 153, so the three are left out and the boundary is
the four quarry parcels: 144.3 acres drawn against "approximately 153 acres" for the project site
("approximately 146" for the quarry property). Not drawn: the portions of Quarry Road, the secondary
access route to South Hill Drive and the off-site tower of NOP Figure 2 (PDF p. 6), about 9 acres by
difference. The shape matches Figure 2's main outline by eye. `accuracy`: "approximate".

Figure 2 also shows building footprints (light fabrication building, parking garage, substation,
switching station, amenity areas) on an aerial with a scale bar: a massing could be traced from it later.

Credits to add to `data/CREDITS.md`: San Mateo County parcels are already credited; add this project to
that entry. License: Public Domain (County of San Mateo).

## Could not be opened / not opened

- The City's DocumentCenter files (the corrected NOP copy, "Quarry Road Full Plan Set - May 8, 2026", the
  prior Draft EIR folder) and Brisbane's CivicClerk agendas: not tried.
- The 2024 Draft EIR PDF (superseded scheme): not read; its figures come from the CEQAnet records.

## Open questions

- Has the recirculated Draft EIR been released? CEQAnet had four documents, the latest the Aug 2026 NOP,
  on 2026-12-01.
- Exact building size (895,000 approx. vs 894,718).
- Whether the Sept 1, 2026 scoping session took place as scheduled (the record's timeline lists it).
- The exact project-site line along Quarry Road.


---

<a id="harvest-lombardo-ranch"></a>

# Harvest and Lombardo Ranch master plans (Dixon) — research note

Researched 2026-11-23; CEQAnet re-opened 2026-12-01 (still two documents under SCH 2025070838, no draft EIR).
All sources are on `ceqanet.lci.ca.gov`. Downloads: `data/raw/official/new-2026-11-23/harvest-lombardo-ranch/`.

| Fact | Value | Source (page) | Quote |
|---|---|---|---|
| Lead agency, title | City of Dixon; Harvest Master Plan, Lombardo Ranch Master Plan, Southeast Annexation, and General Plan Amendment Project | https://ceqanet.lci.ca.gov/2025070838/3 | "Lead Agency City of Dixon" |
| Stage | Reissued NOP, June 26, 2026; comments to July 27, 2026 | NOP https://ceqanet.lci.ca.gov/2025070838/3/Attachment/sdMAss p. 1 | "the NOP public review period will begin on June 26, 2026 and end on July 27, 2026 at 5:00 pm" |
| First NOP | July 21, 2025 | NOP p. 1; first NOP https://ceqanet.lci.ca.gov/2025070838/Attachment/_Eclb8 p. 1 | "The City previously released a Notice of Preparation (NOP) for the Project on July 21, 2025" |
| First NOP programme | up to 8,752 homes | https://ceqanet.lci.ca.gov/2025070838 ; first NOP | "a phased, mixed-use community of up to 8,752 residential units" |
| Scoping meeting | July 13, 2026, 7:00 pm, Dixon City Hall | NOP pp. 1-2 | "Monday, July 13, 2026 at 7:00pm" |
| Project area | 4,233 acres | NOP p. 3, Table 1 | "The Project site comprises approximately 4,233 acres of land" |
| Annexation area | approx. 2,033 acres | NOP p. 6 | "annexing approximately 2,033 acres of unincorporated Solano County land" |
| Harvest acres | 999 | NOP Table 1 (p. 3), Table 3 | "Harvest at Dixon Project 999" |
| Lombardo acres | 147 (150 with frontage) | NOP p. 9 | "has a project site area of 147 acres; however, when including frontage roadway improvements, the overall development area would total 150 acres" |
| Non-participating | 887 acres, no land use change | NOP Table 1, p. 7 | "no specific development is proposed on these parcels at this time" |
| Harvest homes | up to 6,300 | NOP pp. 6, 7; Table 3 | "a phased, mixed-use community of up to 6,300 residential units" |
| Harvest mix | 2,638 low-density; 1,780 + 842 + 1,040 medium-density | NOP Table 3 (pp. 8-9) | "Residential – Low-Density (5-10 du/ac) 362.1 2,638" |
| Harvest non-residential | Campus mixed-use 677,358 sq ft (31.1 ac); commercial mixed-use 108,900 sq ft (10.0 ac); school 12.0 ac; fire station 2.5 ac; open space 98.2 ac; detention 101.9 ac | NOP Table 3 | "Campus Mixed-Use 31.1 -- 677,358" |
| Harvest build-out | four phases, about 300 homes a year, 20 to 25 years | NOP p. 8 | "approximately 300 homes per year taking place over approximately 20 to 25 years for full buildout" |
| Lombardo homes | up to approx. 825 single-family | NOP p. 9, Table 4 | "up to approximately 825 single-family residential dwelling units" |
| Lombardo commercial | max 20,000 sq ft | NOP p. 9 | "The commercial structure would have a maximum square footage of 20,000 square feet." |
| Lombardo parks, phasing | 5.0 ac central park, 5.0 ac linear park; three phases, 8 years | NOP p. 9, Table 4 | "expected to occur over 8 years" |
| Totals | 7,125 homes; 806,258 sq ft commercial | NOC https://ceqanet.lci.ca.gov/2025070838/3/Attachment/J5xXtZ p. 1 | "Residential: Units 7,125 ... Commercial: Sq.ft. 806,258" (= 677,358 + 108,900 + 20,000) |
| Next step | Draft EIR; Planning Commission review anticipated early 2027 | NOP p. 2 | "It is anticipated, but is not yet determined, that in early 2027 ... the Planning Commission will review the Draft EIR" |
| Approvals needed | GPA, zoning/prezoning, master planned development, development agreement; LAFCO annexation and SOI | NOP p. 10 | "Approval of annexation by Solano County LAFCO" |
| APNs | Harvest: 0112080030, 0112080040, 0112080070, 0112040030, 0112040140, 0112040040, 0112040060, 0112040160, 0112040170, 0116020050, 0116020040, 0112040230. Lombardo: 0116040070, 0116040060 | NOP p. 4 | (lists) |

The reissued Notice of Availability (https://ceqanet.lci.ca.gov/2025070838/3/Attachment/cHjlUL) repeats the description.

## Boundary

`data/boundaries/harvest-lombardo-ranch.geojson`, by `pipeline/bam_pipeline/sites/boundary_harvest_lombardo_ranch.py`.
Accuracy **approximate** (traced). Source: reissued NOP Figure 1, PDF p. 15 (a 5100 x 6600 px raster, "Revised: 06/26/2026"),
sha256 85d8cb48…e9d9. The cyan-hatched Harvest at Dixon and purple-hatched Lombardo Ranch areas, grown to the middle of the red
annexation outline and the Pedrick Parkway stripe where those cover an edge. Georeference: base-map street pixels on
OpenStreetMap (Overture) centrelines, trimmed ICP, 2.604 m/px, rotation 0.5 deg, trimmed RMS 4.3 m (60% of 20,000 points), median 6.3 m.
Drawn vs official: Harvest 993.4 vs 999 acres; Lombardo 141.3 vs 147; site 1,134.6 vs 1,146. Check: the orange non-participating
parcels trace to 792 acres vs 887 stated (road rights-of-way between parcels are not counted), 1,927 vs 2,033 for the annexation area.

Choice for the editor: the site drawn is the two master plan sites only (where development is proposed), not the 2,033-acre
annexation area or the 4,233-acre project area. `acres` in the record is 1,146 (999 + 147, my sum of two stated figures).

Credits to add to `data/CREDITS.md`: City of Dixon, Notice of Preparation (June 26, 2026, SCH 2025070838), Figure 1: boundary traced
from a public CEQA notice, PDF not redistributed; georeference OpenStreetMap contributors (ODbL 1.0) via Overture Maps.

Raw document: the script expects `data/raw/docs/harvest-dixon-nop-2026-06.pdf` (fetched from CEQAnet with the pinned hash if absent).

## Could not be opened

- Solano County parcels (services2.arcgis.com org SCn6czzcqKAFwdGU, solanocounty GIS hosts): refused by the proxy. www.arcgis.com, hub.arcgis.com also refused, so no other layer could be searched for.
- www.cityofdixonca.gov (project page, agendas), solanolafco.com: refused.

## Hosts to add

None: every source is on ceqanet.lci.ca.gov.

## Open questions

- Developers of Harvest and Lombardo Ranch: no notice names them (CEQAnet lists the City as applicant). `developer` is null.
- Whether the July 13, 2026 scoping meeting took place as noticed.
- No affordable-housing figure. `openSpaceAcres` left null: the notice gives 98.2 acres of open space for Harvest and separate park acreages for Lombardo, no combined figure.
- Parcel-accurate boundary once Solano County's parcel layer is reachable (APNs above).


---

<a id="east-of-leisure-town"></a>

# East of Leisure Town Specific Plan (Vacaville) — research note

Researched 2026-11-23; CEQAnet re-opened 2026-12-01 (still one document under SCH 2025110955, no draft EIR).
All sources are on `ceqanet.lci.ca.gov`. Downloads: `data/raw/official/new-2026-11-23/east-of-leisure-town/`.
The NOP is a four-page scan; quotes are read from the page images.

| Fact | Value | Source (page) | Quote |
|---|---|---|---|
| Lead agency, title | City of Vacaville; East of Leisure Town Specific Plan Project | https://ceqanet.lci.ca.gov/2025110955 | "Lead Agency City of Vacaville" |
| Stage | NOP received Nov 21, 2025; comments Nov 21, 2025 to Jan 2, 2026 | NOP https://ceqanet.lci.ca.gov/2025110955/Attachment/eOCgoO p. 1; CEQAnet review period 11/21/2025 to 1/2/2026 | "the NOP comment period will be extended from November 21, 2025 through January 2, 2026" (the next sentence says "January 2, 2025", a typo) |
| Scoping | Dec 16, 2025, 6:00 pm, Planning Commission | NOP pp. 2-3 | "Tuesday, December 16, 2025 (Planning Commission Meeting)" |
| Acres | approx. 601; 508 developer, 93 non-participating | NOP p. 1 | "The Project site is comprised of approximately 601 acres"; "The Developer properties total approximately 508 acres" |
| Location | east of Leisure Town Road, south of Locke Paddon, north of New Alamo Creek; in the UGB and SOI | NOP p. 1 | "located within the City's Urban Growth Boundary (UGB) and Sphere of Influence (SOI)" |
| Holdings | Rayson's-Chen 127.3 ac / 939 homes; Donaldson-Ramos 247.8 / 2,230; A&P Children 133.1 / 1,050; total 508.1 / 4,219 | NOP p. 1 table | "Total 127.3 939 247.8 2,230 133.1 1,050 508.1 4,219" |
| Homes | 4,219 | NOP p. 2; NOC https://ceqanet.lci.ca.gov/2025110955/Attachment/piarhd | "The Project includes 4,219 residential units, approximately 124,600 commercial mixed use square feet (neighborhood serving commercial)" |
| Mix | RL 57; RLM 620; RM 1,349; RMH 1,190; RH 872; mixed-use 131 | NOP p. 1 table | (table rows) |
| School, parks | 11-acre elementary school, 500 to 600 students; 32.6 acres of parks | NOP p. 2 | "an 11-acre elementary school to serve approximately 500 to 600 students, and 32.6 acres of parks" |
| Other land | private recreation 5.1 ac; buffer/OS 42.7; detention 19.0; utilities 7.2; right-of-way 54.4 | NOP p. 1 table | (table rows) |
| Non-participating | 93 acres along Katleba Lane and Fry Road, Rural Residential, no development | NOP p. 2 | "comprised of 93 acres with no specific development at this time" |
| Present land use | County: Agricultural, A-40; Vacaville General Plan: Urban Reserve | NOP p. 1; CEQAnet | "identified as Agricultural Land in the Solano County General Plan, and Urban Reserve in the Vacaville General Plan" |
| Actions | specific plan, general plan amendment, rezone, prezone, annexation | NOC p. 1 (boxes) | "The Project proposes to annex 508 acres out of the 601 acres" |
| APNs | 0134-290-020 (Rayson's-Chen); 0134-290-030 (Donaldson-Ramos); 0137-020-030 (A&P Children); non-participating 0134-300-080, -070, -060, -050, -040, -030, 0137-020-130, -140, -110 | NOP p. 1 | (list) |

Note the notice's own tension: it says 508 of 601 acres would be annexed, and also that the non-participating parcels "have been included in the proposed annexation area". The record does not say which.

## Boundary

`data/boundaries/east-of-leisure-town.geojson`, by `pipeline/bam_pipeline/sites/boundary_east_of_leisure_town.py`.
Accuracy **approximate** (traced). Source: NOP Figure 1, PDF p. 3 (scan, 300 px/in), sha256 2aa7fc1b…0c86: the grey "Project Site"
fill plus the hatched "Non-Participating Properties", grown to the middle of the magenta sphere-of-influence line and the dashed
city-limit line drawn along the edges. Two blocks (MultiPolygon). Georeference: the base map's pink main-road pixels on OpenStreetMap
(Overture) main-road centrelines, trimmed ICP, 4.223 m/px, rotation 0.6 deg, trimmed RMS 5.5 m (70% of 31,113 points), median 6.6 m.
Drawn vs official: 603.9 vs 601 acres (north block 467.0, south block 136.8; stated holdings 375.1 north and 133.1 south plus 93 of
non-participating parcels). The agreement in total is partly luck: edges are uncertain by a few tens of metres (lines 30 to 70 m wide),
and the small non-participating triangle south of Fry Road is only roughly caught. Figure 2 (draft land use plan, p. 4) is at about
twice the scale but blurrier and was not used.

Credits to add to `data/CREDITS.md`: City of Vacaville, Notice of Preparation (Nov 21, 2025, SCH 2025110955), Figure 1: boundary traced
from a public CEQA notice, PDF not redistributed; georeference OpenStreetMap contributors (ODbL 1.0) via Overture Maps.

Raw document: the script expects `data/raw/docs/east-of-leisure-town-nop-2025-11.pdf` (fetched from CEQAnet with the pinned hash if absent).

## Could not be opened

- Solano County parcels (services2.arcgis.com, county GIS hosts), www.arcgis.com / hub.arcgis.com search: refused by the proxy.
- www.cityofvacaville.gov/GrowthAreasPlanning (the project page the notice gives), Vacaville's Legistar: refused. Not listed as a source.

## Hosts to add

None used. If the City's page becomes reachable, `cityofvacaville.gov` (City of Vacaville) would be worth adding for the project page.

## Open questions

- Whether the Dec 16, 2025 scoping session was held; any draft specific plan or later schedule on the City's page.
- The developers behind the three property names.
- `openSpaceAcres` left null: the notice gives parks (32.6), private recreation (5.1) and buffer/open space (42.7) separately.
- Parcel-accurate boundary once Solano County's parcel layer is reachable (APNs above).


---

<a id="rose-estates"></a>

# Official-source findings: Rose Estates (Benicia)

Checked 2026-11-23. Draft record: `rose-estates.json`. Boundary: `data/boundaries/rose-estates.geojson`
(script `pipeline/bam_pipeline/sites/boundary_rose_estates.py`). Local copies:
`data/raw/official/new-2026-11-23/rose-estates/` (git-ignored). Page numbers are PDF pages.

URL shorthand:
- `REC` = `https://ceqanet.lci.ca.gov/2026061114` (CEQAnet record, SCH 2026061114, NOP received 6/24/2026)
- `NOP` = `https://ceqanet.lci.ca.gov/2026061114/Attachment/0fQTpD` (City of Benicia, Notice of Preparation,
  June 25, 2026; 8 pp.; sha256 `99b82977…9e4d`)
- `NOC` = `https://ceqanet.lci.ca.gov/2026061114/Attachment/SWzVpb` (Notice of Completion form filed with it)

## Hosts needed in `src/projects/official.ts`

None for the record (all three sources are on `ceqanet.lci.ca.gov`). Worth adding if it becomes reachable:
`ci.benicia.ca.us` (City of Benicia; the notice points to `https://www.ci.benicia.ca.us/roseestates`).

## Facts

| Fact | Value | Source | Quote |
|---|---|---|---|
| Lead agency | City of Benicia | NOP p. 1 | "LEAD AGENCY: City of Benicia" |
| Applicant | AD Seeno Homes Construction Co | REC (contacts) | "Blake Peters / AD Seeno Homes Construction Co / VP of Land Development / Project Applicant" |
| Location | NE corner of Industrial Way and East 2nd Street | NOP p. 1 | "at the northeast corner of Industrial Way and East 2nd Street in the City of Benicia in Solano County, California, just south of the city limit" |
| Parcels | 13 APNs | NOP p. 1 | "0080-010-030, -110, -120, 0080-020-010, -120, 0080-030-060, -070, -100, -140, -160, 0083-220-080, 0181-260-060, and -070" |
| Acres | 527.38 | NOC; NOP p. 7 (Figure 3 table) | "Total Acres: 527.38"; "TOTAL 527.38 AC. 527.38 AC. 1,620 DU" |
| Homes | about 1,440 single-family + 180 multifamily (1,620) | NOP p. 1; NOC | "Development of approximately 1,440 single-family residential units and 180 multifamily residential units"; "Residential: Units 1,620 Acres 146.92" |
| Retail | about 110,000 sq ft | NOP p. 1 | "approximately 110,000 square feet of retail on Lot B" |
| Commercial/light industrial | about 152,000 sq ft | NOP p. 1 | "approximately 152,000 square feet of commercial/light industrial on Lots C and F" |
| Parks | 2.6, 2.7 and 6.0 acres | NOP p. 1 | "three parks of approximately 2.6 acres, 2.7 acres, and 6.0 acres" |
| Open space | about 245 acres | NOP p. 1 | "Preservation of approximately 245 acres of undeveloped land for open space, including sensitive habitats, wetlands, and natural slopes" |
| Open space (plan table) | 257.90 gross / 241.83 net acres | NOP p. 7 | "LOT P-X OPEN SPACE 257.90 241.83" |
| Existing use | undeveloped, historically grazing | REC | "Undeveloped (historically grazing land)/Limited Industrial, General Commercial, General Open Space (land use designation)" |
| NOP date | June 25, 2026 (received 6/24) | NOP p. 1; REC | "DATE: June 25, 2026"; "Received 6/24/2026" |
| Comment deadline | July 24, 2026 | NOP p. 1 | "not later than 5:00 p.m., July 24, 2026" |
| Scoping meeting | July 16, 2026, Planning Commission | NOP p. 1 | "The scoping meeting will be held on Thursday, July 16, 2026, at 6:00 p.m." |
| Other | Old Lake Herman Road removed; access from Lake Herman Road and East 2nd Street | NOP p. 2 | "Removal of Old Lake Herman Road and establishment of internal circulation through proposed collector roads" |

`commercialSqftTotal` 262,000 is my sum of the two stated figures (110,000 + 152,000); the notice doesn't
state a total. Drop it to null if a sum counts as inference.

## Boundary

Traced, `accuracy: "traced"`. Source: NOP Figure 3, Proposed Site Plan (p. 7; "Source: Wood Rodgers, January,
2026"), the applicant's CAD plan as vectors over an aerial photo. The site is the outer edge of the plan's
grey base fill and coloured lots (636 grey and 22,198 coloured shapes). Georeferenced to OpenStreetMap
building footprints (Overture) with `line_georef.register_buildings`: 56 tiles, RMS 2.44 m, median 2.06 m,
max 4.61 m, rotation 0.55 deg, fitted scale 5.897 m per PDF point. Drawn 528.6 acres; stated 527.38 (0.2%
over). The figure's printed scale bar (0-1,200 ft over 57.1 pt = 6.406 m/pt) is about 9% long: with it the
outline would be 624 acres, so the bar was only the starting guess. The shape matches the red "Project Site"
line on Figure 2, Local Vicinity (p. 6), by eye.

No parcel layer: Solano County's hosts are refused by the proxy, and no Solano or Benicia layer was found
on the reachable ArcGIS Online hosts (their org IDs are not known and the ArcGIS search hosts are refused).

Credits to add to `data/CREDITS.md`: "Rose Estates boundary: traced from the City of Benicia's Notice of
Preparation (SCH 2026061114), Figure 3; georeferenced to OpenStreetMap contributors (ODbL 1.0), via Overture
Maps." No new dataset licence.

## Could not be opened

`www.ci.benicia.ca.us` and `ci.benicia.ca.us` (project page), `benicia.granicus.com`,
`solanocounty.gov`, `solanocountygis.com`, `gis.solanocounty.com`, `services2.arcgis.com`,
`www.arcgis.com`, `hub.arcgis.com`, `opendata.arcgis.com` (all refused: "CONNECT tunnel failed, response
403"). `webapi.legistar.com/v1/benicia` answers 500 (no such client). The four agency comment letters on
CEQAnet (CDFW, DOC, DTSC, NAHC) were not opened.

## Open questions

- Application date, entitlements requested (general plan amendment, rezoning, maps?) and schedule: only on
  the City's page. The NOC form's local-action checkboxes don't survive text extraction.
- Whether the July 16, 2026 scoping meeting took place.
- Affordable housing: not mentioned.
- Open space: 245 acres (text) vs 257.90 gross / 241.83 net (table).
- Footnote 1 of the NOP says "Valeo Benicia Refinery is scheduled for shutdown in spring 2026"; not used.


---

<a id="suisun-logistics-center"></a>

# Official-source findings: Suisun Logistics Center (Suisun City)

Checked 2026-11-23. Draft record: `suisun-logistics-center.json`. Boundary:
`data/boundaries/suisun-logistics-center.geojson` (script
`pipeline/bam_pipeline/sites/boundary_suisun_logistics_center.py`). Local copies:
`data/raw/official/new-2026-11-23/suisun-logistics-center/` (git-ignored). A different site from
`suisun-expansion` (SCH 2025110452). Page numbers are PDF pages.

URL shorthand:
- `PROJ` = `https://ceqanet.lci.ca.gov/Project/2021010044` (three documents: NOP 1/6/2021, EIR 7/29/2024,
  EIR 7/27/2026)
- `REC4` = `https://ceqanet.lci.ca.gov/2021010044/4`; `REC3` = `.../3`; `REC2` = `.../2`
- `PRDEIR` = `https://ceqanet.lci.ca.gov/2021010044/4/Attachment/xzN3-o` (Partially Recirculated Draft EIR,
  236 pp.; sha256 `ca6596ea…bffe`)
- `NOA26` = `https://ceqanet.lci.ca.gov/2021010044/4/Attachment/RfR74F` (notice of availability, 2026)
- `NOA24` = `https://ceqanet.lci.ca.gov/2021010044/3/Attachment/P3wFcI` (notice of availability, 2024)
- `NOP21` = `https://ceqanet.lci.ca.gov/2021010044/2/Attachment/hE6d7q` (Notice of Preparation, Jan 6, 2021)

## Hosts needed in `src/projects/official.ts`

None: every source is on `ceqanet.lci.ca.gov`.

## Facts

| Fact | Value | Source | Quote |
|---|---|---|---|
| Lead agency | City of Suisun City | NOA26 p. 1 | "the City of Suisun City, Lead Agency for the proposed Suisun Logistics Center Project" |
| Applicant | Buzz Oates Construction, Inc. | NOA26 p. 1 | "The project applicant, Buzz Oates Construction, Inc., is proposing development of 2.1 million square feet of warehouse uses on approximately 120 acres" |
| Site | 167.43 acres, unincorporated, in the sphere of influence | PRDEIR s. 2.1.1 | "The 167.43-acre project site is located in unincorporated Solano County, California, within the existing Suisun City Sphere of Influence (SOI)" |
| Bounds | Walters Rd, Petersen Rd, grazing land, SR-12 | PRDEIR s. 2.1.1 | "bounded by a service station and Walters Road (west), Petersen Road (north), grazing land (east), and State Route (SR) 12 (south)" |
| Buildings | six, 145,397 to 644,782 sq ft | NOA26 p. 1 | "Six buildings ranging from 145,397 to 644,782 square feet would be developed on-site." |
| Table total | 2,058,667 sq ft | PRDEIR Table 2-1 | "A 199,784 … B 199,784 … C 145,397 … D 224,138 … E 644,782 … F 644,782 … Total 2,058,667", "High-Cube Warehouse/36 feet clear height" |
| Open space | 47 acres (about 45 easement + 2 drainage) | NOA26 p. 1 | "47 acres in the southern portion of the site would continue to be permanently preserved as open space, including approximately 45 acres … via a conservation easement enacted in 2021, and approximately 2 acres … reserved for drainage" |
| Easement | Petersen Ranch West, held by Solano Land Trust | PRDEIR s. 2.1.2 | "In 2021, the property owner recorded a conservation easement on approximately 45 acres … The conservation easement deed is held by the Solano Land Trust" |
| Annexation | whole site plus Petersen Road right-of-way | NOA26 p. 1 | "The entire approximately 167.43-acre project site and the right-of-way for Petersen Road abutting the project would be annexed into the Suisun City limits." |
| Travis AFB | about 0.5 mile east | PRDEIR s. 2.1.1 | "Travis Air Force Base is located approximately 0.5 mile to the east." |
| Approvals needed | GPA, annexation, prezoning, PUD, tentative map, use permit, site plan review; LAFCo | PRDEIR s. 2.4.1 | "cannot go forward as a City of Suisun City project unless and until the Solano Local Agency Formation Commission (LAFCo) approves the annexation" |
| NOP | Jan 6, 2021 | NOP21 p. 1 | "Date: January 6, 2021" |
| Draft EIR review | July 26 to Sept 9, 2024 | NOA24 | "The public review period to comment on the DEIR shall be 45-days, from July 26, 2024, to September 9, 2024" |
| ALUC finding | Nov 19, 2025, Resolution 25-12, conditionally consistent | PRDEIR s. 3.9 | "the Solano Airport Land Use Commission, which on November 19, 2025, determined, by way of ALUC Resolution No. 25-12, that the proposed project was conditionally consistent with the TALUP" |
| PUD | dated Sept 24, 2025 (Appendix N) | PRDEIR s. 2 | "The Suisun Logistics Center Planned Unit Development (PUD), September 24, 2025, attached as Appendix N" |
| Recirculated review | July 24 to Sept 8, 2026 | NOA26 p. 1 | "The public review period for the PRDEIR starts on July 24, 2026, and ends on September 8, 2026." |
| GHG finding changed | now less than significant with mitigation | NOA26 p. 2 | "the PRDEIR concludes that greenhouse gas impacts would be reduced to a less than significant level" |

`commercialSqftTotal` is the table's 2,058,667; the City's prose rounds to "2.1 million".

## Boundary

Traced, `accuracy: "traced"`. Source: PRDEIR Exhibit 2-4, Conservation Easement (p. 35), the yellow
"Project Site" outline on a Bing aerial (raster, 300 dpi, 1 in = 1,000 ft, about 1.02 m per pixel). The
largest area the yellow line encloses, grown to the line's centre. Georeferenced to OpenStreetMap building
footprints (Overture): 40 tiles used, 4 dropped, RMS 2.12 m, median 1.85 m, max 5.5 m, rotation -0.05 deg;
fitted scale 1.0147 m/px vs 1.0160 from the scale bar. Drawn 160.7 acres; stated 167.43 (4% under). The
line is about 11 m wide; taking its outer edge instead of its centre would add about 5 acres, so the gap
is within what the figure can resolve, but it is not explained. Editor's call whether to label it
"approximate" instead of "traced". The easement hatching and the six buildings (Exhibit 2-5) are not traced.

No parcel layer: the EIR's project description gives no APNs and Solano County's GIS is refused.

Credits to add to `data/CREDITS.md`: "Suisun Logistics Center boundary: traced from the City of Suisun
City's Partially Recirculated Draft EIR (SCH 2021010044), Exhibit 2-4; georeferenced to OpenStreetMap
contributors (ODbL 1.0), via Overture Maps." No new dataset licence.

## Could not be opened

`www.suisun.com` (403 "Access Denied" to scripts), `suisuncity.legistar.com`, `solanocounty.gov`,
`solanocountygis.com`, `services2.arcgis.com` (refused). Not opened for size or relevance: the 2024 Draft
EIR (72 MB), Appendix N (PUD, 103 MB), Appendix H (51 MB), and the agency comment letters.

## Open questions

- 2.1 million (prose) vs 2,058,667 sq ft (Table 2-1).
- Review dates differ: City notice July 26 to Sept 9, 2024, CEQAnet state review 7/29 to 9/11/2024; City
  notice July 24 to Sept 8, 2026, CEQAnet 7/27 to 9/9/2026. The record uses the City's notices.
- Final EIR, hearing dates, and whether a LAFCo application is filed: not on CEQAnet.
- APNs for the site.
- CEQAnet's 2024 record lists "Industrial (Sq. Ft. 21000000 …)", a typo for 2,100,000; not used.


---

<a id="bridgehead-industrial"></a>

# Official-source findings: Bridgehead Industrial (Oakley)

Checked 2026-11-23. Draft record: `bridgehead-industrial.json`. Boundary:
`data/boundaries/bridgehead-industrial.geojson` (script
`pipeline/bam_pipeline/sites/boundary_bridgehead_industrial.py`). Local copies:
`data/raw/official/new-2026-11-23/bridgehead-industrial/` (git-ignored). Page numbers are PDF pages.

URL shorthand:
- `PROJ` = `https://ceqanet.lci.ca.gov/Project/2024050471` (five documents)
- `REC1` = `https://ceqanet.lci.ca.gov/2024050471` (NOP, 5/10/2024); `REC2` `.../2` (Draft EIR, 9/22/2025);
  `REC3` `.../3` (Final EIR, 1/8/2026); `REC4` `.../4` (NOD, 3/12/2026); `REC5` `.../5` (NOD, 3/25/2026)
- `NOP` = `https://ceqanet.lci.ca.gov/2024050471/Attachment/uIyp7E` (12 pp.)
- `NOA` = `https://ceqanet.lci.ca.gov/2024050471/2/Attachment/nac2zz` (notice of availability, Sept 19, 2025)
- `SUM` = `https://ceqanet.lci.ca.gov/2024050471/3/Attachment/DFitzD` (Final EIR summary form)
- `NOD1` = `https://ceqanet.lci.ca.gov/2024050471/4/Attachment/PiIt4q`; `NOD2` =
  `https://ceqanet.lci.ca.gov/2024050471/5/Attachment/P9ciyV`
- `CCC` = `https://gis.cccounty.us/arcgis/rest/services/CCMAP/Assessment_Parcels_ArcPro/MapServer/0`

## Hosts needed in `src/projects/official.ts`

- `gis.cccounty.us`: Contra Costa County's ArcGIS server (the Assessor's parcel layer, copyright text
  "Contra Costa County Assessor's Office"). It is the boundary's `sourceUrl` and is in the record's
  `sources`, so the official-host test needs it. (An entry for `cccounty.us` would cover it.)

## Facts

| Fact | Value | Source | Quote |
|---|---|---|---|
| Lead agency | City of Oakley | NOP p. 1 | "The City of Oakley is the lead agency" |
| Applicant | Oxfoot Oakley LLC | NOA; NOD1 | "Project Applicant: Oxfoot Oakley LLC, 24737 Arnold Dr., Sonoma, CA 95476" |
| Site and parcels | about 164 acres, 3 APNs | NOP p. 1 | "The approximately 164-acre project site, identified by Assessor's Parcel Numbers (APNs) 037-020-007, 037-040-007, and -015, is bounded by Big Break Road to the east, Bridgehead Road to the west, and Main Street to the south" |
| Two areas | 87.6 acres north, 76.4 south of BNSF | NOP p. 1 | "split into an approximately 87.6-acre North Development Area (APN 037-020-007) and an approximately 76.4-acre South Development Area (APNs 037-040-007 and -015)" |
| Existing use | vineyards | NOP p. 1 | "The North and South Development Areas are developed with vineyards." |
| Program (approved) | 10 buildings; 3,045,777 sq ft warehouse; 72,000 office | NOD1, NOD2 | "construction of 10 light industrial buildings totaling 3.18 million square feet (sf) of new building space, including 3,045,777 sf of warehouse space and 72,000 sf of office space" |
| Program (Draft EIR notice) | about 3.12 million sq ft | NOA | "site design and building architecture for 10 buildings totaling approximately 3.12 million square feet" |
| Program (2024) | 3,046,177 + 72,000 = 3,118,177 | NOP p. 3, Table 1 | "Totals 72,000 3,046,177 3,118,177" |
| Building sizes | 117,180 to 936,571 sq ft | NOP Table 1 | "Building 1 20,000 916,571 936,571 … Building 5 5,000 112,180 117,180" (the text above the table says "117,180 sf to 936,680 sf") |
| Phasing | five phases, Building 6 first | NOP p. 2 | "Design Review (DR 11-23) for the first phase of the development (Phase A), including site development and building architecture for the approximately 182,590-sf Building 6" |
| Entitlements | GPA 02-23, RZ 04-23, TM 10-23, DR 11-23, MSP 01-23, DA 2025-01 | NOA; NOD1 | "The project approvals consist of a General Plan Amendment, Rezone (first reading of ordinance), Tentative Subdivision Map, Master Sign Program, Design Review, and Development Agreement (first reading of ordinance)." |
| NOP | May 10, 2024 | NOP p. 1 | "DATE: May 10, 2024" |
| Draft EIR review | Sept 19 to Nov 3, 2025 | NOA | "The review period begins September 19, 2025 and ends on November 3, 2025." |
| Final EIR | received 1/8/2026 | REC3 | "Document Type FIN - Final Document Received 1/8/2026" |
| Approval 1 | Mar 10, 2026 (NOD signed Mar 11, posted Mar 12) | NOD1; REC4 | "has approved the above described project on March 10, 2026"; "A statement of Overriding Considerations [was] adopted for this project." |
| Approval 2 | Mar 24, 2026 (NOD dated Mar 25) | NOD2; REC5 | "March 24, 2026"; REC5: "Approved On 3/24/2026" |
| Significant impacts | farmland conversion, operational and cumulative air quality | NOA | "a significant and unavoidable impact related to the conversion of farmland to non-agricultural use, air quality emissions during project operations, and cumulative air quality emissions" |

`commercialSqftTotal` 3,117,777 is the sum of the NOD's two stated figures and agrees with the NOA's
"approximately 3.12 million". The City's "3.18 million" matches none of its own breakdowns and looks like a
slip carried from the NOP; it is quoted in `program.notes` and listed in `verify`. If a sum counts as
inference, set the total to null. `officeLabSqft` 72,000 is office space inside the warehouse buildings.

## Boundary

Official parcels, `accuracy: "official"`. Query: `CCC/query?where=APN in ('037020007','037040007',
'037040015')`, 3 features, all three APNs returned. Drawn 165.5 acres (north 85.4, south 80.1); stated about
164 (87.6 and 76.4); the Assessor's ACREAGE field gives 88.757, 6.542 and 69.861 (165.2). The split differs
by 2 to 4 acres each way between the notice and the drawn parcels, the total by under 1%. Two polygons: the
BNSF right-of-way is not in the site.

Licence: the service gives no licence. Its description reads "This feature services represents the Contra
Costa County Assessment Parcels. It is for demonstrative purposes only." and it calls itself the "Legacy
CCMap parcels layer", due to be replaced, so the layer URL may change.

Credits to add to `data/CREDITS.md`: "Contra Costa County Assessor's Office, Assessment Parcels
(gis.cccounty.us, CCMAP/Assessment_Parcels_ArcPro): Bridgehead Industrial boundary. No licence stated;
public record, 'for demonstrative purposes only'." The existing `the-orchards` verify item (its outline
against Contra Costa's parcels) could now be closed with the same layer.

## Could not be opened

`www.oakleyca.gov`, `www.ci.oakley.ca.us`, `oakley.legistar.com`, `oakleyca.portal.civicclerk.com`
(refused), so no staff report, resolution or ordinance numbers. Not opened for size: Draft EIR with
appendices (279 MB) and Final EIR (111 MB). Agency comment letters not opened.

## Open questions

- 3.18 vs 3.12 million sq ft (above).
- What exactly was approved on Mar 24, 2026: NOD2 repeats NOD1's wording ("first reading of ordinance");
  second readings are the likely subject but that is not stated.
- EIR certification date, Planning Commission date, resolution and ordinance numbers.
- Building heights; the phasing schedule.
- The NOA calls the south area's zoning "SP-2"; the NOP and CEQAnet say "SP-1".

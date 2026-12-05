# Massing for ten San Francisco projects: what was reconciled

Written 2026-12-01; the documents were read and the geometry built on 2026-11-23. Matthew: "merge #48 and start
on the massing for those ten". The ten are projects the map had as boundaries only since Nov 4 (from the Oct 28
scan), while the closed pull request #42 (the Oct 19 pass, branch `claude/pensive-wozniak-ymmb75`) held traced
massing for the same sites. This note records how each was brought over, what was checked against the source
documents, and where the mapped record changed. No press was read.

The Oct 19 pass's own research notes are now in this folder too: `candidates-sf-transbay.md`,
`candidates-sf-van-ness-market.md`, `candidates-98-franklin.md`, `candidates-sf-central-soma.md`,
`candidates-sf-central-soma-2.md`, `candidates-sf-other-sites.md` and `candidates-sf-financial-district.md`. They
use that pass's ids and, in places, figures the mapped records don't:

| in those notes | on the map |
|---|---|
| `77-beale` | `matson-block` |
| `one-vassar` | `400-2nd-street` |
| `sf-gateway` | `san-francisco-gateway` |
| `655-fourth-street` | `655-4th-street` |
| `598-brannan` as under construction | `598-brannan` is entitled; its affordable building at 160 Freelon Street, a separate project, is the part under construction |
| `freedom-west` with 2,291 homes (Draft EIR) | `freedom-west` shows up to 2,393 (project page); both are in the record |

Where a note and a mapped record disagree, the mapped record and this note are the newer reading.

## Source documents (all official; hosts reached on Nov 23)

- `PF` = `https://sfplanning.s3.amazonaws.com/commissions/cpcpackets/2016-013312DNXCUAOFAVARSHDPCAMAPGPA_DRAFT.pdf`
  (Planning Commission packet, Transbay Parcel F, hearing Jan 9, 2020)
- `OV` = `https://sfplanning.s3.amazonaws.com/commissions/cpcpackets/2012.1384PRJ.pdf` (One Vassar, Feb 20, 2020)
- `OO26` = `https://citypln-m-extnl.sfgov.org/Commissions/CPC/3_19_2026/Commission%20Packet/2024-005509ENVMAPDNXVARSHD_REV1.pdf`
  (One Oak, Mar 19, 2026; sha256 `15ac226b…c13052`)
- `H22` = `https://citypln-m-extnl.sfgov.org/Commissions/CPC/6_16_2022/Commission%20Packet/2005.0759ENXOFACUA-02VAR-03.pdf`
  (725 Harrison Street, June 16, 2022; sha256 `390ddad9…f9827f`)
- `H19` = `https://sfplanning.s3.amazonaws.com/commissions/cpcpackets/2005.0759ENXOFAVAR.pdf` (725 Harrison, Dec 12, 2019)
- `F98` = `https://sfplanning.s3.amazonaws.com/commissions/cpcpackets/2016-014802PRJ.pdf` (98 Franklin, May 28, 2020)
- `B598` = `https://sfplanning.s3.amazonaws.com/commissions/cpcpackets/2012.0640ENX.pdf` (598 Brannan, June 6, 2019)
- `FW` = `https://ceqanet.lci.ca.gov/2025050078/2/Attachment/wdfI_L` (Freedom West 2.0 Draft EIR, Jan 13, 2026; its
  text layer can't be extracted, so pages were read as images)
- `NOP` = `https://ceqanet.lci.ca.gov/2025120794/Attachment/gufVD2` (Matson Block notice of preparation, Dec 17, 2025)
- `GW` = `https://ceqanet.lci.ca.gov/2022030286/2/Attachment/fYSuZM` (San Francisco Gateway Draft EIR, Aug 2, 2023)
- `TDM` = `https://data.sf.gov/resource/y673-d69b.json?record_id=2023-010883TDM` (524 Howard, Planning record)

`citypln-m-extnl.sfgov.org`, which the Oct 19 and Oct 28 sessions couldn't reach, answered on Nov 23 when a
packet's full address was requested (its front page still doesn't). Packet addresses are in the links of each
hearing's agenda or minutes, e.g. `pdfinfo -url` on `20220616_cal_min.pdf`.

## Two boundaries corrected

**Transbay Parcel F.** The map had lots 3721/016 and 136 (0.50 acres), from the Planning Department's project
records, which name lots 015A and 016. The approvals name four lots:

| fact | source | quote |
|---|---|---|
| lots | `PF`, draft resolution | "Assessor's Block No. 3721, Lots 016, 135, 136, and 138), also known as Transbay Parcel F" |
| lots, area | `PF`, draft motion, finding 3 | "The Project Site ("Site") consists of four contiguous lots (Lots 016, 135, 136, and 137) within Assessor's Block 3721, totaling 32,229 square feet (0.74 acres) in area." |
| train box | same | "A below-grade "Train Box" is located within the northwest corner of the Site" |
| heights | `PF` | "a new 61-story mixed-use building reaching a height of 749'-10" tall (799'-9") inclusive of rooftop screening/mechanical equipment)" |

One passage says lot 137 where the title, the resolution and the height and zoning findings say 138. In DataSF's
parcel map lots 016, 135, 136 and 138 come to about 31,860 sq ft against the stated 32,229; with 137 in place of
138 they come to about 30,300, and lot 137 is the bus ramp property. Lots 135 and 136 were added on May 22, 2017,
when lot 015A was retired; lots 137 and 138 on June 22, 2017. The boundary is now the four lots, 0.73 acres as
drawn, official. The approved floor plans fit them with nothing outside.

**400 2nd Street (One Vassar).** The map had the eleven still-active lots of the approval's twelve (2.01 acres)
and left out both pieces of the retired lot 112.

| fact | source | quote |
|---|---|---|
| lots | `OV`, draft motion | "LOTS 001, 078, 079, 080, 080A, 081, 099, 100, 101, 105, 112, AND 113 IN ASSESSOR'S BLOCK 3763" |
| area | `OV`, finding 3 | "Cumulatively, the 12 lots have a lot area of approximately 102,694 square feet (2.36 acres), with approximately 606-ft of frontage along Harrison Street, 200-ft of frontage along 2nd Street" |
| lot 112 | `OV` | "The Project Site also includes a portion of lot 112 (the Caltrans parcel), which is zoned P (Public)." |
| hotel | `OV` | "a hotel with 468 guestrooms" |

DataSF's parcel map retired lot 112 (about 131,000 sq ft) on Oct 16, 2017 for lot 125 (416 2nd Street, about
7,400 sq ft) and lot 126 (452 2nd Street, about 123,700 sq ft, the bus storage yard). The approved typical tower
plans (`OV`, PDF p. 159), registered on six lot corners (RMS 0.22 m), put about 4,400 sq ft of the 400 2nd Street
building outside the eleven lots and none outside them with lot 125. So lot 125 is drawn; the outline is 2.18
acres against the stated 2.36 and is marked approximate, since the rest of the "portion of lot 112" isn't
identified. The record's site area is now the stated 2.36 acres, and its hotel has 468 rooms.

## Two re-traced from the current plans

The Oct 19 pass drew One Oak's tower from the 2017 plans under the 2026 heights, and 725 Harrison from the 2019
plans, because the current packets were on a host it couldn't reach. Both were reachable on Nov 23, so neither
superseded drawing is used.

**One Oak** (`OO26`, the project sponsor's plans dated Feb 27, 2026; vector drawings at 1" = 20'):

| fact | source | quote |
|---|---|---|
| areas | PDF p. 150, "Lot coverage" | "SITE AREA: 18,219 SF", "BUILDING FOOTPRINT: 18,030 SF", "RESIDENTIAL LEVEL FOOTPRINT: 15,423 SF" |
| tower | PDF p. 154, "Tower plan measurement and area" | "TOWER FOOTPRINT: 11,742 SF" |
| levels | PDF pp. 168-171, sections | "LEVEL 02 EL: 16' - 4"", "LEVEL 15 EL: 138' - 8"", "LEVEL RF EL: 400' - 0"", "T.O. CROWN EL: 437' - 0"" |

As traced: tower 11,869 sq ft (+1.1%), residential levels 15,850 (+2.8%), building 18,064 (+0.2%). The plan's
four site corners fit the parcel corners with RMS 0.23 m, and its dimensions read 177.3 ft on Oak Street, 39.2 ft
on Van Ness Avenue and 166.9 ft on the west side against the plans' 177'-0", 39'-2" and 166'-8". Drawn: the tower
to 400 ft, the podium to 138 ft 8 in with its court on the west side, and the ground floor under that court.

**725 Harrison Street** (`H22`, environmental checklist Exhibits 4, 7, 9, 11, 13 and 14, PDF pp. 257-267):

| fact | source | quote |
|---|---|---|
| revised project | `H22`, draft motion | "new construction of a 14-story, 185-ft tall, mixed-use building approximately 981,000 gross square feet in total. The Revised Project would also include the merger of Lots 113 and 148" |
| changes | same | "The incorporation of 759 Harrison Street (Block 3762, Lot 113)"; "Overall gross square feet increase from 935,000 square feet to 981,000 square feet"; "Office use increases from 770,000 square feet to 810,000 square feet" |
| form | same | "one structure that has two separate massing components ... (western portion) ... (eastern portion). The structure will be approximately 185 feet tall, with a 20-foot-tall mechanical screen at the western portion, for a total height of 205 feet, and an 13-foot -tall mechanical screen at the eastern portion, for a total height of 198 feet." |
| phasing | same | "The Revised Project may be developed in one phase or in two phases." |

The 2022 exhibits are images of the same sheets as the 2019 plans (about 175 ppi, against the 2019 packet's
full-size sheets), with the floor filled in blue across the former gap at 759 Harrison Street.
Each 2022 plate was fitted to the extent of the same 2019 plate (the two scale factors of each fit agree within about 1%) and the 2019 sheets registered to the parcels on three property-line points (RMS 0.12 m). Against the 2019
plates the 2022 ones add about 2,500 sq ft at level 3, 5,700 at level 7, 5,000 at level 11 and 4,800 at level 14,
all around 759 Harrison Street and the eastern core, and coincide elsewhere. The tiers' heights (80, 132 and 171
ft) are the 2019 building section's floor levels (`H19`, PDF p. 356); the 2022 Harrison Street elevation labels
the same 14 levels under "T.O. BUILDING ROOF 185' - 0"" and "T.O. WESTERN MECH SCREEN 205' - 0"", but its level
heights can't be read at the exhibit's resolution, which is a `verify` item.

## Six brought over as built on Oct 19

Each script was run again from its source document and produced the same file (apart from the project id).

| project | drawn | checked on Nov 23 |
|---|---|---|
| `98-franklin` | the 2020 approval: tower to 365 ft, podium to 68 ft | `F98`: "is 365 feet tall (396'8" feet tall inclusive of rooftop screening and appurtenances)"; "The podium height would be up to a maximum of 68 feet at the roofline"; "approximately 84,815 square feet of school use ... approximately 3,229 square feet of retail". Plan p. 126 fits the parcels with RMS 0.01 m |
| `524-howard` | a placeholder volume to 795 ft | `TDM`: "a new 72-story, approximately 795-foot (844 feet, including mechanical penthouse levels and screening features), residential building (approximately 882,251 gross square feet of building area; 818,275 square feet of residential Gross Floor Area), with 672 dwelling units" |
| `598-brannan` | three office buildings at 160, 185 and 150 ft; the 160 Freelon lot outlined | `B598`: "Building 1 ... reaching a height of 160 feet (180 ft. to top of rooftop mechanical screening) ... with 289,087 square feet of office use"; "Building 2 ... 185 feet (205 ft. ... 422,049 square feet of office"; "Building 3 ... 150 feet (170 ft. ... 211,601 square feet". Site and roof plans fit the parcels with RMS 0.19 and 0.16 m |
| `freedom-west` | 15 parcels at their proposed height limits | `FW` p. 2-1 (PDF p. 127): "encompasses 10.37 acres on Assessor's Block 0783, Lots 023, 024, and 025, and Assessor's Block 0770, Lot 027"; "The proposed project would replace 267 of the 382 co-op housing units. An off-site 115-unit affordable housing project at 870–880 McAllister Street ... would cover the difference"; Figure 2-8 (PDF p. 145): 85-X, 105-X, 165-X, 185-X, 225-X and 335-X. Figure 2-9 fits the parcels with RMS 0.10 m |
| `matson-block` | the maximum tower envelope, against Mission Street | `NOP` p. 9: "construct a new mixed-use tower of up to 1,225 feet in height with an up to 75-foot architectural crown/spire"; "the "Tower Location Zone" shown in Figure 4, which is a 229-foot by 275-foot area"; "the final tower location could be oriented toward Main Street, Mission Street, or Beale Street"; Figure 6 (PDF p. 23): base 275'-6" by 229'-3" to 125', lower tower 230'-0" by 135'-0" to 679', upper tower 210'-0" by 135'-0" to 1225'. Table 3 (PDF p. 18) matches the record's program: 1,919,847 gsf of office, 250,000 of retail, 90,000 of residential (44–120 units), "not to exceed 2,402,347" |
| `san-francisco-gateway` | each building over its lot at 97 ft | `GW` p. 2-10: "Each building would have a maximum height of approximately 97 feet (115 feet with rooftop appurtenances included)" |

Changes to these six beyond adding the massing:
- `freedom-west`: its buildings are drawn at the project's stage, in entitlement, as the Railyards' and the
  Matson Block's are; the Oct 19 pass drew them as proposed. The record now cites the Draft EIR for the lot list
  and for how the 267 and 382 co-op homes relate, which settles two of its `verify` items.
- `98-franklin`: the packet settles the building's height in feet and the school's area.
- `matson-block`: the notice's table confirms the program figures CEQAnet summarized.

## Camera

The ten records' cameras were set on Nov 4 for flat outlines. They now use the framings the Oct 19 pass tuned
for these buildings (for the Matson Block, a wider view from the north that holds the whole 1,225-ft envelope).

## For Matthew's review

- **Matson Block**: the tower's position isn't set; the notice studies three and draws the Mission Street one in
  3D, which is what is drawn. The alternative is boundary only until a Draft EIR.
- **98 Franklin**: drawn as the 2020 approval (365 ft, 345 homes), as the record states it. The 2023 revision
  (400 ft, up to 385 homes) awaits its development agreement; its packet (hearing of Mar 30, 2023) should now be
  reachable if the 400-ft version is wanted.
- **524 Howard**: a placeholder. The plans of its 2024 approval weren't looked for.
- **598 Brannan**: the 160 Freelon lot is outlined as under construction inside an entitled project.
- **725 Harrison**: the floor levels are the 2019 section's (see above).
- **Freedom West**: whole-parcel envelopes overstate the buildings; the design standards would give footprints.

## Update, 2026-12-05: 98 Franklin re-traced from the 2023 plans

The six-weekly update (merged Dec 1) found that 98 Franklin's development agreement passed on July 25, 2023
(Ordinance 152-23), and Matthew asked to show the revised building. Source: the Planning Commission packet for
the hearing of Mar 30, 2023, `https://citypln-m-extnl.sfgov.org/Commissions/CPC/3_30_2023/Commission%20Packet/2016-014802DNX-02PCAMAPDVASHD-02.pdf`
(sha256 `cffe1d92…47aba65`), read Dec 5, and that hearing's agenda (items 14a-14d).

| fact | source | quote |
|---|---|---|
| revised project | executive summary, draft motion | "the construction of a new 38-story mixed-use building reaching a roof height up to 400 feet tall (431'6" inclusive of rooftop screening/mechanical equipment). The Modified Project includes a total of approximately 560,543 gross square feet of uses, with approximately 416,286 gross square feet of residential use (385 dwelling units situated on floors 6 through 38) situated atop a 5-story podium containing approximately 84,991 square feet of school use (French American International High School) and approximately 2,978 square feet of retail" |
| unit mix, parking | same | "275 studio or one-bedroom units, 72 two-bedroom units, and 38 three-bedroom units"; "up to 110 vehicle parking and 3 car share spaces" |
| rooftop | draft motion | "a rooftop parapet reaching 424'3" feet tall (24'3 over the 400' height limit) and an elevator penthouse machine room reaching 431' 6"" |
| podium | draft motion | "a 5-story podium reaching a maximum height of 68'"; "a full lot coverage podium containing non-residential uses" |
| affordable housing | draft motion, finding U | "the Modified Project's method of affordable housing compliance ... is land dedication as provided for in the Development Agreement ... the Project Sponsor will dedicate a site (currently proposed as 600 Van Ness Avenue) to the City for purposes of constructing an 100% affordable housing project"; "The Modified Project proposes 385 units, 35% of which is 135 units. As currently entitled, the 600 Van Ness project includes 168 units" |
| the 2020 approval | executive summary | "The Initial Project proposed a 36-story, 365-foot tall (396'8" inclusive of rooftop screening/mechanical equipment), with approximately 524,014 gross square feet, including ... 345 dwelling units" |
| tower plan | plan set, PDF p. 118 (L8-20) and p. 120 (L33-36) | dimensions 141'-9" and 133'-6" along Oak Street, 125'-0" and 110'-0" along Franklin Street; "The Project's tower average floor size is 11,988sf with a maximum plan length is 133'6" and the maximum diagonal dimension is 173'. The gross floor area of the top one-third of the height of the tower is not reduced" |
| heights | plan set, PDF pp. 102-105 | "TOP OF ROOF: 400'-0"", "TOP OF PARAPET: 424'-3"", "TOP OF PODIUM ROOF: 68'-0"" |

As traced: the sheet is the 1/32" = 1'-0" drawing reduced to about 94 percent, so its scale is taken from the two
lot dimensions (299.55 pt for 141'-9", 264.29 pt for 125'-0"); the tower's dimension lines then read 133.5 ft and
110.0 ft. The outline is the plan's closed heavy line, 13,057 sq ft to the balcony tips against the plans' 11,988
sq ft average floor (the 2020 trace compared the same way: 12,432 against 11,577). Three property-line corners
fit the parcels with RMS 0.01 m.

In the tables above, the `98-franklin` row and the "For Matthew's review" item describe the 2020 design as drawn
on Dec 1; this update replaces it.

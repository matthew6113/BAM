# Official-source research: where it stands

Matthew's rule (2026-10-02): only official sources (see CLAUDE.md). This note hands the
research to the next session. Start with a network check:

```sh
for h in sfplanning.org data.sfgov.org codelibrary.amlegal.com ceqanet.lci.ca.gov; do
  printf "%-26s " $h; curl -s -o /dev/null -w "%{http_code}\n" --max-time 15 https://$h/; done
```

Network access was broadened on 2026-10-02: sfplanning.org, data.sfgov.org, CEQAnet,
sfgov.legistar.com, sfbos.org, the Port, UC Regents and the city sites respond. amlegal still
returns 403 to scripts (bot blocking). WebSearch summaries aren't sources: one gave
Potrero's Design for Development motion as 26038 when the minutes say 20638.

## SF Planning's document store (S3)

SF Planning keeps its files in an S3 bucket that has been reachable all along. The
subdomain becomes a folder:

- `sfmea.sfplanning.org/<file>` → `https://sfplanning.s3.amazonaws.com/sfmea/<file>`
- `commissions.sfplanning.org/cpcpackets/<file>` → `https://sfplanning.s3.amazonaws.com/commissions/cpcpackets/<file>`
- Old site files are under `default/files/...`.

The bucket can't be listed, so you need exact filenames. A missing key returns 403.
Also reachable: `archives/sfhousingelement.org/files/AppendixB1.pdf` (2022 Housing Element
sites inventory, adopted Jan 2023), which profiles each large project.

Planning Commission minutes are the best official record in the bucket: case numbers,
program, acreage, heights, actions, motion numbers and dates. 361 hearings are reachable,
2013 to July 2022. They're named `cpcpackets/YYYYMMDD_cal.min.pdf` (2013–2017) and
`cpcpackets/YYYYMMDD_cal_min.pdf` (2018–2022). Later minutes aren't in the bucket. To rebuild
the local corpus (about 100 MB, `data/raw/official/cpcmin/`):

```sh
mkdir -p data/raw/official/cpcmin && cd data/raw/official/cpcmin
python3 -c "import datetime as d;x=d.date(2013,1,1)
while x<d.date(2023,1,1): print(x.strftime('%Y%m%d')); x+=d.timedelta(1)" |
  xargs -P 32 -I{} sh -c 'for s in _cal.min.pdf _cal_min.pdf; do
    curl -sf -o {}.pdf https://sfplanning.s3.amazonaws.com/commissions/cpcpackets/{}$s &&
    pdftotext -layout {}.pdf {}.txt && break; done'
grep -il "india basin" *.txt
```

Hearing packets are often under the case number, e.g. `cpcpackets/2014-002541ENV.pdf`,
`cpcpackets/2007.0946.pdf`.

## Findings so far

All 25 projects have been checked against official sources (2026-10-02). Per-project tables
(data value, official value, status, source and page, verbatim quote, best boundary source)
are in `docs/official-research/`:
- `candlestick-shipyard-treasure-island.md`, `pier70-mission-rock-mission-bay-piers30-32.md`,
  `india-basin-balboa-stonestown-parkmerced.md`: a first pass from SF Planning's bucket, then
  an "Update with full network access" section that supersedes it.
- `brisbane-willow-parkline-north-bayshore.md`, `related-downtown-west-moffett-the-rise.md`,
  `concord-coliseum-alameda-brooklyn-suisun.md`.

All 25 records have been applied to `data/projects.json` (2026-10-03, Milestone 3), and every
project is mapped, so the official-sources test covers them all. Open items per project are in
each record's `verify` list.

Decisions (Matthew, 2026-10-03):
- **Applying findings:** apply each project's findings file when it is mapped (Milestone 3),
  not all at once.
- **City-run sites on non-government domains count as official.** They're listed in
  `src/projects/official.ts`; shared vendor hosts (Legistar/Granicus, ArcGIS Online,
  CloudFront) only under the agency's own path.
- **Permit dates count for stages.** A DBI (or city) building permit's first construction
  document date marks "under construction", and its completion date marks a building
  delivered. Word them as permit facts in the UI ("permit marked complete Aug 28, 2026"),
  since they aren't opening dates.
- Some city sites block scripts with Akamai (Oakland, Alameda, Santa Clara, San Jose,
  Sunnyvale, Cupertino, Suisun); their Legistar systems work instead.

## Potrero Power Station: done (2026-10-02)

Network access was broadened on 2026-10-02 and every lead below was read:
- Design for Development, Feb 26, 2020 (Motion 20638):
  `sfplanning.org/sites/default/files/documents/citywide/potreropower_D4D_final.pdf`.
  Figure 6.2.3 Building Height Plan (p. 245) gives each block's height (65 to 240 ft).
  Traced 2026-10-03 into `data/massing/` (see docs/DECISIONS.md).
- Development agreement: Board File 200040, Ordinance 62-20, finally passed Apr 21, 2020,
  effective May 24, 2020 (not May 25). The recorded agreement (Recital H) says affordable
  housing is "intended to constitute thirty percent (30%)" of all units. First amendment:
  Ordinance 67-24 (EIFD).
- 2026 amendments: Addendum 2 (CEQAnet, July 16, 2026) proposes +8 ft on residential blocks
  and more on Blocks 1, 5, 11, 12 and 15 (its Figure 6). The search summary's "65 to 180 ft,
  300 on Block 6" was wrong. Planning Commission recommended them July 30, 2026 (Res. 21945);
  the Board's Land Use Committee recommended File 260724 on Sept 28, 2026; the full Board's
  vote and the SUD ordinance (File 260770) are pending. Until enacted, the 2020 D4D governs.
- Built: the Sophie Maxwell Building, 1212 Maryland St. (DBI permit 202212229038: 8 stories,
  105 homes, 100% affordable; issued Oct 25, 2023; completed Aug 28, 2026). Stage is now
  "partly built".
- UCSF Block 2: Regents approved Sept 19, 2024 (300,000 gsf, 8 stories, 130 ft plus an
  18-ft screen). Construction start (press: Aug 2025) still needs an official source.
- The SF Legistar API (webapi.legistar.com) stops around 2020; read file pages on
  sfgov.legistar.com instead. sfgov.legistar.com is now an official host.

## Hosts approved 2026-10-07

These agency-run systems, on vendor domains under the agency's own name or path, were approved by Matthew on
2026-10-07 and added to `src/projects/official.ts`. The facts that waited on them are now applied (logged in
`CHANGELOG.md`).

| Host | Agency | Facts applied |
|---|---|---|
| `vallejoca.api.civicclerk.com` | City of Vallejo (agendas, staff reports, minutes) | Mare Island: April 27, 2026 report (about 3,131 acres, 9,750–14,400 homes, CEQA schedule); July 28, 2026 extension of the South Mare Island development agreement to Sept 11, 2031; the 2019 Lennar-to-Nimitz transfer; the Connolly Street pause |
| `bart.legistar1.com/bart/`, `webapi.legistar.com/v1/bart/` | BART Board | BART housing: Lake Merritt stays at 557 homes (Building A 360); the Oakland Planning Commission approved the PDP May 19, 2021; West Oakland 522/240; North Berkeley option agreement (June 2026); Ashby West Lot agreement (Feb 2026) |
| `dublin-development.icitywork.com`, `granicus_production_attachments.s3.amazonaws.com/dublin/` | City of Dublin | BART housing: Amador Station approved Aug 10, 2021 (5 stories, 61 ft); its envelope is now drawn at 61 ft |
| `alamedacounty.granicus.com` | Alameda County Board of Supervisors | Oakland Coliseum: County still negotiating price and terms in closed session as of Oct 6, 2026 |
| `solano.legistar.com`, `webapi.legistar.com/v1/solano/` | Solano County | Suisun: County opposed the shipbuilding bill (Aug 25, 2026); the airport commission calls the Draft EIR "forthcoming" (Aug 27, 2026); the Council's June 10, 2025 agreement (County file 25-577) |
| `storage.googleapis.com/proudcity/solanocountylafcoca/` | Solano LAFCo's file store (linked from solanolafco.gov) | Suisun: no annexation application filed with LAFCo as of Aug 10, 2026 |
| `suisun.com` | City of Suisun City (main site) | Suisun: the reimbursement agreement text (growth phased to 2071) |
| `public-gis-missioncity.opendata.arcgis.com` | City of Santa Clara (ArcGIS Hub) | Tasman East: zoning layer license (ODC PDDL 1.0, terms §IX, checked 2026-10-07), recorded in `data/CREDITS.md` |

## Status of the other projects

All projects are mapped and pass the official-sources test. What remains open is listed in
each record: `reported` holds press-only facts the map doesn't show, and `verify` holds
open questions. The San Francisco summary that used to sit here predates the broader
network access; the "Update with full network access" sections in `docs/official-research/`
supersede it.

### Next
- `citypln-m-extnl.sfgov.org`, the Planning Department's document server, answered on 2026-11-23 for Planning Commission
  packets requested by their full address (the links in each hearing's agenda or minutes); its front page still
  doesn't. Packets from 2022 on are there, so the items earlier passes left in `verify` for want of it can be
  checked: 2023+ motion numbers and minutes (536 Mission, San Francisco Gateway, Freedom West), the 2023 plans for 98
  Franklin's 400-ft revision and the 2024 plans for 524 Howard (its massing is a placeholder). See
  `docs/official-research/massing-sf-ten-2026-12.md`.
- The nine projects carried over on 2026-11-23 from the Oct 19 pass (`530-sansome`, `536-mission`, `mission-point`,
  `seely-avenue`, `freedom-circle`, `pleasant-hills`, `santana-row`, `gateway-crossings`, `berkeley-space-center`;
  notes `docs/official-research/candidates-sf-financial-district.md`, `candidates-south-bay-2026-10.md`,
  `candidates-santana-row.md`, `candidates-gateway-crossings.md`, `candidates-berkeley-space-center.md`; leads not
  added in `docs/upkeep/leads-2026-10-19.md`). Neither session could open sfbos.org, sfgov.legistar.com, sf.gov,
  nasa.gov, the UC Regents or the South Bay cities' sites, so the Board's ordinance numbers for 530 Sansome, the
  Planning Commission's 2026 motion numbers and the variance decision letter for 536 Mission, NASA's Record of
  Decision for the Berkeley Space Center and the South Bay projects' permits are open `verify` items; check them when
  those hosts are reachable. Seven of the nine were last fully checked on 2026-10-19.
- The 2026-10-07 pass covered every project then mapped (findings in
  `docs/official-research/update-2026-10-07-*.md`, changes in `CHANGELOG.md`). Still open
  from it: Potrero's ordinance numbers once the Mayor signs; Esmeralda after the Council's
  Oct 14, 2026 action; Mare Island's CEQA notice of preparation (City: late summer 2026).
- SMART (added 2026-10-08, `docs/official-research/candidates-smart.md`): the CTC's vote on the $162.2M Healdsburg
  construction allocation (Oct 15-16, 2026), the Phase 2A award (targeted October 2026; no Board agenda posted as of Oct 8), the Healdsburg station
  site (Board, December 2026), and any Cloverdale funding. Hosts `sonomamarintrain.org` and `planbayarea.org`
  were approved by Matthew on 2026-10-07.
- Lead: CEQAnet lists a final EIR for the Tanforan Redevelopment Project (City of San
  Bruno, SCH 2023120409) posted Oct 5, 2026; check it against the `tanforan` record.
- For each new project: find the official boundary (prefer GIS: a plan area, Special Use
  District or parcels, over tracing a figure), confirm each fact against an agency
  source, and move press-only facts into `reported`. `src/projects/official.ts` lists the
  accepted hosts, and its test enforces the rule.

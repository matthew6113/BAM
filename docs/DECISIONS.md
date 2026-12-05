# Decisions

Choices that shape the map, in the order they were made. The evidence is in
`docs/PLANNING-AUDIT.md`. Newest last.

## 2026-10-01: build plan (approved by Matthew: "continue with all per recommendations")

**Stack**
- Vite + TypeScript + Preact for the UI.
- MapLibre GL JS 6 + PMTiles for the map.
- A Python (uv) and Tippecanoe 2.79 pipeline for the data.
- Playwright for screenshots.
- No deck.gl, because its interleaved mode crashes on MapLibre 6.

**Base data:** the Overture Maps release is pinned to `2026-09-23.1`.
- Buildings, water, counties, city points and context lines all come from Overture.
- The pipeline reads Overture with pyarrow. DuckDB is not used because its extensions are blocked in the build sandbox, and third-party copies are not trusted.

**Building heights:** only mapped (OpenStreetMap, Esri) or measured (USGS lidar) heights are kept. Microsoft's ML estimates are dropped, so 1,021,947 buildings stay flat, along with the ones that never had a height. 1,003,219 of 2,547,306 buildings have a height.

**Data corrections:** the three approved corrections are applied and logged in CHANGELOG.md:
- Potrero's stack is concrete, not brick.
- Potrero's acreage note now cites the Draft EIR.
- Mission Bay's unsourced figures are held out of the map.

**Parcels:** used only as tracing references, never shown, with each county's license checked before use.

**Network:** sfplanning.org and data.sfgov.org are needed before Milestone 2. They are blocked in the build environment.

## 2026-10-01: Milestone 1 defaults (open for Matthew's review)

**Default view:** frames every project's approximate center, not the full nine counties. Panning is limited to the nine counties plus a margin.

**Buildings below zoom 13:**
- "Every building" tiles (80 MB archive): no tile size limit, with Tippecanoe's tiny-polygon reduction keeping density.
- "Lighter" tiles (20 MB) drop too many buildings in the cores. They stay available as an option only.

**Building opacity:**
- The regional ramp starts at 60% at zoom 8 and reaches the spec's 85% at zoom 13.
- Flat 85% is the alternative.
- Both are in the theme (`opacity.buildingsRegional`, `opacity.buildings`).

**Land outside the nine counties:** a faint tint (`outsideRegion`) explains why the buildings stop at the county line.

**Salt ponds:** drawn as water. The toggle changes little, because most South Bay ponds are already mapped as water and the large white areas are tidal marsh.

**Context lines:** freeways, rail and ferries are off by default, as the spec says they are optional. (Superseded 2026-10-02: on by default.)

**Style panel:** on in development, or with `?style=1` in any build. The shortcut is Alt+Shift+S, not a bare "S", per WCAG 2.1.4.

**3D toggle:** 3D tilts the map and shows faint context massing (theme `contextExtrusion`) for buildings with real heights at zoom 14 and above. 2D is flat with tilt and rotate disabled.

**"Partly built" placeholder:** `#5A6B8C`. The spec has no color for this stage.

## 2026-10-02: context lines and hosting (Matthew)

**Context lines are on by default.** Matthew asked to keep the railroads and freeways. The layer now draws:
- Freeways (OSM motorways) and highways (trunk roads). On- and off-ramps appear from zoom 12.
- Railroads: transit (BART, Muni, VTA, cable cars, SFO AirTrain) and every active standard-gauge line (Caltrain, SMART, Union Pacific and BNSF track). Named lines and stretches over 1 km show from the regional view; unnamed yards and spurs only up close.
- Ferry routes.
- Left out: narrow-gauge, funicular and "unknown" track.

**Hosting:** GitHub Pages, with the repository made public.
- **Deploys:** every push to main via `.github/workflows/deploy.yml`.
- **Address:** the site is served from `/BAM/`.
- **Tile files:** street-level building tiles are split into one archive per zoom (13, 14, 15) so no file exceeds 100 MB.
- **Archive:** the Overture extract is kept as a GitHub release asset, so builds keep working after Overture removes the release.
- **Tiles on object storage:** still possible later through `VITE_TILE_BASE_URL`.

## 2026-10-02: Milestone 2, Potrero Power Station (open for Matthew's review)

**Source for the blocks: the approved Design for Development (2026-10-03).** Matthew asked for the D4D's height plan to be traced (2026-10-03). This replaces the 2018 Draft EIR blocks, which were dropped on 2026-10-02 as superseded.
- The site boundary and five sub-areas are still traced from DEIR Figure 2-2 (vector shapes, 13 street intersections, RMS 3.4 m), 29.1 acres.
- Blocks come from D4D Figure 6.2.3, Building Height Plan (p. 245). The legend's 85 and 125 ft fills are spot colours that PDF parsers can't read, so the page is rendered at 200 dpi and each block's pixels are classified against the legend; labels and dimension lines printed on the fills take the colour of the nearest fill.
- Georeferenced on seven street intersections measured from the figure's curb lines, including Phase 1 streets now in OpenStreetMap (Maryland, Humboldt): RMS 2.0 m. Registering the figure's dash-dot site line to the 2018 boundary failed (the two boundaries differ), so it isn't used.
- Each block is a solid to its height limit, labelled "Illustrative massing": the limits are an envelope, not building designs. "180'/85'" tower zones (Blocks 1, 5, 7) are an 85-ft solid with a faint envelope to 180, 220 or 240 ft. "MAX" dimensions in the figure are plan lengths and aren't used.
- Block 9 is a dashed outline: the D4D gives two configurations, with or without Unit 3.
- Every block is "entitled". The Sophie Maxwell Building (DBI permit complete Aug 28, 2026) is cut out of Block 7 and left to the base map; UCSF's Block 2 building has no official construction record yet.
- The 2026 amendments (Addendum 2: +8 ft on residential blocks and more on Blocks 1, 5, 11, 12, 15) aren't drawn until the Board adopts them.
- The stack is 300 ft (DEIR pp. 2-7, 4.D-8) on its OpenStreetMap footprint.

**Fly-in:** 4.5 s flight (`flyTo`, ease in and out), the boundary drawing itself from 35% to 90% of it; then the surroundings within 700 m extrude faintly (0.8 s fade) and the blocks rise over 1.2 s, staggered outward over 0.6 s. Escape, close or back flies back over 3 s to where the viewer was, in the mode (2D or 3D) they were in. Reduced motion: a 160 ms dip to paper, a jump, and no rise.

**Landing camera:** from the south-southwest (bearing -30), pitch 58, zoom 16.4 for a 1440 x 900 window with the panel; smaller views zoom out to keep the site in frame. Option shown: from the southeast.

**Massing opacity by stage (theme `massing.opacity`):** entitled 0.5 (the spec's "light fill"), under construction 0.92, complete 0.95 in ink. Option shown: entitled at 0.78.

**Panel:** 400 px on the right; a bottom sheet over the lower half below 720 px. The caveats (illustrative massing, approximate boundary, with the source link) sit right under the stage bar. Numbers are shown only as stored, so the affordable share stays a percentage. Renderings: none with permission yet, so the official pages are linked.

**Projects list:** a small "Projects" disclosure under the title is the keyboard route in until the Milestone 3 index.

**Deep links:** `/p/{id}`. The build writes `p/{id}/index.html` (with the project's title and summary) and `404.html`, since Pages has no rewrites.

## 2026-10-02: official sources only (Matthew)

Matthew: "I want only official." What it means here:
- **Sources:** every fact shown traces to a public agency or body: adopted plans, hearing minutes, permits, official GIS, the published code. A test enforces this for mapped projects (`src/projects/official.ts`).
- **Press-only facts** move to the project's `reported` record, which the map never shows. For Potrero that is the 2025–26 construction and opening dates, the 2026 amendment request, the "Fifth Space" name and the 30% affordable share. The panel says that reported details are held back.
- **Potrero's stage** is "entitled" until official records (permits, UCSF, the Mayor's Office of Housing) confirm construction and the completed building. Press reports put it at "partly built".
- **Potrero's blocks:** the 2018 Draft EIR blocks are superseded and are not drawn. The map shows the traced site boundary and the 300-ft stack only. The approved block heights come from the Design for Development once it can be read. The Planning Commission minutes of Jan 30, 2020 confirm the approved range for new buildings: 65 to 240 ft.
- **Unmapped projects:** they don't open from a deep link. Their records haven't been checked against official sources yet.
- **Network:** Matthew is broadening the environment's network access so the official sites (sfplanning.org, data.sfgov.org, the code, CEQAnet, UC Regents) can be read.


## Milestone 3 (2026-10-03)

**Boundaries from official GIS first.** 20 projects take their site from a layer their city or
county publishes (special use district, redevelopment area, height district, specific plan
boundary, planned development zoning, or the parcels named in the approval), fetched and
unioned by `make sites`. Where the layer is a proxy, the boundary is labelled approximate:
North Bayshore (approval parcels, which the plan only partly covers), Brisbane Baylands (the
city's draft boundary layer), Downtown West (net zoning acres, 58 of 80 gross) and Brooklyn Basin
(development parcels only, without the parks). Willow Village, Concord, Alameda Point and the
Suisun expansion have no usable layer and are traced from official figures.

**One control is both legend and filter.** The index shows each stage with its colour and count;
pressing a stage hides it from the list and the map. Search (name, aliases, city, county) and an
area select narrow it further. The same filter hides markers, sites and labels on the map, so
the legend always describes what is drawn. Labels stay sparse: the legend lives in the index,
not on the map.

**Records applied when mapped.** As each project went on the map its record was rewritten from
its findings file (official values only; press facts in `reported`), and the official-sources
test now covers it.

**Traced boundaries (four projects without a usable layer).** Willow Village is plotted from its
development agreement's legal description (13 courses, closes to 0.006 ft, 59.17 acres) and placed
on Menlo Park's parcel lines; the Hamilton Avenue parcels in a separate exhibit aren't included.
Concord is the Navy's EDC property map, read from its vector fills and fitted to OpenStreetMap
roads (scale within 0.1% of the map's bar). Alameda Point is the 2022 Site A plan's parcel diagram
on 8 street intersections. The Suisun annexation area is traced from a small raster figure and
labelled approximate (about 30 m). See `pipeline/bam_pipeline/sites/traced_boundaries.py`.

## 2026-10-03 to 10-05: Milestone 4 massing calls (Matthew)

**Piers 30–32 removed** from the map (2026-10-03); listed under `_meta.dropped`.

**Mission Rock H/I/J** stay drawn as a 90-ft podium with a 120-ft envelope (2026-10-05).

**When two official documents disagree, the more recent one wins** (2026-10-05). Downtown West's
block E1 is drawn at the approved Development Agreement's 260 ft (June 2021), not the October 2020
draft design standards' 280 ft. The other Downtown West heights still come from that draft, since
the approved 2021 standards couldn't be retrieved; they are labelled as such and flagged in the
record's `verify` list.

## 2026-10-07: overview look, option E (Matthew)

Chosen from five options (current, soft ink, knockout halos, both, warm paper with both).
The problem: at zooms 10 to 12 the city cores were near-black, and the darker stage dots
(partly built, under construction) disappeared into them.

**Warm paper.** Land `#FBFAF6`, outside the region `#F2F0EA`, water `#E3E8EA`, shoreline
`#9CA6AE`, buildings `#3A3631`, labels `#3A3835`. Still placeholders until Matthew's palette.
The previous cool white colors are kept as the "Cool white (before Oct 7)" preset.

**Soft ink until street level.** Overview buildings ramp 22% (zoom 8) to 45% (zoom 12.5),
then full ink (85%) at zoom 13, where the detail tiles take over. Theme keys
`opacity.buildingsRegional`, `opacity.buildingsCity`, `opacity.buildings`.

**Bigger dots with knockout halos.** Markers are 5 to 8.5 px with a 2 px land-colored ring, over
a soft land-colored halo that clears the building ink around each dot. Both fade out with the
markers between zoom 12 and 13.

Still open: SF's dots overlap at the whole-bay zoom; the slate "partly built" color stays close
to grey; UI chips are pure white on the off-white paper.

## 2026-10-07: stage colors, International orange (Matthew)

Chosen from five schemes (bay blue, International orange, bay teal, a hue per stage, night).
Placeholders still, until Matthew's palette; this supersedes the stage table in SPEC section 4.

| Stage | Color |
|---|---|
| Proposed | `#D0612C` |
| Entitlement | `#C04E1C` |
| Entitled | `#A93F12` |
| Infrastructure | `#8C310C` |
| Under construction | `#6C2408` |
| Partly built | `#8C6A55` |
| Complete | the building ink (`@buildings`) |
| Paused | `#4F6E8E` |
| Distressed | `#7A1E4A` |

- Every stage now has at least 3:1 against land and water (the old light blues failed); a test
  enforces it.
- Paused and distressed sit off the orange ramp (slate blue, plum) so they read as exceptions.
- The previous colors and blues are kept as the "Cool white and blue (before Oct 7)" preset;
  presets can now carry stage colors.
- Still open: the selection outline (`#000000`) is under 3:1 against the building ink; adjacent
  orange stages are close on small dots (the panel always names the stage).

## 2026-10-07: selected site ground (Matthew)

The landed project's site is filled light gray (`selectionFill`, `#DEDAD1`), so the black boundary
reads against it instead of against the building ink (about 2.7:1, under 3:1). The fill sits under
the existing buildings, so footprints that stay on a site still show, and fades in on landing.
The contrast check now measures the selection against this ground (about 13:1).

## 2026-10-07: flood defenses out, SMART extensions in (Matthew)

- The San Francisco waterfront flood defenses come off the map (listed under `_meta.dropped`).
- SMART's northern extensions go on as two line projects:
  - Healdsburg (Windsor to Lytton Springs Road), entitled and funded.
  - Cloverdale (Lytton Springs Road to Cloverdale), drawn as proposed: it is environmentally cleared but has no
    construction funding or schedule, and the lighter, dashed line says so.
- The Healdsburg station is drawn at the Depot/Hudson site in the approved project, named "site under review" while
  SMART consults on a Downtown alternative.
- SMART's lines use the stage colours, not SMART green.
- `sonomamarintrain.org` and `planbayarea.org` are accepted as official hosts.
- Follow-on map change: a proposed line project is dashed (the stage spec's "outline only (dashed)"), and the open
  line's station names draw above other projects' markers.
- Proposed sites are dashed too (Matthew, 2026-10-08: "Used dashed lines"): a dashed stage-coloured outline and no
  fill, per the stage spec. The fill stays in the map at zero opacity, since it is the site's click target. Once
  landed, a proposed site's black boundary also draws dashed; the gray selected-site ground is unchanged. Screenshots:
  `docs/screenshots/proposed/`.
- The panel now shows a line project's program notes (scope, funding) under "Program", after "Where it stands", when it has no housing or
  floor-area numbers; before, transit projects' notes were hidden.

## 2026-10-09: sharing (Matthew: "do all")

- The map moves to **map.matthewhuguet.com** (CNAME in Squarespace DNS, custom domain in GitHub Pages).
  Hosting stays on GitHub Pages. The deploy reads the Pages address each build, so the switch needs no
  code change.
- Link previews: a 1200 × 630 card (`public/share-card.png`, `npm run share-card`), canonical and
  og:url per page, and twitter:card.
- Icons: an ink tile with a stage-coloured dot, drawn from theme.json at build (SVG, 32 px and
  180 px PNGs).
- Byline: "by Matthew Huguet" under the title, linking to www.matthewhuguet.com.
- Squarespace: a project page that links out (copy and screenshots in `docs/share/`), not an embed.

## 2026-10-12: ferry terminals (Matthew)

- Mission Bay, Berkeley Pier and Redwood City ferry terminals added as separate projects.
- New official hosts approved: `sfbayferry.com`, `sanfranciscobayferry.com`, WETA's CloudFront document
  store (path prefix only) and `sfpublicworks.org`.
- Mission Bay Ferry Landing keeps the two Port lots named in its 2018 clearance as its boundary
  (including the water around old Pier 64), not a traced landing.
- Berkeley keeps its wide landing view with the full dredged channel.
- Harbor Bay and Larkspur: add once their environmental documents are published (pre-approved in
  `docs/UPKEEP.md`, step 4).

## 2026-10-13: project dots, option D (Matthew)

Matthew wanted the dots to look less like an app and more like a real map. Chosen from four options
(crisp dots, dots sized by acreage, site shapes once visible, and shapes plus names), drawn on the live
map: `docs/screenshots/markers/options-*.png`; the result is in `after-*.png`. This replaces the
"bigger dots with knockout halos" of Oct 7.

- **Site shapes once visible.** A project is a dot until its site is about 18 px across on screen (the
  side of a square of its area), then its own boundary takes over (`src/map/handover.ts`). Big sites
  (the Suisun expansion, Mare Island, Concord) are shapes from the whole-bay view; small ones (30 Van
  Ness) stay dots until zoom 13. The swap happens at one zoom with a 200 ms fade (instant with reduced
  motion), so a still map never shows a site half drawn. Site fills run from 70% at the regional view
  (`opacity.siteFillRegional`, new) to the 14% street-level tint (`opacity.siteFill`), so the buildings
  on a site show once you're close. Both are in the style panel.
- **Crisp dots.** Solid, 2.75 to 5 px radius, with a 1 px hard paper ring and no soft halo. A proposed
  project's dot is a hollow ring, as its site is a dashed outline. Small sites' dots sit on top. An
  invisible 11 px target under each dot keeps it easy to tap.
- **No dots on lines.** A line project's line is its own symbol at every zoom. The name that sat at
  its midpoint from zoom 12 goes too; hovering still names it, and the open line names its stations.
- **Names** from zoom 8.5, beside each dot or site, the biggest sites placed first. Names that would
  collide are left out, and city names win. A phone's whole-bay view stays unlabelled. A scattered
  program (BART station-area housing) is named once. Clicking a name opens the project.
- The link-preview card is redrawn.

Still open: the Suisun expansion's approximate boundary is the biggest shape at the whole-bay view (it
could be an outline only until zoomed in); whole-bay names could start later (zoom 10) if they feel
busy.

## 2026-10-16/17: phone and accessibility audit (Matthew: "do A, B and D"; "go with the fade, keep F")

From `docs/AUDIT-2026-10.md`:
- **A.** 44 px map buttons on touch screens.
- **B.** A `controlBorder` theme role (3:1) outlines the search box, Area menu, stage filters and the
  suggestion form's fields.
- **D.** Photos have `alt=""`; the caption names them.
- **C, the fade.** With a project open, a soft paper wash from the top-left corner sits behind the
  title and byline, so they read over dense 3D buildings. It isn't shown on the regional view, where
  it would pale the ocean. Options compared: `docs/screenshots/options-cf/`.
- **F, kept.** Phones keep the all-buildings overview. The light set is a far smaller download at
  middle zooms but loses the building print the map is built on.
- E (street-level tile headers only when zoomed in) was done without a look change; G (800 px photos)
  was left, since a 3× phone would still pick the 1200 px file.

## 2026-10-19: BART station housing, one project per station (Matthew)

Matthew: "Please separate out the BART station housing to each individual station." This reverses the
Oct 2026 choice to map BART's station-area housing as one program-level project (`bart-station-housing`,
added 2026-10-07 and kept as the one program record when the ferry terminals were added as separate
projects). Each station is now its own project, so each flies in to its own site and states its own stage:

- `west-oakland-bart` (Mandela Station): under construction, 762 homes.
- `lake-merritt-bart`: under construction, 557 homes.
- `north-berkeley-bart`: entitled, 739 homes.
- `ashby-bart` (West Lot): proposed, up to 600 homes. A developer is selected and negotiating, but no
  application has been filed with the City, so "proposed" rather than "in entitlement".
- `el-cerrito-plaza-bart`: under construction, 743 homes.
- `amador-station` (West Dublin/Pleasanton): entitled, 300 homes.

What goes with the program record: the one-dot-per-station handling for a scattered site (each project now
has one dot like every other), and the program's sums (3,701 homes, 800,000 sq ft of office). The old link
`/p/bart-station-housing` opens the map with the Projects list showing the six stations (`RETIRED_IDS` in
`src/router.ts`). Walnut Creek's last phase, Fremont, Bay Fair and Richmond, which the program record named
but didn't draw, are listed under `_meta.candidatesNotYetResearched`.

## 2026-10-21: Caltrain's Fourth and King railyards (Matthew)

- Matthew: "I want to include the potential redevelopment of Caltrain's railyards near Mission Bay as
  well." Added as `sf-railyards`, in entitlement (application filed March 2026; EIR notice of preparation
  Sept 30, 2026), with its proposed height districts drawn as illustrative envelopes.

## 2026-10-21: Buildings and Transit as two tabs (Matthew)

Matthew: "Can you make the split between transit and building more explicit, two tabs, and they only
show each's projects on the map". The tabs, which sat inside the collapsed Projects list as All,
Buildings and Transportation, now sit under the title as two tabs, Buildings and Transit, with the
open one in ink. There is no All: the page opens on Buildings, and the map draws only the open tab's
projects. A link to a transit project opens on Transit. The data's `transportation` category is
unchanged; only its label is now "Transit", the word Matthew used (every project under it is a rail
line or a ferry terminal). Still open: the label, and whether the tab belongs in the page's address
so a link can open on Transit without naming a project.

## 2026-10-21: the tab in the address (Matthew)

Matthew: "add ?tab=transit to the URL". The open tab is now in the address, so a link or a reload opens
on it: `/?tab=transit`. Buildings, the default, adds nothing, and a project's page (`/p/the-portal`)
leaves it out because the project already says which tab it's in; closing the project puts it back.
Switching tabs replaces the current history entry instead of adding one, and the back and forward
buttons bring back the tab each page had. This settles the address question left open above.

## 2026-10-27: three Central SoMa key sites beside the railyards (Matthew)

Matthew asked to locate the projects around the Caltrain railyard (`docs/official-research/candidates-around-railyards.md`),
then "yes add all three": `655-4th-street`, `88-bluxome` and `flower-mart`, all entitled. Where a site holds
an approval and a revision is under review (the Flower Mart), the stage and the program's figures follow the
approved project and the revision goes in the notes, as for `related-santa-clara` and `schlage-lock`. None has
massing: their plan sets are on the Planning Department's document server, which this session couldn't reach.

## 2026-11-04: sixteen more San Francisco projects (Matthew)

After the Oct 28 citywide scan, Matthew asked to "add all six and the towers", then "the projects near van ness and market,
like the one at van ness and mission". Added: the six over the bar (Freedom West 2.0, the Matson Block, 3333 California, 5M,
San Francisco Gateway, 400 2nd Street), the eight single large buildings (Transbay Parcel F, 524 Howard, Transbay Block 4,
10 South Van Ness, Potrero Yard, 598 Brannan, 725 Harrison and Kaiser's 2190 O'Farrell hospital, which aren't all towers),
and One Oak and 98 Franklin at Van Ness and Market. Potrero Yard, an SFMTA bus garage with homes above, is under Transit;
it can move to Buildings if Matthew prefers. 1338 Mission Street wasn't added: its environmental review was cancelled and its
authorization withdrawn. None has massing.


## 2026-11-23: the Oct 19 pull request closed, its last nine projects added (Matthew)

Matthew: "close #42 and add those nine projects". Pull request #42 (Oct 19, 23 projects) had sat open while most of its
San Francisco projects reached the map from later research (Oct 21 to Nov 4). It is closed without merging, and the nine
it alone held are added from a fresh branch: `530-sansome`, `536-mission`, `mission-point`, `seely-avenue`,
`freedom-circle`, `pleasant-hills`, `santana-row`, `gateway-crossings` and `berkeley-space-center`, with the records,
boundaries, massing and research notes of the Oct 19 pass. `gateway-crossings` sits inside the mapped
`santa-clara-station-area` plan; Matthew chose on Oct 19 to draw it as its own project.

Left on the closed branch (`claude/pensive-wozniak-ymmb75`), not carried over: its records, research notes and massing
for the projects the map already has from the later research (traced or placeholder massing for One Oak, 98 Franklin,
Transbay Parcel F, 524 Howard, 598 Brannan, 725 Harrison, Freedom West, the Matson Block, 400 2nd Street and San
Francisco Gateway, none of which has massing on the map). Using that massing means reconciling each with the mapped
record and boundary first; it is Matthew's call.

## 2026-12-01: massing for ten San Francisco projects (Matthew)

Matthew: "merge #48 and start on the massing for those ten". The ten are One Oak, 98 Franklin, Transbay Parcel F, 524
Howard, 598 Brannan, 725 Harrison, Freedom West, the Matson Block, 400 2nd Street and San Francisco Gateway, mapped on
Nov 4 without massing; the closed branch held massing for each. How they were brought over:

- **Current plans, not superseded ones.** The closed branch drew One Oak's tower from the 2017 plans and 725 Harrison
  from the 2019 plans, because the newer packets couldn't be reached then. Both could on Nov 23, so both are traced from
  the plans of their current approvals (March 2026 and June 2022).
- **The documents decide the site.** Transbay Parcel F's and 400 2nd Street's massing didn't fit the mapped outlines; the
  Planning Commission packets name more lots than the project records did, so the boundaries were corrected.
- **Buildings follow the project's stage.** Freedom West's envelopes are drawn as in entitlement, like the Railyards' and
  the Matson Block's, where the closed branch drew them as proposed.
- **Cameras** come from the closed branch, where they were tuned for these buildings.
- The mapped records keep their own facts and stage (598 Brannan stays entitled, Freedom West keeps "up to 2,393 homes");
  where a source document read for the massing settles or adds a doubt, the record says so.

Open for Matthew (details in `docs/official-research/massing-sf-ten-2026-12.md`): the Matson Block's tower is drawn in
one of the three positions the EIR will study; 98 Franklin is the 2020 design, not the 400-ft revision awaiting its
development agreement; 524 Howard is a placeholder volume; Freedom West's envelopes fill whole parcels.

## 2026-12-05: 98 Franklin shows the revised building (Matthew)

Matthew: "yes, switch 98 Franklin to the revised building". The six-weekly update found that the 400-ft revision's
development agreement passed in July 2023, so the revision is the approved project. The record's key numbers (385 homes)
and the massing (a 38-story, 400-ft tower, traced from the March 2023 plans) now follow it; the 2020 approval is kept as
history in the notes and timeline. This is the same rule as One Oak and 725 Harrison on Dec 1: the map draws the plans
of the approval in force, not an earlier one.

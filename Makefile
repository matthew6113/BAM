# Bay Area megaprojects map. `make data` rebuilds every generated file from scratch
# inputs; `make help` lists the targets.

PY = uv run --directory pipeline python -m

.PHONY: help data tools fetch process buildings tiles fonts glyphs manifest sites photos upkeep dev build test e2e screenshots clean-build

help:
	@echo "make data         Full data pipeline: fetch, process, tile, fonts, glyphs, manifest"
	@echo "make tools        Check that uv, node and tippecanoe are installed"
	@echo "make fetch        Download the Overture extracts into data/raw/ (cached)"
	@echo "make tiles        Rebuild PMTiles from data/build/"
	@echo "make sites        Re-trace project boundaries and massing from their source documents"
	@echo "make photos       Download the approved project photos from Wikimedia Commons into public/photos/"
	@echo "make upkeep       Write the update checklist to docs/upkeep/<date>.md (see docs/UPKEEP.md)"
	@echo "make dev          Start the dev server (http://127.0.0.1:5173)"
	@echo "make test         Data, geometry, theme and helper tests"
	@echo "make e2e          Playwright interaction tests (map controls, fly-in, panel, deep links)"
	@echo "make screenshots  Playwright screenshots of key views into docs/screenshots/m1 and m2"

data: tools fetch process buildings tiles fonts glyphs manifest

tools:
	@command -v uv >/dev/null || (echo "Missing uv: https://docs.astral.sh/uv/" && exit 1)
	@command -v node >/dev/null || (echo "Missing Node 22+" && exit 1)
	@command -v tippecanoe >/dev/null || (echo "Missing tippecanoe 2.79.0 (macOS: brew install tippecanoe)" && exit 1)
	@uv sync --directory pipeline --quiet
	@test -d node_modules || npm install

fetch:
	$(PY) bam_pipeline.fetch

process:
	$(PY) bam_pipeline.process

buildings:
	$(PY) bam_pipeline.buildings

tiles:
	$(PY) bam_pipeline.tiles

fonts:
	$(PY) bam_pipeline.fonts

glyphs:
	node scripts/build-glyphs.mjs

manifest:
	$(PY) bam_pipeline.manifest

# Traced project geometry is committed in data/boundaries/ and data/massing/; this redoes it.
# Downloads each source document once (checked by SHA-256) into data/raw/docs/.
sites:
	$(PY) bam_pipeline.sites.potrero_power_station
	$(PY) bam_pipeline.sites.official_boundaries
	$(PY) bam_pipeline.sites.massing_balboa_reservoir
	$(PY) bam_pipeline.sites.massing_mission_rock
	$(PY) bam_pipeline.sites.massing_pier_70
	$(PY) bam_pipeline.sites.massing_stonestown
	$(PY) bam_pipeline.sites.massing_india_basin
	$(PY) bam_pipeline.sites.massing_mission_bay
	$(PY) bam_pipeline.sites.massing_treasure_island
	$(PY) bam_pipeline.sites.massing_candlestick_point
	$(PY) bam_pipeline.sites.massing_hunters_point_shipyard
	$(PY) bam_pipeline.sites.massing_related_santa_clara
	$(PY) bam_pipeline.sites.massing_parkmerced
	$(PY) bam_pipeline.sites.massing_parkline
	$(PY) bam_pipeline.sites.massing_willow_village
	$(PY) bam_pipeline.sites.massing_downtown_west
	$(PY) bam_pipeline.sites.massing_alameda_point
	$(PY) bam_pipeline.sites.massing_the_rise
	$(PY) bam_pipeline.sites.massing_brooklyn_basin
	$(PY) bam_pipeline.sites.massing_berryessa_flea_market
	$(PY) bam_pipeline.sites.massing_middlefield_park
	$(PY) bam_pipeline.sites.massing_tasman_east
	$(PY) bam_pipeline.sites.massing_schlage_lock
	$(PY) bam_pipeline.sites.massing_sunnydale_hope_sf
	$(PY) bam_pipeline.sites.massing_potrero_hope_sf
	$(PY) bam_pipeline.sites.landuse_moffett_park
	$(PY) bam_pipeline.sites.landuse_suisun_expansion
	$(PY) bam_pipeline.sites.landuse_north_bayshore
	$(PY) bam_pipeline.sites.landuse_concord_naval_weapons_station
	$(PY) bam_pipeline.sites.landuse_brisbane_baylands
	$(PY) bam_pipeline.sites.landuse_esmeralda
	$(PY) bam_pipeline.sites.landuse_mare_island
	$(PY) bam_pipeline.sites.traced_boundaries
	$(PY) bam_pipeline.sites.landuse_sonoma_developmental_center
	$(PY) bam_pipeline.sites.lines_bart_silicon_valley_phase_2
	$(PY) bam_pipeline.sites.lines_the_portal
	$(PY) bam_pipeline.sites.lines_cahsr_sf_sj
	$(PY) bam_pipeline.sites.lines_valley_link
	$(PY) bam_pipeline.sites.lines_smart
	$(PY) bam_pipeline.sites.bart_stations
	$(PY) bam_pipeline.sites.boundary_the_orchards
	$(PY) bam_pipeline.sites.massing_the_orchards
	$(PY) bam_pipeline.sites.boundary_santa_clara_station_area
	$(PY) bam_pipeline.sites.boundary_redwood_life
	$(PY) bam_pipeline.sites.boundary_harvest_lombardo_ranch
	$(PY) bam_pipeline.sites.boundary_east_of_leisure_town
	$(PY) bam_pipeline.sites.boundary_sonoma_county_administration_center
	$(PY) bam_pipeline.sites.boundary_san_carlos_northeast_area
	$(PY) bam_pipeline.sites.boundary_guadalupe_quarry_innovation_center
	$(PY) bam_pipeline.sites.boundary_rose_estates
	$(PY) bam_pipeline.sites.boundary_suisun_logistics_center
	$(PY) bam_pipeline.sites.boundary_bridgehead_industrial
	$(PY) bam_pipeline.sites.boundary_apple_north_san_jose
	$(PY) bam_pipeline.sites.boundary_river_oaks_station
	$(PY) bam_pipeline.sites.boundary_southline
	$(PY) bam_pipeline.sites.massing_southline
	$(PY) bam_pipeline.sites.lines_eastridge_bart_regional_connector
	$(PY) bam_pipeline.sites.massing_oceanwide_center
	$(PY) bam_pipeline.sites.massing_30_van_ness
	$(PY) bam_pipeline.sites.massing_west_midway_reshap
	$(PY) bam_pipeline.sites.landuse_alameda_point_plan
	$(PY) bam_pipeline.sites.massing_alameda_marina
	$(PY) bam_pipeline.sites.boundary_berkeley_pier_ferry
	$(PY) bam_pipeline.sites.boundary_larkspur_ferry_expansion
	$(PY) bam_pipeline.sites.boundary_sf_railyards
	$(PY) bam_pipeline.sites.massing_sf_railyards
	$(PY) bam_pipeline.sites.boundary_central_soma_key_sites
	$(PY) bam_pipeline.sites.boundary_sf_scan_sites
	$(PY) bam_pipeline.sites.boundary_sf_dec_2026_sites
	$(PY) bam_pipeline.sites.massing_freedom_west
	$(PY) bam_pipeline.sites.massing_matson_block
	$(PY) bam_pipeline.sites.massing_san_francisco_gateway
	$(PY) bam_pipeline.sites.massing_400_2nd_street
	$(PY) bam_pipeline.sites.massing_transbay_parcel_f
	$(PY) bam_pipeline.sites.massing_524_howard
	$(PY) bam_pipeline.sites.massing_one_oak
	$(PY) bam_pipeline.sites.massing_98_franklin
	$(PY) bam_pipeline.sites.massing_598_brannan
	$(PY) bam_pipeline.sites.massing_725_harrison
	$(PY) bam_pipeline.sites.massing_530_sansome
	$(PY) bam_pipeline.sites.massing_536_mission
	$(PY) bam_pipeline.sites.massing_mission_point
	$(PY) bam_pipeline.sites.massing_seely_avenue
	$(PY) bam_pipeline.sites.boundary_santana_row
	$(PY) bam_pipeline.sites.massing_santana_row
	$(PY) bam_pipeline.sites.boundary_berkeley_space_center
	$(PY) bam_pipeline.sites.landuse_berkeley_space_center

photos:
	$(PY) bam_pipeline.photos

upkeep:
	$(PY) bam_pipeline.upkeep

dev:
	npx vite --host 127.0.0.1

build:
	npm run build

test:
	npm test

e2e:
	npm run e2e

screenshots:
	npm run screenshots

clean-build:
	rm -rf data/build public/generated

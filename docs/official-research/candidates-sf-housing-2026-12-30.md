# Official-source findings: San Francisco housing projects from a Chronicle article

Checked 2026-12-30. Matthew pasted J.K. Dineen's Chronicle article of Dec 29, 2026 ("S.F. just got applications for
2,000-plus marquee homes") and asked to add the projects it lists that aren't on the map. The article was used only to
find projects: every fact shown comes from Planning Department records, Planning Commission minutes and packets, and
building permits. What only the article reports is in each record's `reported` field, which the map doesn't show.

Sources: Planning records, projects (`qvu5-m3a2`) and non-projects (`y673-d69b`); building permits (`i98e-djp9`); the
Development Pipeline (`6jgi-cpb4`); parcels (`acdm-wktn`), all on data.sf.gov. data.sfgov.org now redirects there with
an HTML page, so scripts should call data.sf.gov directly.

## Added

| In the article | Record | Stage | Homes | Main sources |
|---|---|---|---|---|
| Original Cost Plus store, Taylor St | `2550-taylor` | proposed | 344 | 2026-011016PPS |
| 1301 Van Ness (BevMo) | `1301-van-ness` | in entitlement | 443 | 2026-009027PRJ |
| "95 Howard St." | `95-hawthorne` | proposed | 291 | 2026-010924PRJ |
| First and Mission | `88-first-street` | proposed | 181 | 2026-010654PPS |
| "438 Third St." | `428-3rd-street` | proposed | unconfirmed | 2026-010459PPS, 2026-010461PPS |
| 180 Hawthorne | `180-hawthorne` | entitled | 320 | 2017-004921PRJ |
| 598 Bryant | `598-bryant` | in entitlement | 395 | 2018-014043PRJ, PRV |
| 1111 Sutter | `1111-sutter` | under construction | 303 | 2019-022850IKA; permits 202411215486, 202411215452 |
| 321 Florida | `321-florida` | entitled | 168 | Motion 20865; permit 202010287628 |
| 360 Fifth | `360-5th-street` | entitled | 273 | Motion 22001 and its packet |
| 85 West Portal | `85-west-portal` | proposed | 172 | 2026-007785PPS, 2026-007786PPS |
| The Laurel, Lucky Penny site | `2670-geary` | entitled | 101 | Motion 20065; 2014-002181PRJ |
| 187 affordable homes, Upper Market | `1939-market` | entitled | 187 | 2022-009171PRJ; permit 202211045959 |

## Where the article and the records differ

- **95 Howard and 438 Third**: no filing exists under either address. 95 Hawthorne (Dec 21) and 428 3rd (Dec 3) are the
  matching filings since Thanksgiving. This is an inference from the dates, the building types and the similar addresses.
- **428 3rd**: both filings say "20-unit, 21-story". Twenty looks low for 21 stories, so the count isn't a key number.
- **321 Florida**: the article says 152 homes and that it broke ground in 2026. The approval and the permit issued Nov 6,
  2026 say 168, and the shoring permit was still in plan check on Dec 22, so it stays entitled.
- **360 Fifth**: 273 homes in the approval (also in the article), 272 in the permit application.
- **300 Lake** (already mapped): the article describes a 12-story building; the November filings say up to 8 stories.

## Already on the map

300 Lake (`300-lake-street`), Candlestick Point, 10 South Van Ness (the 67-story tower), 3333 California ("Presidio
Highlands"), Treasure Island (120 affordable homes) and Mission Bay (165 affordable homes). The 350-apartment complex on
the Dogpatch waterfront matches the 350-unit building the press reports for Pier 70 (`pier-70`).

## Not matched

- **"200 in Transbay"**: affordable homes the article says will start in 2027. It names no site. Transbay Block 4 is
  mapped, but its affordable building is about 314 homes. Nothing was added.

## Not drawn

All 13 are boundary only. The approved plans for 360 5th are in the Dec 3, 2026 packet and could be traced. The plans
read for 1111 Sutter (2022) and 2670 Geary (Sept 2017) show superseded designs.

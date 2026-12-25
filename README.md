# China's legged-robot export controls (MOFCOM No. 63): US exposure data

Data and code behind ChinaTalk's analysis of MOFCOM/GACC Announcement 2026 No. 63, which puts certain legged robots, their integrated joints, and legged-robot software and technology under Chinese export licensing from 29 December 2026. Every row links to the public sources it rests on. Data as of 16–22 December 2026.

Run `python scripts/check_numbers.py` (pandas) to reproduce the article's figures from these files.

## Files (`data/`)

| File | What it is |
|---|---|
| `models.csv` | Spec census of Chinese legged robots (quadrupeds, wheel-legged, humanoids) from makers' spec sheets and manuals; each of the seven No. 63 thresholds tested (`a_weight` … `g_climb`: trips / clear / unknown), US availability, and status under three readings. |
| `joints_china.csv` | 181 Chinese integrated joints (actuators) with torque, mass, torque density, and whether each passes the 2B905.b numeric tests (>200 N·m and >100 N·m/kg). |
| `joints_sold_to_us_builders.csv` | The 19 Chinese joints with public specs sold through US channels to US robot builders. |
| `us_holders_of_controlled_models.csv` | The 14 US organizations documented holding a model controlled on the base reading, with sources. Resellers and distributors excluded. |
| `us_registry_by_segment.csv` | Count, by segment, of the ~311 US organizations documented buying or running Chinese legged robots (resellers excluded). |
| `us_holders_legacy_unitree.csv` | The 96 US organizations documented holding Unitree Go1, A1, Aliengo or B1 robots, whose feature firmware ended around 2022. |
| `papers_2026_us_linked.csv` | The 117 US-affiliated legged-robot papers published in 2026 (RSS, CoRL, ICRA, IROS, Humanoids, RA-L, Science Robotics), with the hardware each used and whether it is controlled. |
| `us_sales_2025_scenarios.csv` | Scenario grid for 2025 US sales of controlled Unitree and DEEP Robotics models. |

## Method in brief

**Readings.** *Base reading* (used for all headline figures): the rule's "radio or satellite communication capability" (具备电台或卫星通讯能力) means dedicated radio or satellite links, not ordinary Wi-Fi, Bluetooth or cellular; a robot rated to exactly 55 °C meets the "≥55 °C" line. `controlled_if_wifi_counts` gives the broader reading; `controlled_without_55C_edge` drops the 55 °C edge. One- and two-legged robots that cannot be joined into a controlled robot are outside the hardware entry (2B905.a).

**Models.** Specs come from each maker's own spec sheet or manual; where several sources disagree the maker's document wins. "Sold in the US" means listed by a US dealer or the maker's US store.

**2025 US sales.** Starts from Unitree's IPO prospectus (US share of revenue: 13.3% in 2025) and DEEP Robotics' disclosures; splits revenue across product-mix scenarios; sets US prices so Unitree's US robot margin equals its audited overseas margin; keeps only scenarios whose 2026 continuation fits China's reported direct exports to the US of HS 84798970. The range is the spread across the remaining reference scenarios (`reference_case == True`, column `base_units` for units, `narrow_usd` for dollars), not a statistical interval.

**US organizations.** A registry built from public procurement records (USAspending, SAM.gov, state and university purchasing records), papers, news, FCC filings and city council minutes, one row per organization, each with a source; duplicates merged. A holder counts as controlled only where a source places a controlled model with that organization. Five of the 14 (`depends_on_B1_55C`) rest solely on the Unitree B1 manual's "run the robot in −5 °C–55 °C" line, which mirrors the battery's limits; without it the count is 9.

**Papers.** US-affiliated papers identified from author affiliations; hardware identified from the full text and matched to published specs. The single 2026 paper on a controlled model uses a Unitree B1 and depends on the same 55 °C reading.

**Joints.** Torque and mass from makers' datasheets; torque density computed where not stated. Passing both numbers does not make a joint controlled: it must also be "specially designed" for a controlled legged robot, which is a reading, not a MOFCOM ruling.

## Not included

Raw pulls from US Census and UN Comtrade APIs (fetch them yourself), copies of paywalled sources (linked only), and any non-public information.

## License

Data: CC BY 4.0. Code: MIT. Please cite ChinaTalk.

## Irene Zhang's charts (`irene_charts/`)

Code and data behind the three charts in the China-side section of ChinaTalk's article, by Irene Zhang (ChinaTalk), shared for this repository:

| File | What it is |
|---|---|
| `threshold_venn.html` | The threshold summary graphic (footed vs wheel-legged), static HTML/SVG; thresholds from Announcement No. 63. The two robot photos it references are not included (Spot: Daderot/Wikimedia Commons, CC0; B2-W: Unitree). |
| `matrix.py` + `specs_published_24_models.csv` | "Specs published" chart (12 quadrupeds, 12 humanoids): listed / not listed for each of the 7 metrics, with notes and source URLs. |
| `quads.py` + `quads_22_models.csv` | "Most new quadrupeds meet MOFCOM thresholds" (22 models): meets / below / not published per metric, published figures, launch year and source URLs. |
| `shot.py` | Renders the HTML charts to PNG (needs Playwright). |
| `reconciliation_vs_census.csv` | Where these charts and our census (`data/models.csv`) read a spec differently, and why. |

Notes from Irene: sources are per model, not per value. The scripts were recovered from the session the charts were made in, with later edits re-applied; re-rendered output matches the published charts. Launch year has no source for AgiBot D1 MaxPro (2026 inferred from its manual's date) and none was found for Unitree B2-Ex. The 22-model chart measures weight without payload; the rule tests weight at rated load, so B2, D1 MaxPro and X50 also meet the weight line on the rule's test (no change to their status).

Only one difference changes a controlled/not-controlled call: the LimX W1 meets the 25 km/h wheel-legged speed line only in its optional high-speed package.

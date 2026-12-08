# India’s Road Infrastructure Growth Since 2014

**An interactive Tableau project exploring India’s highways, expressways and road-development evidence.**

During visits home to India, the change I noticed most was on the road. Familiar journeys felt different: wider highways, new expressways and more connections between places. I built this dashboard to put that experience beside the published evidence and let people explore the network for themselves.

**[Open the live Tableau dashboard](https://public.tableau.com/app/profile/shashank.pabitwar/viz/IndiaRoadInfrastructureGrowthSince2014/IndiasRoadInfrastructureGrowthSince2014)** · **[Download the editable Tableau workbook](https://github.com/Shashankpabitwar123/india-road-infrastructure-growth/raw/refs/heads/main/tableau/India_Road_Infrastructure.twbx)**

[![India’s Road Infrastructure Growth Since 2014: published dashboard with an India map, filters, comparison charts and source-linked evidence](docs/images/tableau-dashboard.png)](https://public.tableau.com/app/profile/shashank.pabitwar/viz/IndiaRoadInfrastructureGrowthSince2014/IndiasRoadInfrastructureGrowthSince2014)

*This is a preview exported from the published dashboard. Open the live version to use filters, select map features and follow sources.*

## How the project came together

### 1. Start with the evidence

I brought together dated highway statistics, construction figures, rural-road delivery, monitored projects and available road alignments. The evidence draws on MoRTH, RBI, Parliament, MoSPI, PMGSY and state authorities. Source links remain attached to the records rather than being reduced to one general citation. The [source-link index](data/source-links.csv) and the [exported tables](data/README.md) preserve the material behind the dashboard.

### 2. Make the comparisons meaningful

National highway length is a stock measured at a date. Construction and upgrading are activity over a financial year. They are different measures: upgraded roads and changes in classification mean construction kilometres cannot simply be added to the network total. Each measure keeps its own date and definition; “since 2014” does not mean every series ends in 2026. [Read the methods and limitations](docs/methodology_and_limitations.md).

### 3. Build a map people can explore

- Explore national highways and expressways/corridors, with separate colours for reported construction and planned sections.
- Choose a State/UT, select a road and read its mapped route, available status and source details.
- Compare state highway totals and rural-road delivery using paired maps and consistent scales.
- Select a financial year for construction, follow national trends, and browse project records with budgets, progress and source links.

The dashboard shares a consistent layout with the other projects in this series: headline cards, a large map, a selected-feature information panel and change charts. [See how to open and edit it](tableau/README.md).

## What the dashboard shows

| Measure | Baseline | Later observation |
|---|---:|---:|
| National highway length | 91,287 km · March 2014 | 146,572 km · March 2026 |
| Change in NH length | — | +60.6% |
| National operational high-speed corridors | 93 km · 2014 | 3,052 km · December 2025 |
| NH built or upgraded | — | 10,660 km · FY2024–25 |

These are dated observations presented in the published workbook, not live statistics. Source definitions and coverage matter when comparing them.

## What I used

| Tool | Its role |
|---|---|
| Python | Prepare and reconcile source tables, airport identities or route geometry, and package the project |
| Tableau and Hyper extracts | Store the dashboard-ready data and build interactive maps, charts and filters |
| Tableau Public | Share the dashboard and connect each view to its underlying evidence |

## Explore the work

- [Data tables and source links](data/README.md)
- [Methods, definitions and coverage](docs/methodology_and_limitations.md)
- [Project story](docs/project_story.md)
- [Package verification](docs/release_status.md) and [verification script](scripts/verify_release.py)

## The transport series

- [India’s Road Infrastructure Growth Since 2014](https://github.com/Shashankpabitwar123/india-road-infrastructure-growth)
- [India’s Rail Development Since 2014](https://github.com/Shashankpabitwar123/india-rail-development)
- [India’s Airport Development Since 2014](https://github.com/Shashankpabitwar123/india-airport-development)

**Source organisations:** [MoRTH](https://morth.nic.in/) · [MoSPI](https://www.mospi.gov.in/) · [PMGSY](https://pmgsy.nic.in/) · [RBI](https://www.rbi.org.in/). **Built by Shashank Pabitwar.**

# Peptide and GLP-1 data

The data behind [The State of Peptides and GLP-1s 2026](https://usedrawline.com/data/state-of-peptides-glp-1s-2026/), the annual report by Drawline Research.
It counts public US records (FDA warning letters, studies on ClinicalTrials.gov, reports in FDA's adverse event system) and adds
Drawline's own graded evidence index, a dated US regulatory timeline and what regulators in 6 other places say.

**The report and its method live at [usedrawline.com](https://usedrawline.com/data/state-of-peptides-glp-1s-2026/).** This repository is a copy of its frozen files for people who work with data.
Every number in the report can be counted again from these files.

- Data as of **December 13, 2026**. A published file is never edited quietly: a correction is a new version and a line in [CHANGELOG.md](CHANGELOG.md).
- **Version 2** of the 2026 edition, revised December 14, 2026, dataset key `5f4bb1bcbcf2`. The report page, its JSON, the printed edition and
  Drawline's MCP answers carry the same key; [`manifest.json`](manifest.json) lists it with the sha256 of every file here.
- Free to use with credit ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). See [how to cite](#how-to-cite).
- **No medical reviewer has checked this data.** It is for research and education. It is not medical advice, and nothing here suggests a dose, a schedule or a compound.

## Files

| File | What it holds | Built on |
|---|---|---|
| [`data/2026/report.json`](data/2026/report.json) | Every figure of the report, its findings, the evidence index, the regulatory timeline and the country table, as of December 13, 2026. | Drawline Research |
| [`data/2026/evidence-index.csv`](data/2026/evidence-index.csv) | 210 claimed uses across 89 substances, each with its evidence level on a five-level scale and its source. Graded by Drawline Research; no medical reviewer has checked it. | Drawline Research |
| [`data/2026/regulatory-timeline.csv`](data/2026/regulatory-timeline.csv) | Dated changes from FDA, HHS and DEA for the compounds Drawline covers, each with the agency page it comes from. | Drawline Research |
| [`data/2026/countries.csv`](data/2026/countries.csv) | 6 places, each with its regulator, what the regulator's own pages say and what we looked for and did not find. | Drawline Research |
| [`data/2026/fda-warning-letters.csv`](data/2026/fda-warning-letters.csv) | 193 letters from FDA's warning letter list, each with its recipient as FDA lists it, issue date, category and link on fda.gov. | FDA warning letters (fda.gov) |
| [`data/2026/clinical-trials.csv`](data/2026/clinical-trials.csv) | 199 studies registered on ClinicalTrials.gov for 6 names, each with its phase, status, sponsor and dates. | ClinicalTrials.gov |
| [`data/2026/faers-reports.csv`](data/2026/faers-reports.csv) | Counts of reports in FDA's adverse event reporting system by drug, quarter and reaction. Counts of reports only: not a rate and not proof of cause. | openFDA (FAERS) |
| [`data/2026/faers-dose-terms.csv`](data/2026/faers-dose-terms.csv) | For each GLP-1, the reports naming it with each wrong-dose term, with the openFDA query that returns every count. Counts of reports only: not a rate and not proof of cause. | [its public source](https://open.fda.gov/apis/drug/event/) |
| [`data/2026/findings.json`](data/2026/findings.json) | The report's findings, each with its ID, its limit, its data and its citation. | Drawline Research |

Column lists are in [`schemas/`](schemas). How each count is made is in [`methodology/`](methodology).

## Findings of the 2026 edition

- **DL-2026-001** FDA issued 106 warning letters naming GLP-1s or peptides in 2026, against 72 in 2025 and 15 in the years before. That is more than in every earlier year of our tracker together (87). [Read it in the report](https://usedrawline.com/data/state-of-peptides-glp-1s-2026/#DL-2026-001)
- **DL-2026-002** 139 of the 193 letters (72%) are telehealth letters. 14 name a research peptide. [Read it in the report](https://usedrawline.com/data/state-of-peptides-glp-1s-2026/#DL-2026-002)
- **DL-2026-003** Eli Lilly, Novo Nordisk and Boehringer Ingelheim sponsor 189 of the 199 registered studies we track, and all 87 phase 3 studies. [Read it in the report](https://usedrawline.com/data/state-of-peptides-glp-1s-2026/#DL-2026-003)
- **DL-2026-004** Our BPC-157 search matched 4 ClinicalTrials.gov records: 3 name it as a study drug, and 1 matches without naming it in the study arms. No record had posted registry results at the snapshot date. [Read it in the report](https://usedrawline.com/data/state-of-peptides-glp-1s-2026/#DL-2026-004)
- **DL-2026-005** 138 of the 210 claimed uses we graded (66%) rest on limited human evidence or less. 34 have no good evidence. [Read it in the report](https://usedrawline.com/data/state-of-peptides-glp-1s-2026/#DL-2026-005)
- **DL-2026-006** An FDA advisory committee voted on 7 peptides in 2026 (BPC-157, KPV, TB-500, MOTS-c, Semax, Epitalon and DSIP). Not one of them is FDA-approved. Our tracker holds 8 dated US regulatory changes for the year. [Read it in the report](https://usedrawline.com/data/state-of-peptides-glp-1s-2026/#DL-2026-006)
- **DL-2026-007** In the two goals with the weakest evidence, longevity and energy and muscle and strength, 45 of the 46 claimed uses we graded rest on limited human evidence or less. [Read it in the report](https://usedrawline.com/data/state-of-peptides-glp-1s-2026/#DL-2026-007)
- **DL-2026-008** Four issue dates hold 143 of the 193 warning letters (74%): September 9, 2025, February 20, 2026, June 8, 2026 and November 24, 2026. [Read it in the report](https://usedrawline.com/data/state-of-peptides-glp-1s-2026/#DL-2026-008)
- **DL-2026-009** Of the 115 completed studies we track, 37 (32%) had posted results on ClinicalTrials.gov at the snapshot date. [Read it in the report](https://usedrawline.com/data/state-of-peptides-glp-1s-2026/#DL-2026-009)
- **DL-2026-010** 54 of the 87 phase 3 studies we track were recruiting or active at the snapshot date; 31 were completed. [Read it in the report](https://usedrawline.com/data/state-of-peptides-glp-1s-2026/#DL-2026-010)
- **DL-2026-011** Eli Lilly and Novo Nordisk lead 75 of the 87 phase 3 studies we track (86%). [Read it in the report](https://usedrawline.com/data/state-of-peptides-glp-1s-2026/#DL-2026-011)

Each finding says what it does not show. Read that line before you quote the number: it is in `findings.json` as `limitation`.

## Read this before you use the safety reports

`faers-reports.csv` holds counts of reports, and only that. Anyone can send FDA a report, FDA does not confirm that the drug caused the problem,
and the system does not know how many people took each drug. The counts cannot give a rate, cannot compare one drug with another and are not proof of cause.

## How to cite

> Drawline Research. The State of Peptides and GLP-1s 2026. usedrawline.com, December 13, 2026. https://usedrawline.com/data/state-of-peptides-glp-1s-2026/

To cite one finding, use its ID and its own address, for example `DL-2026-001`: https://usedrawline.com/data/state-of-peptides-glp-1s-2026/#DL-2026-001.
GitHub's "Cite this repository" button reads [CITATION.cff](CITATION.cff).

## Rights

Drawline's own work here (the evidence index, the timeline, the country table, the findings and the way the records are put together) is
licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The three files built on government records hold public records of the US Food and Drug Administration and the
US National Library of Medicine. Those records are theirs, not Drawline's: read [methodology/sources.md](methodology/sources.md) for each source's own terms before you republish them.

## Found an error?

Open an issue, or write to research@usedrawline.com. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Related

- [The report](https://usedrawline.com/data/state-of-peptides-glp-1s-2026/) and the live [data trackers](https://usedrawline.com/data/), updated every week.
- [Drawline's MCP server](https://usedrawline.com/mcp/), for asking an AI assistant about a compound's regulatory status.
- [Drawline](https://usedrawline.com/): a free peptide and injectable dose calculator, guides and compound profiles.

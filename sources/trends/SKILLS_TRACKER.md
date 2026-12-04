# Agent skills by domain — tracker

Latest snapshot: 2026-11-28; change since 2026-11-21 in brackets.
Written by `tools/skills_tracker.py` (weekly, called by the nightly feed script). History: `skills_usage.csv`.
Counts are proxies (public repositories, news items, papers), not adoption by firms. Read trends over several weeks.
Domain words are simple keywords: some are ambiguous on GitHub (support, data, design, security, accounting can match technical uses), so compare a domain with itself over time rather than domains with each other.

## By domain

| Domain | GitHub repos (topic agent-skills + domain word) | News items, last 7 days |
|---|---|---|
| software engineering | 17892 (+1159) | 15 (-4) |
| finance | 246 (+11) | 7 (+5) |
| accounting and audit | 472 (+29) | 2 (-3) |
| legal and compliance | 198 (+9) | 2 (-6) |
| marketing | 684 (+46) | 6 (-6) |
| sales | 275 (+33) | 4 (-2) |
| customer support | 415 (+21) | 1 (-1) |
| human resources | 52 (+5) | 1 (-2) |
| healthcare | 61 (+4) | 1 (-1) |
| education | 525 (+46) | 2 (-3) |
| research and science | 2305 (+124) | 18 (+7) |
| design | 2717 (+189) | 8 (-5) |
| cybersecurity | 1674 (+125) | 12 (-5) |
| data analysis | 1456 (+125) | 10 (+4) |
| operations and supply chain | 245 (+9) | 2 (-6) |

## Overall

- GitHub repositories with topic agent-skills: 49184 (+2984); with topic claude-skills: 18535 (+1384)
- arXiv preprints mentioning agent skills or SKILL.md: 424 (+9)
- OpenAlex works mentioning "agent skills" since 2025: 3788 (+236)

## Research attention by scientific field (OpenAlex)

| Field | Works |
|---|---|
| Computer Science | 2768 (+132) |
| Engineering | 232 (+22) |
| Decision Sciences | 153 (+12) |
| Social Sciences | 136 (+12) |
| Business, Management and Accounting | 96 (+4) |
| Medicine | 72 (+6) |
| Materials Science | 51 (+0) |
| Physics and Astronomy | 40 (+15) |
| Biochemistry, Genetics and Molecular Biology | 38 (+3) |
| Psychology | 36 (+4) |
| Economics, Econometrics and Finance | 32 (+7) |
| Arts and Humanities | 32 (+4) |

Screening rule: a domain whose counts rise for three snapshots in a row, or a jump in news items, is a candidate signal for `/research-watch collect` (check the primary source before recording a SIG). See [[LEAD-020]].

# SW-Eng Group 10 – Team DHBWLingo

Project documents of **Team DHBWLingo (Team 10)** for the Software Engineering project (Part I – Requirements Engineering & OOA), TSA/TSL 25, Prof. Dr. Christian Braunagel, DHBW.

In this project every team has two roles:

- **Client (customer)** for its own product idea. Another team writes the requirements for it.
- **Developer (Requirements Engineering team)** for another team's idea. We elicit the requirements and write the SRS.

| Folder | Our role | Product | Other team |
|---|---|---|---|
| [`Client - DHBW Coach`](Client%20-%20DHBW%20Coach/) | Customer / system owner | **DHBW Coach** – learning app with daily practice tasks, learning paths, points and leaderboards | RE team: TeamDHBP |
| [`Developer - CampusNavigator`](Developer%20-%20CampusNavigator/) | Requirements Engineering team | **CampusNavigator** – campus hub for rooms and bookings, campus map, people directory, timetable, deadlines and library | Customer: Team 9 |

## Repository structure

```
.
├── Client - DHBW Coach/
│   ├── RE-Doc_04_Requirements_List.sdoc      requirements list from v0.4 on (StrictDoc, current version)
│   ├── 01_Inception/                         our Inception Document
│   ├── 02_Meeting-Notes/                     elicitation meeting with TeamDHBP (summary)
│   ├── 03_SRS-Drafts/                        every SRS / requirements list version, as received or with our review
│   └── 04_OOA/                               object-oriented analysis: OOA.md/.pdf, class diagram (OOA.puml/.svg),
│                                             use-cases/ (4 use-case diagrams), sequences/ (2 sequence diagrams)
├── Developer - CampusNavigator/
│   ├── SRS_CampusNavigator.sdoc              our SRS, v1.0 (StrictDoc, source of truth)
│   ├── 01_Inception/                         Inception Document by Team 9
│   ├── 02_Meeting-Notes/                     validation meeting 3: protocol (DE, EN) and handwritten notes
│   ├── 03_SRS-Drafts/                        Markdown versions of our SRS (v0.2, v0.3, v1.0)
│   └── 04_Reviews/                           reviews of SRS v0.2: Team 9's written TBD answers, our internal review notes
├── AI-Usage-Record.md      AI Usage Record for Part I (copy of the record kept in YouTrack DHBW-A-140)
├── scripts/build-docs.sh   builds both documents into output/site
├── site/index.html         landing page of the published site
├── tools/                  Markdown ⇄ .sdoc: sdoc2md.py (export) and the one-off converters (re-import a new version from the other team)
├── strictdoc_config.py     StrictDoc project config (only *.sdoc files are documents)
├── requirements-docs.txt   pinned StrictDoc version for local builds, CI and Zerops
├── zerops.yaml             Zerops build/deploy of the HTML site (service "srs")
├── zerops-import.yaml      one-time Zerops project creation
└── .github/workflows/strictdoc.yml   CI: the build must succeed on every push and PR
```

File names in the subfolders start with the date of the document (`YYYY-MM-DD_…`), so each folder lists in chronological order. Only the `.sdoc` file at the top of each project folder is a StrictDoc document; everything in the numbered folders is kept as it was received or written.

## Working with the requirements (StrictDoc)

Both documents are StrictDoc files. Every requirement, assumption, TBD and use case is a node with a fixed `UID`. Links between them are `RELATIONS` and are checked on every build. Field text uses Markdown. Change requirements in a branch and open a pull request. The diff of the `.sdoc` file is the change log of the requirements.

**CampusNavigator (`SRS_CampusNavigator.sdoc`)**

| Role | From → to | Meaning |
|---|---|---|
| `References` | requirement → requirement / BR / C / A | statement or source refers to the other node |
| `Pending` | requirement / C / A → TBD | depends on an open question in Appendix C |
| `Decided by` | requirement / C / A → TBD | was decided by a closed question in Appendix C (from v0.3 on) |
| `Covers` | use case → requirement | use case realises the requirement |

**DHBW Coach (`RE-Doc_04_Requirements_List.sdoc`)**

| Role | From → to | Meaning |
|---|---|---|
| `References` | requirement → requirement | statement or acceptance criterion refers to the other requirement |
| `Pending` (shown as "Used in" on the TBD) | requirement → TBD | taken from the "Used in" column of the TBD list (§5) |

TBD numbers mentioned inside the requirement text are stale (see §5.1 item 1) and are not links.

The two documents are built as **separate StrictDoc projects**, because both use IDs like `A-01` and `TBD-01` and StrictDoc requires unique UIDs per project. Do not run `strictdoc export .` from the repository root; use the script:

```sh
pip install -r requirements-docs.txt
sh scripts/build-docs.sh                                                  # static site in output/site
strictdoc server "Developer - CampusNavigator" --config strictdoc_config.py   # local editor on http://127.0.0.1:5111
strictdoc server "Client - DHBW Coach" --config strictdoc_config.py
```

### Markdown export

`tools/sdoc2md.py` writes a `.sdoc` back in the Markdown table layout the documents were exchanged in (one table per requirement group, TBD list with the "Affects" / "Used in" column rebuilt from the relations, use cases as Field/Content tables). Use it to send a version to the other team:

```sh
python tools/sdoc2md.py "Client - DHBW Coach/RE-Doc_04_Requirements_List.sdoc"           # -> output/markdown/RE-Doc_04_Requirements_List.md
python tools/sdoc2md.py "Developer - CampusNavigator/SRS_CampusNavigator.sdoc" -o SRS.md
```

The build script also puts both exports on the published site under `export/`. A round trip Markdown → `.sdoc` → Markdown reproduces every requirement row; only blank lines, `---` separators and the order of IDs in the "Affects" / "Used in" column (document order) can differ from a hand-written file. Remarks in a status cell such as "Draft (RE proposal)" move to the Note column, and IDs of deleted requirements are dropped from the "Affects" column (Appendix D records the deletion). StrictDoc's own `--formats markdown` export uses a different, heading-per-requirement layout.

On Windows PowerShell, run the script from Git Bash or call `.venv\Scripts\strictdoc.exe` directly (script execution is blocked by the default policy).

Do not expose `strictdoc server` to the internet; the published version on Zerops is the read-only HTML export.

## Version history

The YouTrack links point to Luca's YouTrack knowledge base, so you need access to that instance to open them. Versions without a link only exist as files from the other team.

### Client – DHBW Coach

| Document | Version | Date | Author | Changes | File | YouTrack |
|---|---|---|---|---|---|---|
| Inception Document | – | 24.11.2026 | DHBWLingo | Project idea submitted for the project exchange | [PDF](Client%20-%20DHBW%20Coach/01_Inception/2026-11-23_DHBW-Coach_Inception-Document.pdf) | [DHBW-A-141](https://lucaperri.youtrack.cloud/articles/DHBW-A-141) (draft) |
| SRS | 0.1 | 27.11.2026 | TeamDHBP (RE) | Draft after the client review meeting | – | – |
| SRS | 0.2 | 28.11.2026 | DHBWLingo (client) | "Status" and "Notes" columns added to all tables, first client review. Open: C-001, FR-013, NFR-004, NFR-005, Moodle interface, KL-001, KL-003, KL-004, KL-006 | [MD](Client%20-%20DHBW%20Coach/03_SRS-Drafts/2026-11-28_SRS_v0.2_client-review.md) | [DHBW-A-145](https://lucaperri.youtrack.cloud/articles/DHBW-A-145) |
| Requirements List (RE-Doc 04) | 0.3 | 27.11.2026 | TeamDHBP (RE) | All requirements revised. Replaces the SRS above, which was outdated. Received under the file name `..._v0.2.md` | [MD](Client%20-%20DHBW%20Coach/03_SRS-Drafts/2026-11-27_Requirements-List_v0.3_TeamDHBP.md) | – |
| Requirements List (RE-Doc 04) | 0.3 | 30.11.2026 | DHBWLingo (client) | Our working copy of v0.3 with a "Notes" column on the TBD list (answers before v0.4) | [MD](Client%20-%20DHBW%20Coach/03_SRS-Drafts/2026-11-30_Requirements-List_v0.3_client-notes.md) | – |
| Requirements List (RE-Doc 04) | 0.4 | 30.11.2026 | DHBWLingo (client) | TBD-01 to TBD-08 answered, TBD-09 scoring rule added, open items in §5.1, v0.2 clarification points carried over in §5.2 | [MD](Client%20-%20DHBW%20Coach/03_SRS-Drafts/2026-11-30_Requirements-List_v0.4_client-review.md) | [DHBW-A-146](https://lucaperri.youtrack.cloud/articles/DHBW-A-146) |
| Requirements List (RE-Doc 04) | 0.4 | 30.11.2026 | DHBWLingo (client) | Migrated to StrictDoc. Content unchanged; TBD "Used in" links and cross-references between requirements are now explicit relations | [SDOC](Client%20-%20DHBW%20Coach/RE-Doc_04_Requirements_List.sdoc) | – |
| SRS | 0.4 | 30.11.2026 | TeamDHBP (RE) | Full SRS with use cases UC-01 to UC-26, draft for the final review (Word original and a Markdown conversion) | [DOCX](Client%20-%20DHBW%20Coach/03_SRS-Drafts/2026-12-01_SRS_v0.4_TeamDHBP.docx), [MD](Client%20-%20DHBW%20Coach/03_SRS-Drafts/2026-12-01_SRS_v0.4_TeamDHBP.md) | – |
| SRS | 1.1 | 01.12.2026 | TeamDHBP (RE) | Final version, accepted by the customer in the client review meeting of 01.12.2026: TBDs resolved, new FR-CONT-018, FR-CRS-007/008, FR-NOT-008, FR-ADM-011 … 014, NFR-PERF-003; requirements history (Appendix D) | [PDF](Client%20-%20DHBW%20Coach/03_SRS-Drafts/2026-12-01_SRS_v1.1_TeamDHBP.pdf) | – |
| OOA class diagram | – | 06.12.2026 | DHBWLingo | Problem-domain class diagram from SRS v1.1 (linguistic analysis, Section V of the lecture) | [PUML](Client%20-%20DHBW%20Coach/04_OOA/OOA.puml), [SVG](Client%20-%20DHBW%20Coach/04_OOA/OOA.svg) | – |
| OOA document | 1.0 draft | 06.12.2026 | DHBWLingo | Use-case model, linguistic analysis steps 1–7, class diagram, lists of classes and relationships, system-level sequence diagrams | [MD](Client%20-%20DHBW%20Coach/04_OOA/OOA.md), [PDF](Client%20-%20DHBW%20Coach/04_OOA/OOA.pdf) | – |

Meeting notes: [elicitation meeting with TeamDHBP, 26.11.2026](Client%20-%20DHBW%20Coach/02_Meeting-Notes/2026-11-26_Elicitation-Meeting_TeamDHBP.md).

Overview page in YouTrack: [Client - DHBW Coach (DHBW-A-144)](https://lucaperri.youtrack.cloud/articles/DHBW-A-144).

### Developer – CampusNavigator

| Document | Version | Date | Author | Changes | File | YouTrack |
|---|---|---|---|---|---|---|
| Inception Document | – | 18.11.2026 | Team 9 | Project idea of the customer | [PDF](Developer%20-%20CampusNavigator/01_Inception/2026-11-18_CampusNavigator_Inception-Document.pdf) | – |
| SRS | 0.1 | 24.11.2026 | DHBWLingo (RE) | First draft from the Inception Document and elicitation session 1 | – | – |
| SRS | 0.2 | 25.11.2026 | DHBWLingo (RE) | Verification and performance requirements softened, appointment booking removed (now TBD-14) | [MD](Developer%20-%20CampusNavigator/03_SRS-Drafts/2026-11-26_SRS_v0.2.md) | [DHBW-A-143](https://lucaperri.youtrack.cloud/articles/DHBW-A-143) |
| SRS | 0.2 (rev.) | 26.11.2026 | DHBWLingo (RE) | Abstract user class "User" added, sources and TBD references reviewed, use-case diagram aligned (see Appendix D) | [MD](Developer%20-%20CampusNavigator/03_SRS-Drafts/2026-11-26_SRS_v0.2.md) | [DHBW-A-143](https://lucaperri.youtrack.cloud/articles/DHBW-A-143) |
| SRS | 0.2 (rev.) | 30.11.2026 | DHBWLingo (RE) | Migrated to StrictDoc. Content unchanged; references, open TBDs and use-case coverage are now explicit relations | [SDOC](Developer%20-%20CampusNavigator/SRS_CampusNavigator.sdoc) | – |
| SRS | 0.3 | 01.12.2026 | DHBWLingo (RE) | Results of validation meeting 3 with Team 9: all TBDs closed, priorities removed, self-registration, consultation appointments, invitations and booking limit, notifications, navigation handoff to the default map app, static calendar import split from subscriptions, DSGVO and data residency (C-05, C-06, §5.6), use cases UC1 to UC20 written out (see Appendix D) | [MD](Developer%20-%20CampusNavigator/03_SRS-Drafts/2026-12-01_SRS_v0.3.md) | – (draft in AFFiNE) |
| SRS | 1.0 | 01.12.2026 | DHBWLingo (RE) | Approved by Team 9 (RE2): all requirements Agreed; language, accessibility (WCAG 2.1 AA), reliability, performance (normal network conditions defined), capacity (50 concurrent users) and security requirements added; BR-09 workstation limit; invitations no longer count towards the booking limit | [SDOC](Developer%20-%20CampusNavigator/SRS_CampusNavigator.sdoc), [MD](Developer%20-%20CampusNavigator/03_SRS-Drafts/2026-12-01_SRS_v1.0.md) | – (in AFFiNE) |

Meeting notes: validation meeting 3 on 01.12.2026, protocol [DE](Developer%20-%20CampusNavigator/02_Meeting-Notes/2026-12-01_Validation-Meeting-3_Protocol_DE.pdf) / [EN](Developer%20-%20CampusNavigator/02_Meeting-Notes/2026-12-01_Validation-Meeting-3_Protocol_EN.pdf) and [handwritten notes](Developer%20-%20CampusNavigator/02_Meeting-Notes/2026-12-01_Validation-Meeting-3_Handwritten-Notes.pdf). Reviews of v0.2: [TBD answers of Team 9](Developer%20-%20CampusNavigator/04_Reviews/2026-12-01_TBD-Answers_Team9.md) (given before meeting 3; some answers changed in the meeting) and [our internal review notes](Developer%20-%20CampusNavigator/04_Reviews/2026-11-30_Internal-Review-Notes_SRS-v0.2.md).

Project overview (timeline, grading, phase checklist): [SWE Project Part I (DHBW-A-140)](https://lucaperri.youtrack.cloud/articles/DHBW-A-140).

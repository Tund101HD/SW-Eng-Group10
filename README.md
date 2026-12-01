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
│   ├── DHBW_Coach_Inception_Document.pdf     our Inception Document (project exchange 24.11.2026)
│   ├── SRS_DHBW_Coach_v0.2.md                SRS by the RE team, v0.2 with our client review
│   ├── RE-Doc_04_Requirements_List_v0.3.md   requirements list as received from the RE team
│   ├── RE-Doc_04_Requirements_List_v0.4.md   requirements list v0.4 with our client review (frozen, before the StrictDoc migration)
│   └── RE-Doc_04_Requirements_List.sdoc      requirements list from v0.4 on (StrictDoc)
├── Developer - CampusNavigator/
│   ├── CampusNavigator_Inception_Document.pdf   Inception Document by Team 9
│   ├── SRS_CampusNavigator.sdoc                 our SRS for CampusNavigator, v1.0 (StrictDoc, source of truth)
│   └── SRS_CampusNavigator.md                   frozen Markdown version 0.2 (rev.), before the StrictDoc migration
├── scripts/build-docs.sh   builds both documents into output/site
├── site/index.html         landing page of the published site
├── tools/                  Markdown ⇄ .sdoc: sdoc2md.py (export) and the one-off converters (re-import a new version from the other team)
├── strictdoc_config.py     StrictDoc project config (only *.sdoc files are documents)
├── requirements-docs.txt   pinned StrictDoc version for local builds, CI and Zerops
├── zerops.yaml             Zerops build/deploy of the HTML site (service "srs")
├── zerops-import.yaml      one-time Zerops project creation
└── .github/workflows/strictdoc.yml   CI: the build must succeed on every push and PR
```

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
| Inception Document | – | 24.11.2026 | DHBWLingo | Project idea submitted for the project exchange | [PDF](Client%20-%20DHBW%20Coach/DHBW_Coach_Inception_Document.pdf) | [DHBW-A-141](https://lucaperri.youtrack.cloud/articles/DHBW-A-141) (draft) |
| SRS | 0.1 | 27.11.2026 | TeamDHBP (RE) | Draft after the client review meeting | – | – |
| SRS | 0.2 | 28.11.2026 | DHBWLingo (client) | "Status" and "Notes" columns added to all tables, first client review. Open: C-001, FR-013, NFR-004, NFR-005, Moodle interface, KL-001, KL-003, KL-004, KL-006 | [MD](Client%20-%20DHBW%20Coach/SRS_DHBW_Coach_v0.2.md) | [DHBW-A-145](https://lucaperri.youtrack.cloud/articles/DHBW-A-145) |
| Requirements List (RE-Doc 04) | 0.3 | 27.11.2026 | TeamDHBP (RE) | All requirements revised. Replaces the SRS above, which was outdated. Received under the file name `..._v0.2.md` | [MD](Client%20-%20DHBW%20Coach/RE-Doc_04_Requirements_List_v0.3.md) | – |
| Requirements List (RE-Doc 04) | 0.4 | 30.11.2026 | DHBWLingo (client) | TBD-01 to TBD-08 answered, TBD-09 scoring rule added, open items in §5.1, v0.2 clarification points carried over in §5.2 | [MD](Client%20-%20DHBW%20Coach/RE-Doc_04_Requirements_List_v0.4.md) | [DHBW-A-146](https://lucaperri.youtrack.cloud/articles/DHBW-A-146) |
| Requirements List (RE-Doc 04) | 0.4 | 30.11.2026 | DHBWLingo (client) | Migrated to StrictDoc. Content unchanged; TBD "Used in" links and cross-references between requirements are now explicit relations | [SDOC](Client%20-%20DHBW%20Coach/RE-Doc_04_Requirements_List.sdoc) | – |

Overview page in YouTrack: [Client - DHBW Coach (DHBW-A-144)](https://lucaperri.youtrack.cloud/articles/DHBW-A-144).

### Developer – CampusNavigator

| Document | Version | Date | Author | Changes | File | YouTrack |
|---|---|---|---|---|---|---|
| Inception Document | – | 18.11.2026 | Team 9 | Project idea of the customer | [PDF](Developer%20-%20CampusNavigator/CampusNavigator_Inception_Document.pdf) | – |
| SRS | 0.1 | 24.11.2026 | DHBWLingo (RE) | First draft from the Inception Document and elicitation session 1 | – | – |
| SRS | 0.2 | 25.11.2026 | DHBWLingo (RE) | Verification and performance requirements softened, appointment booking removed (now TBD-14) | [MD](Developer%20-%20CampusNavigator/SRS_CampusNavigator.md) | [DHBW-A-143](https://lucaperri.youtrack.cloud/articles/DHBW-A-143) |
| SRS | 0.2 (rev.) | 26.11.2026 | DHBWLingo (RE) | Abstract user class "User" added, sources and TBD references reviewed, use-case diagram aligned (see Appendix D) | [MD](Developer%20-%20CampusNavigator/SRS_CampusNavigator.md) | [DHBW-A-143](https://lucaperri.youtrack.cloud/articles/DHBW-A-143) |
| SRS | 0.2 (rev.) | 30.11.2026 | DHBWLingo (RE) | Migrated to StrictDoc. Content unchanged; references, open TBDs and use-case coverage are now explicit relations | [SDOC](Developer%20-%20CampusNavigator/SRS_CampusNavigator.sdoc) | – |
| SRS | 0.3 | 01.12.2026 | DHBWLingo (RE) | Results of validation meeting 3 with Team 9: all TBDs closed, priorities removed, self-registration, consultation appointments, invitations and booking limit, notifications, navigation handoff to the default map app, static calendar import split from subscriptions, DSGVO and data residency (C-05, C-06, §5.6), use cases UC1 to UC20 written out (see Appendix D) | – | – (draft in AFFiNE) |
| SRS | 1.0 | 01.12.2026 | DHBWLingo (RE) | Approved by Team 9 (RE2): all requirements Agreed; language, accessibility (WCAG 2.1 AA), reliability, performance (normal network conditions defined), capacity (50 concurrent users) and security requirements added; BR-09 workstation limit; invitations no longer count towards the booking limit | [SDOC](Developer%20-%20CampusNavigator/SRS_CampusNavigator.sdoc) | – (in AFFiNE) |

Project overview (timeline, grading, phase checklist): [SWE Project Part I (DHBW-A-140)](https://lucaperri.youtrack.cloud/articles/DHBW-A-140).

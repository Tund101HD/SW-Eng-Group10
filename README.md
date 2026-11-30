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
│   └── RE-Doc_04_Requirements_List_v0.4.md   requirements list v0.4 with our client review
└── Developer - CampusNavigator/
    ├── CampusNavigator_Inception_Document.pdf   Inception Document by Team 9
    └── SRS_CampusNavigator.md                   our SRS for CampusNavigator
```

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

Overview page in YouTrack: [Client - DHBW Coach (DHBW-A-144)](https://lucaperri.youtrack.cloud/articles/DHBW-A-144).

### Developer – CampusNavigator

| Document | Version | Date | Author | Changes | File | YouTrack |
|---|---|---|---|---|---|---|
| Inception Document | – | 18.11.2026 | Team 9 | Project idea of the customer | [PDF](Developer%20-%20CampusNavigator/CampusNavigator_Inception_Document.pdf) | – |
| SRS | 0.1 | 24.11.2026 | DHBWLingo (RE) | First draft from the Inception Document and elicitation session 1 | – | – |
| SRS | 0.2 | 25.11.2026 | DHBWLingo (RE) | Verification and performance requirements softened, appointment booking removed (now TBD-14) | [MD](Developer%20-%20CampusNavigator/SRS_CampusNavigator.md) | [DHBW-A-143](https://lucaperri.youtrack.cloud/articles/DHBW-A-143) |
| SRS | 0.2 (rev.) | 26.11.2026 | DHBWLingo (RE) | Abstract user class "User" added, sources and TBD references reviewed, use-case diagram aligned (see Appendix D) | [MD](Developer%20-%20CampusNavigator/SRS_CampusNavigator.md) | [DHBW-A-143](https://lucaperri.youtrack.cloud/articles/DHBW-A-143) |

Project overview (timeline, grading, phase checklist): [SWE Project Part I (DHBW-A-140)](https://lucaperri.youtrack.cloud/articles/DHBW-A-140).

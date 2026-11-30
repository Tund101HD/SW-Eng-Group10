# SRS – CampusNavigator

| | |
|---|---|
| Product | CampusNavigator |
| Customer / system owner | Team 9 |
| Requirements Engineering team | Team DHBWLingo (Team 10) |
| Course | Software Engineering, TSA/TSL 25, Prof. Dr. Christian Braunagel |
| Version | 0.2 (draft for review with Team 9 deadline 27.11.2026) |
| Date | 25.11.2026 |

## Revision history

| Version | Date | Author | Change |
|---|---|---|---|
| 0.1 | 24.11.2026 | Team DHBWLingo | First draft from the Inception Document and elicitation session 1 |
| 0.2 | 25.11.2026 | Team DHBWLingo | Softening of verification requirements and removal of appointment bookings. Softening of performance requirements. |

---

## 1. Introduction

### 1.1 Purpose

This document specifies the software requirements for CampusNavigator. This can then later be used for implementation and Object-Oriented Analysis (Part I)
implementation.

### 1.2 Document conventions

**Requirement IDs.** Every requirement has a unique ID of the form `<type>-<area>-<nn>`:

| Prefix | Meaning |
|---|---|
| FR | Functional requirement (section 4) |
| IF | External interface requirement (section 3) |
| NFR | Non-functional requirement (section 5) |
| BR | Business rule (section 5.5) |
| C | Design and implementation constraint (section 2.5) |
| A | Assumption or dependency (section 2.7) |

**Keywords.** "shall" marks a mandatory requirement, "should" a desired one. Can marks an optional addon. Priority is given separately.

**Priority (MoSCoW).** *Must* – required for a mvp. *Should* – important, included if feasible. *Could* – desirable, first candidate to drop. *Won't* – explicitly out of scope for the mvp. Priorities in this draft are proposed by the RE team and are to be negotiated with Team 9.

**Source.** `INC §<section>` refers to the Inception Document, `EL-<n>` to a question of elicitation session 1 (see Elicitation 1 – CampusNavigator), `UCD` to the initial use-case diagram, `RE` to a requirement derived by the RE team that still needs confirmation by Team 9.

**Verification.**

| Method | Meaning |
|---|---|
| Unit tests | Verified by automated tests of the implementation |
| Inspection | Verified by review of the user interface, running system, design or documentation, including manual walkthroughs |
| None | Not verifiable by itself; only used for constraints and assumptions |

**Status.** *Elicited* – confirmed by Team 9 during elicitation. *Draft* – taken from the Inception Document or derived by the RE team, not yet confirmed. *Open* – depends on an open question in Appendix C. *Agreed* – approved in the validation review until Monday, 30.11.2026.


### 1.3 Product scope

CampusNavigator is an application that targets universities in general. The mvp will assess the use-case on the DHBW as a proof of concept (EL-12). At its core, CampusNavigator aims to be a centralized hub for students and organization: Room availability and booking, campus navigation, personal planning and consultant communication stand at its core.


**Out of scope for the mvp:**
- Route calculation or turn-by-turn navigation on the campus map (EL-2).
- Publishing of user-generated content such as formula collections by students (EL-10).
- A separate library database; the existing library system is reused (EL-8, EL-9).
- Grades, unless decided otherwise (TBD-02).

### 1.4 References

1. Team 9, *CampusNavigator – Inception Document*, 18.11.2026.
2. Team DHBWLingo, *Elicitation 1 – CampusNavigator* (meeting notes).
3. Wiegers, *Software Requirements Specification template* (IEEE-based), https://web.cs.dal.ca/~hawkey/3130/srs_template-ieee.doc (lecture suggested template)

---

## 2. Overall description

### 2.1 Product perspective

CampusNavigator is a new, self-contained product. It does not replace existing university systems but connects them and organizes their data:

- **Rapla / iCalendar feeds** – source of lecture timetables and room occupancy by lectures.
- **Library system** – existing catalogue and availability data; The App simply builds its own search UI and sends queries to it.
- **University calendars** – import and export of room bookings to keep availability consistent.

The product consists of a mobile client and a backend service that stores bookings, deadlines, personal timetable entries and campus master data.

### 2.2 Product functions

- Show room availability for a period and reserve seminar rooms and laboratory workstations.
- Show a top-down campus and building map with room numbers and searchable locations (Inspiration taken from the TUM campus app).
- Provide an overview of teaching staff, persons of interest and, how their offices and consultation hours and how to reach them.
- Import a personal timetable and manage personal entries in conjunction with other data from university services.
- Show assignment deadlines and milestones published by lecturers and provide reminders for them.
- Search the library catalogue and show book availability.

### 2.3 User classes and characteristics

| User class | Description | Rights |
|---|---|---|
| User | General class that every group is assigned implicitly | Covers basic abilities that are required to use the app |
| Student | Largest group, uses the app daily, often new to the campus | Find rooms and people, book rooms and consultation times, manage timetable, view deadlines, search the library |
| Lecturer / professor | Teaching staff | All student functions; maintain own contact data and consultation times; publish assignments, deadlines and milestones |
| Laboratory manager | Separate user group, assignable to users by administrators (EL-13) | Used in combination with "Lecturer" class. Required for managing laboratory bookings and laboratory permissions |
| Administrator | University administration / IT | Manage user accounts, roles, rooms and campus master data |

Teaching assistants appear in the directory (INC §Proposed solution); whether they are a separate user class is open (TBD-08).

### 2.4 Operating environment

- Main client: smartphone app (EL-11). The platform (Android, iOS or both) is open (TBD-12).
- Further platforms are planned later; the design shall not prevent them (NFR-POR-02).
- Backend service.

### 2.5 Design and implementation constraints

| ID | Constraint | Source | Verification |
|---|---|---|---|
| C-01 | Library data shall be obtained from the existing library system; no separate library database is built. | EL-8, EL-9 | Inspection |
| C-02 | Timetables at the reference university are provided by Rapla. | INC §Personal timetable | None |
| C-03 | The system shall be implementable in Part II and not grow out of scope. | Assignment | None |
| C-04 | The user interface language is TBD (TBD-13). | RE | None |

### 2.6 Assumptions and dependencies

| ID | Assumption / dependency | Source |
|---|---|---|
| A-01 | The university provides building floor plans and room master data (room number, type, floor, building, workstation count for laboratories). | RE |
| A-02 | The library system offers an interface that CampusNavigator may query. | EL-9 |
| A-03 | Every user has a university account. | RE |

---

## 3. External interface requirements

### 3.1 User interfaces

| ID | Title | Requirement | Priority | Source | Verification | Status |
|---|---|---|---|---|---|---|
| IF-UI-01 | Mobile-first UI | The user interface shall be designed for smartphone screens. | Must | EL-11 | Inspection | Elicited |
| IF-UI-02 | Booking feedback | Rejected bookings shall be reported in the UI immediately with the reason for the rejection. | Must | EL-3 | Inspection | Elicited |
| IF-UI-03 | Lecture vs. booking | The UI shall visually distinguish room occupancy by lectures from occupancy by reservations. | Should | EL-4 | Inspection | Elicited |

### 3.2 Hardware interfaces

| ID | Title | Requirement | Priority | Source | Verification | Status |
|---|---|---|---|---|---|---|
| IF-HW-01 | Device location | For the live location function, the client shall use the device's location services. | Could | INC §Campus orientation | Inspection | Open (TBD-01) |

### 3.3 Software interfaces

| ID | Title | Requirement | Priority | Source | Verification | Status |
|---|---|---|---|---|---|---|
| IF-SW-01 | iCalendar import | The system shall support the calendar formats iCalendar, webcal://, and CalDAV. | Must | INC §Personal timetable, EL-6 | Unit tests | Elicited |
| IF-SW-02 | iCalendar import | The system shall import calendars in all supported (IF-SW-01) formats. | Must | INC §Personal timetable, EL-6 | Unit tests | Elicited |
| IF-SW-03 | Rapla | The system shall import Rapla timetables via their iCalendar link. | Must | INC §Personal timetable | Inspection | Draft |
| IF-SW-04 | Calendar export | The system shall export calendars in iCalendar format. | Should | INC §Rooms, EL-6 | Unit tests | Elicited |
| IF-SW-05 | Library system | The system shall send search and availability queries to the existing library system and display its responses. | Should | EL-9 | Inspection | Elicited |
| IF-SW-06 | University booking calendars | The system shall import and export room bookings from/to the university's existing calendars. | Should | INC §Rooms | Inspection | Draft |
| IF-SW-07 | Authentication | User authentication should use the university's identity provider. | Should | RE | Inspection | Open (TBD-04) |

### 3.4 Communications interfaces

| ID | Title | Requirement | Priority | Source | Verification | Status | Note |
|---|---|---|---|---|---|---|---|
| IF-COM-01 | Encrypted transport | Sensitive information between client and backend shall be encrypted (TLS). | Must | RE | Inspection | Draft | Sensitive information includes passwords, confidential files (such as personal files) and official documents |

---

## 4. System features

### 4.1 User accounts, roles and permissions

**Description and priority.** Users sign in and receive rights according to their role. Laboratory might depend on a prior introduction and liability wager. Priority: Must.

**Stimulus / response.** Administrator assigns the laboratory manager group → user gets laboratory management functions. Laboratory manager marks a student as allowed for a laboratory → student can book workstations there.

| ID | Title | Requirement | Priority | Source | Verification | Status |
|---|---|---|---|---|---|---|
| FR-USR-01 | Sign-in | The system shall require users to sign in before using personal functions (bookings, timetable). | Must | RE | Unit tests | Draft |
| FR-USR-02 | Account management | Administrators shall be able to create, edit and deactivate user accounts. | Must | UCD | Unit tests | Open (TBD-04) |
| FR-USR-03 | Roles | The system shall support the roles user, student, lecturer, laboratory manager and administrator. | Must | INC §Intended users, RE | Inspection | Draft |
| FR-USR-04 | Role inheritance | Lecturers shall have all student functions; laboratory managers shall have all lecturer functions. | Must | INC §Intended users, EL-13 | Inspection | Elicited |
| FR-USR-05 | Lab manager group | Administrators shall be able to assign the laboratory manager group to a user and remove it. | Must | EL-13 | Inspection | Elicited |
| FR-USR-06 | Lab permission flags | The system shall store per user and laboratory whether the user has completed the induction for that laboratory. | Must | EL-5 | Inspection | Elicited |
| FR-USR-07 | Assign lab permission | Laboratory managers shall be able to set and remove the induction flag of a user for their laboratories. | Must | EL-5 | Inspection | Open (TBD-03) |

### 4.2 Rooms and availability

**Description and priority.** Users see which rooms are free in a period and filter by room type. Priority: Must.

**Stimulus / response.** User selects a period and a room type → system lists the rooms, marks occupied ones and shows why they are occupied (lecture or reservation). Only laboratories can be booked by multiple people.

| ID | Title | Requirement | Priority | Source | Verification | Status |
|---|---|---|---|---|---|---|
| FR-ROOM-01 | Availability view | The system shall show the availability of rooms for a period selected by the user. | Must | INC §Rooms | Unit tests | Draft |
| FR-ROOM-02 | Mark occupied rooms | The system shall mark rooms that are occupied in the selected period instead of hiding them. | Must | EL-1 | Inspection | Elicited |
| FR-ROOM-03 | Room type filter | The system shall allow filtering rooms by type; seminar room or laboratory. | Must | EL-1 | Inspection | Elicited |
| FR-ROOM-04 | Workstation availability | For laboratories, the system shall show the number of free workstations in the selected period. | Must | EL-4 | Inspection | Elicited |
| FR-ROOM-05 | Lectures block rooms | The system shall treat rooms used by a lecture as occupied. | Must | EL-4 | Inspection | Elicited |
| FR-ROOM-06 | Room master data | Administrators shall be able to create, edit and delete rooms with number, type, building, floor and, for laboratories, the number of workstations. | Must | INC §Intended users, UCD | Unit tests | Draft |
| FR-ROOM-07 | Show room on map | From a room in the availability view, the user shall be able to open its location on the campus map. | Should | INC §Campus orientation | Inspection | Draft |
| FR-ROOM-08 | Navigation in buildins | The system won't provide the ability to navigate to the room or show navigation instructions otherwise. | Won't | EL-2 | Inspection | Elicited |

### 4.3 Room and laboratory reservations

**Description and priority.** Users reserve a whole seminar room or individual laboratory workstations. The system prevents conflicts and enforces the business rules in section 5.5. Priority: Must.

**Stimulus / response.** User selects a free room or workstation and a time slot → system checks BR-01 to BR-04 → booking is stored and the slot becomes unavailable, or the booking is rejected with a reason.

| ID | Title | Requirement | Priority | Source | Verification | Status |
|---|---|---|---|---|---|---|
| FR-BOOK-01 | Book seminar room | Users shall be able to reserve a whole seminar room for a time slot. | Must | EL-4 | Unit tests | Elicited |
| FR-BOOK-02 | Book lab workstation | Users shall be able to reserve one or more workstations in a laboratory for a time slot. | Must | EL-4 | Unit tests | Elicited |
| FR-BOOK-03 | No double booking | The system shall reject a reservation that overlaps an existing reservation or lecture for the same room, or that exceeds the free workstations of a laboratory. | Must | INC §Rooms | Unit tests | Draft |
| FR-BOOK-04 | Validate rules | The system shall reject a reservation that violates a business rule (BR-01 to BR-04). | Must | EL-3, EL-5 | Unit tests | Elicited |
| FR-BOOK-05 | Lab permission check | The system shall only allow laboratory reservations for users with the induction flag for that laboratory. | Must | EL-5 | Unit tests | Elicited |
| FR-BOOK-06 | Own reservations | Users shall be able to view and cancel their own reservations. | Must | RE | Inspection | Draft |
| FR-BOOK-07 | Manage lab bookings | Laboratory managers shall be able to view and cancel all reservations of their laboratories. | Must | INC §Stakeholders | Inspection | Draft |
| FR-BOOK-08 | Approve lab bookings | Laboratory reservations shall require approval by a laboratory manager before they become valid. | Could | INC §Stakeholders | Inspection | Open (TBD-03) |
| FR-BOOK-09 | Lecture conflicts | If a lecture is added for a room that is already reserved, the system shall notify the affected users. | Should | RE | Unit tests | Open (TBD-05) |
| FR-BOOK-10 | Calendar sync | Reservations shall be synchronised with the university's existing calendars (IF-SW-06). | Should | INC §Rooms | Inspection | Draft |

### 4.4 Campus map

**Description and priority.** A top-down map of the campus and its buildings shows where a location is. No routes are calculated (EL-2). Priority: Must.

**Stimulus / response.** User searches for a room or office → map opens on the correct building and floor with a marker on the location.

| ID | Title | Requirement | Priority | Source | Verification | Status |
|---|---|---|---|---|---|---|
| FR-MAP-01 | Building plans | The system shall show a top-down map of each building floor with room numbers. | Must | EL-2 | Inspection | Elicited |
| FR-MAP-02 | Campus overview | The system shall show the campus buildings and their entrances. | Must | INC §Campus orientation | Inspection | Draft |
| FR-MAP-03 | Floor selection | Users shall be able to switch between the floors of a building. | Must | INC §Campus orientation | Inspection | Draft |
| FR-MAP-04 | Location search | Users shall be able to search for locations (rooms, offices) by name or number. | Must | EL-2 | Inspection | Elicited |
| FR-MAP-05 | Markers | The map shall place a marker on a searched location. | Must | EL-2 | Inspection | Elicited |
| FR-MAP-06 | Room references | Room references in other parts of the application (timetable, directory, reservations) should open the corresponding location on the map. | Could | INC §Campus orientation | Inspection | Draft |
| FR-MAP-07 | Live location | The system should show the user's current position on the campus map. | Could | INC §Campus orientation, UCD | Inspection | Open (TBD-01) |
| FR-MAP-08 | Map data | Administrators shall be able to maintain buildings, floors and floor plans. | Must | RE, A-01 | Inspection | Draft |

### 4.5 People directory

**Description and priority.** A directory of teaching staff with contact data, offices and consultation hours. Priority: directory Must

**Stimulus / response.** Student opens a lecturer's profile → sees contact data and role (if also laboratory manager).

| ID | Title | Requirement | Priority | Source | Verification | Status |
|---|---|---|---|---|---|---|
| FR-PPL-01 | Directory | The system shall provide a directory of professors, lecturers and teaching assistants with institutional email address, office and consultation hours. | Must | INC §People | Inspection | Draft |
| FR-PPL-02 | Directory search | Users shall be able to search the directory by name. | Must | INC §People, RE | Unit tests | Draft |
| FR-PPL-03 | Office on map | From a profile, users shall be able to open the office location on the campus map. | Should | INC §People | Inspection | Draft |
| FR-PPL-04 | Maintain own profile | Lecturers shall be able to maintain their own contact information and consultation times. | Must | INC §People | Inspection | Draft |
| FR-PPL-05 | Consultation slots | Lecturers shall be able to define consultation slots. | Should | INC §People | Unit tests | Draft |
| FR-PPL-06 | Published vs. confirmed | The system shall distinguish published consultation hours from confirmed individual appointments. | Should | INC §Problem statement | Inspection | Open (TBD-14) |

### 4.6 Personal timetable

**Description and priority.** Users import their timetable and add personal entries. Entries link to rooms and lecturers. Priority: Must.

**Stimulus / response.** User enters a Rapla or iCalendar link → system imports the entries → entries appear in the timetable with links to room and lecturer.

| ID | Title | Requirement | Priority | Source | Verification | Status |
|---|---|---|---|---|---|---|
| FR-TT-01 | Import timetable | Users shall be able to import a timetable from a Rapla link or supported calendars (IF-SW-01) feed. | Must | INC §Personal timetable, EL-13 | Unit tests | Elicited |
| FR-TT-02 | Standard formats | The import shall accept any calendar in any supported (IF-SW-01) format. | Should | EL-6 | Unit tests | Elicited |
| FR-TT-03 | Feed refresh | Imported feeds shall be updated periodically. | Should | RE | Unit tests | Draft |
| FR-TT-04 | Personal entries | Users shall be able to add, edit and remove personal timetable entries. | Must | INC §Personal timetable | Unit tests | Draft |
| FR-TT-05 | Link to room | A timetable entry with a room shall link to that room on the map. | Should | INC §Personal timetable | Inspection | Draft |
| FR-TT-06 | Link to lecturer | A timetable entry with a lecturer shall link to the lecturer's directory profile. | Should | INC §Personal timetable | Inspection | Draft |
| FR-TT-07 | Own items in timetable | The timetable shall also show the user's reservations and consultation appointments. | Should | RE | Inspection | Open (TBD-14) |
| FR-TT-08 | Export | Users shall be able to export their timetable in iCalendar format. | Could | UCD, RE | Inspection | Draft |

### 4.7 Assignments, deadlines and milestones

**Description and priority.** Lecturers publish assignments with deadlines and milestones; users see them next to their timetable. Priority: Must.

**Stimulus / response.** Lecturer creates an assignment with milestones → affected students see the deadlines in their overview.

| ID | Title | Requirement | Priority | Source | Verification | Status |
|---|---|---|---|---|---|---|
| FR-DL-01 | Create assignment | Lecturers shall be able to create assignments with a title, description and final deadline. | Must | INC §Deadlines | Unit tests | Draft |
| FR-DL-02 | Milestones | Lecturers shall be able to define several milestones with their own deadlines for one assignment. | Must | INC §Deadlines | Inspection | Draft |
| FR-DL-03 | Edit assignment | Lecturers shall be able to edit and delete their assignments and milestones. | Must | UCD | Unit tests | Draft |
| FR-DL-04 | Audience | Lecturers shall be able to define which students an assignment applies to. | Must | RE | Inspection | Open (TBD-07) |
| FR-DL-05 | Deadline overview | Students and teaching staff shall see a central overview of all deadlines and milestones that apply to them. | Must | INC §Deadlines | Inspection | Draft |
| FR-DL-06 | Deadlines with timetable | Deadlines shall be viewable alongside the personal timetable. | Should | INC §Deadlines | Inspection | Draft |

### 4.8 Library

**Description and priority.** Own search UI on top of the existing library system. Priority: Should.

**Stimulus / response.** User enters a search term → system queries the library system → results with availability are shown.

| ID | Title | Requirement | Priority | Source | Verification | Status |
|---|---|---|---|---|---|---|
| FR-LIB-01 | Book search | Users shall be able to search for books within CampusNavigator. | Should | INC §Library, EL-9 | Inspection | Elicited |
| FR-LIB-02 | Availability | The system shall show the availability of a book as provided by the library system. | Should | EL-8 | Inspection | Elicited |
| FR-LIB-03 | No own catalogue | The system shall not store its own copy of the library catalogue. | Should | EL-9 | Inspection | Elicited |
| FR-LIB-04 | Modifiability | The implementation shall be modifiable to support future different library systems. | Should | EL-9, EL-12, RE | Inspection | Elicited |

---

## 5. Other non-functional requirements

### 5.1 Performance requirements

Values are proposals by the RE team (TBD-10).

| ID | Title | Requirement | Priority | Source | Verification | Status |
|---|---|---|---|---|---|---|
| NFR-PERF-01 | Availability query | Room availability for one day shall be displayed within 5 s under normal network conditions. | Should | RE | Inspection | Draft |
| NFR-PERF-02 | Booking response | The result of a reservation request shall be shown within 5 s. | Should | RE | Inspection | Draft |
| NFR-PERF-03 | Concurrent bookings | Concurrent reservation requests for the same slot shall never result in more than one confirmed reservation. | Must | RE | Unit tests | Draft |

### 5.2 Safety requirements

No safety-critical functions. Not applicable.

### 5.3 Security and privacy requirements

| ID | Title | Requirement | Priority | Source | Verification | Status |
|---|---|---|---|---|---|---|
| NFR-SEC-01 | Role-based access | Every function shall be restricted to the roles listed in section 2.3. | Must | INC §Intended users | Unit tests | Draft |
| NFR-SEC-02 | Private entries | Personal timetable entries shall be visible only to their owner, including towards administrators. | Must | EL-7 | Inspection | Open (TBD-15) |
| NFR-SEC-03 | Student data | Lecturers and administrators shall only see student data that their function requires. | Must | EL-13 | Inspection | Open (TBD-06) |
| NFR-SEC-04 | Location data | The live location shall only be determined after the user's consent and shall not be stored on the server. | Must | INC §Stakeholders | Inspection | Open (TBD-01) |
| NFR-SEC-05 | Directory data | The directory shall only contain institutional contact data. | Must | INC §People | Inspection | Draft |
| NFR-SEC-06 | Accounts | Accounts shall only be created with university credentials and not using personal emails. | Must | RE | Inspection | Open (TBD-04) |

### 5.4 Software quality attributes

| ID | Title | Requirement | Priority | Source | Verification | Status |
|---|---|---|---|---|---|---|
| NFR-USE-01 | Quick orientation | A user new to the campus shall be able to locate a given room on the map in no more than 3 interactions from the start screen. | Should | INC §Campus orientation, EL-2 | Inspection | Draft |
| NFR-POR-01 | Mobile platform | The client shall run on smartphones (platform TBD-12). | Must | EL-11 | Inspection | Elicited |
| NFR-POR-02 | Further platforms | Business logic shall be separated from the platform-specific UI so that further platforms can be added. | Should | EL-11 | Inspection | Elicited |
| NFR-ADA-01 | Multiple universities | University-specific data (buildings, rooms, floor plans, opening hours, people, external system links) shall be configurable without code changes. | Must | EL-12 | Inspection | Elicited |
| NFR-ADA-02 | Multiple universities 2 | Connection to university endpoints should be abstracted such that adding different architectures requires only a translation layer. | Should | EL-12, RE | Inspection | Draft |
| NFR-MNT-01 | Testability | Booking rules (BR-01 to BR-04) shall be implemented so that they can be tested without UI or external systems. | Should | RE | Inspection | Draft |


### 5.5 Business rules

| ID | Title | Rule | Priority | Source | Verification | Status |
|---|---|---|---|---|---|---|
| BR-01 | Time limit | A reservation shall not exceed 24 hours. | Must | EL-3 | Unit tests | Elicited |
| BR-02 | Opening hours | Reservations shall lie within the opening hours of the university. | Must | EL-3 | Unit tests | Elicited |
| BR-03 | Booking unit | Laboratories are booked per workstation. Seminar rooms are booked as a whole. | Must | EL-4 | Unit tests | Elicited |
| BR-04 | Laboratory induction | Only users with the induction flag for a laboratory may book it. | Must | EL-5 | Unit tests | Elicited |

---

## 6. Other requirements

None so far.

---

## Appendix A: Glossary

| Term | Definition |
|---|---|
| Rapla | Resource and timetable planning system used by the DHBW, which supports iCalendar exports|
| iCalendar | Standard calendar data format (RFC 5545, `.ics`) |
| Induction flag | Marker that a user has completed the safety induction for a laboratory |
| Milestone | Intermediate deadline of an assignment |

## Appendix B: Analysis models

### B.1 Use-case diagram (refined)

Suggested changes towards the initial diagram based on elicitation results: role inheritance (EL-13), laboratory manager added (EL-13), students may import their own calendar (EL-13), "Navigate to a room" replaced by "Find location on map" (EL-2), grades left out pending TBD-02, library import/export replaced by a query interface (EL-9), consultation appointment booking left out pending TBD-14.

```plantuml
@startuml
left to right direction
actor User <<abstract>>
actor Student
actor Lecturer
actor "Laboratory Manager" as LabMgr
actor Administrator as Admin
actor "Library System" as Lib <<system>>
actor "Rapla / Calendar" as Cal <<system>>

Student --|> User
Admin --|> User
Lecturer --|> Student
LabMgr --|> Lecturer

rectangle CampusNavigator {
  usecase "View room availability" as UC1
  usecase "Book room / workstation" as UC2
  usecase "Find location on map" as UC3
  usecase "View directory profile" as UC4
  usecase "Manage timetable" as UC6
  usecase "Import calendar" as UC7
  usecase "View deadlines" as UC8
  usecase "Search library" as UC9
  usecase "Maintain own profile" as UC10
  usecase "Manage assignments and milestones" as UC11
  usecase "Manage lab bookings and inductions" as UC12
  usecase "Manage users and roles" as UC13
  usecase "Manage rooms and campus data" as UC14
}

' Baseline for every signed-in user
User --> UC1
User --> UC3
User --> UC4
User --> UC6
User --> UC9

' Student and inheriting roles
Student --> UC2
Student --> UC8

Lecturer --> UC10
Lecturer --> UC11
LabMgr --> UC12
Admin --> UC13
Admin --> UC14
UC6 ..> UC7 : <<include>>
UC7 --> Cal
UC9 --> Lib
UC2 ..> UC1 : <<include>>
@enduml
```

### B.2 Detailed use cases

#### UC2 – Book room / workstation

| Field | Content |
|---|---|
| Actor | Student (and inheriting roles) |
| Precondition | User is signed in. |
| Trigger | User selects a free room or laboratory in the availability view. |
| Main flow | 1. User selects room, date and time slot (and number of workstations for laboratories). 2. System checks overlap with lectures and reservations (FR-BOOK-03) and the business rules BR-01 to BR-04. 3. System stores the reservation and shows a confirmation. 4. The slot is shown as occupied to other users. |
| Alternative flows | 2a. A check fails: system rejects the request and shows the reason (IF-UI-02). 2b. Laboratory without induction flag: system rejects the request (FR-BOOK-05). |
| Postcondition | Reservation stored and visible in the user's timetable (FR-TT-07). |
| Requirements | FR-BOOK-01 to FR-BOOK-06, BR-01 to BR-04, NFR-PERF-03 |

#### UC7 – Import calendar

| Field | Content |
|---|---|
| Actor | User (and inheriting roles) |
| Precondition | User is signed in. |
| Trigger | User enters a Rapla link or iCalendar URL. |
| Main flow | 1. System fetches the feed. 2. System parses the entries and links rooms and lecturers where they can be matched. 3. Entries appear in the timetable. |
| Alternative flows | 1a. Feed not reachable or not valid iCalendar: system shows an error and imports nothing. 2a. Room or lecturer not found: entry is imported without a link. |
| Postcondition | Feed is stored and refreshed periodically (FR-TT-03). |
| Requirements | FR-TT-01 to FR-TT-03, FR-TT-05, FR-TT-06, IF-SW-01 to IF-SW-03 |

## Appendix C: To be determined

| ID | Question | Affects | Background |
|---|---|---|---|
| TBD-01 | Is the live location in scope for release 1? Outdoor GPS only, or also indoors? | FR-MAP-07, IF-HW-01, NFR-SEC-04 | In the Inception Document and the use-case diagram, not discussed in elicitation. |
| TBD-02 | Are grades in scope? | 1.3 Product scope | "View Grade" and "Import/Export Grades" appear in the initial use-case diagram but not in the text. |
| TBD-03 | With the induction flag, is a laboratory booking valid immediately, or does it still need approval by a laboratory manager? Who sets the flag? | FR-USR-07, FR-BOOK-08 | Inception Document: lab managers approve bookings. Elicitation: flags enable booking. |
| TBD-04 | Are accounts created by administrators, or does sign-in use the university's identity provider (SSO)? | FR-USR-02, IF-SW-07, NFR-SEC-06 | Diagram shows "Create User Account". |
| TBD-05 | What happens to an existing reservation if a lecture is scheduled in the same room later? | FR-BOOK-09 | Elicitation distinguishes lectures and reservations but not their priority. |
| TBD-06 | Which student information may lecturers and administrators see? | NFR-SEC-03 | Elicitation note on the use-case diagram is ambiguous; the text of the Inception Document is to be used as the reference. |
| TBD-07 | How is the audience of an assignment defined (course, class, group)? | FR-DL-04 | Not covered in elicitation. |
| TBD-08 | Are teaching assistants a separate user class with own rights? | 2.3 | Listed in the directory, not in the user roles. |
| TBD-09 | Which interface does the existing library system offer? | IF-SW-05, A-02 | Needed for feasibility. |
| TBD-10 | Are the proposed performance values acceptable? | 5.1 | Proposed by the RE team. |
| TBD-11 | Can reservations and appointments be cancelled, and until when? | FR-BOOK-06 | Not covered in elicitation. |
| TBD-12 | Android, iOS or both for mvp? | NFR-POR-01 | Elicitation: mobile app first, multiplatform in mind. |
| TBD-13 | User interface language(s)? | C-04 | Not discussed. |
| TBD-14 | Should users be able to book appointments with lecturers / laboratory managers in the app? | 4.5 People directory, FR-PPL-06, FR-TT-07 | Removed by the RE team on 25.11. pending a scope decision. |
| TBD-15 | May anyone besides the owner, including administrators, see private timetable entries? | NFR-SEC-02 | Elicitation question on data protection (EL-7) was not answered. |

## Appendix D: Requirement history

Discussions and decisions per requirement. New entries are added after each meeting with Team 9 or after this document changed.

| Date | Requirement(s) / Location | Discussion | Decision | Meeting |
|---|---|---|---|---|
| 23.11.2026 | FR-ROOM-02, FR-ROOM-03 | Show only free rooms or offer a filter? | Mark occupied rooms; filter by seminar room and laboratory. | Elicitation 1 |
| 23.11.2026 | FR-MAP-01 to FR-MAP-05, scope | What does "quick orientation" mean: street-view images, top-down map with path, or directions? | Top-down building plan with room numbers and markers on searchable locations; no route calculation. | Elicitation 1 |
| 23.11.2026 | BR-01, BR-02, IF-UI-02 | Limits on booking duration or frequency? | 24 h limit, within opening hours, invalid bookings rejected immediately in the UI. Meaning of the 24 h limit still open at that point. | Elicitation 1 |
| 23.11.2026 | FR-BOOK-01, FR-BOOK-02, BR-03, IF-UI-03 | Whole rooms or individual seats? | Laboratories per workstation, seminar rooms as a whole; lectures and reservations are distinguished. | Elicitation 1 |
| 23.11.2026 | FR-USR-06, FR-BOOK-05, BR-04 | Students without induction must not enter laboratories. | User flags assigned after induction enable laboratory booking. | Elicitation 1 |
| 23.11.2026 | FR-TT-02, IF-SW-01, IF-SW-02, IF-SW-04 | Only iCalendar and Rapla, or also e.g. Google Calendar? | Support standardised formats. | Elicitation 1 |
| 23.11.2026 | NFR-SEC-02 | Should private entries be hidden from others, including admins? | No answer yet (TBD-15). | Elicitation 1 |
| 23.11.2026 | FR-LIB-01 to FR-LIB-03, C-01 | Physical or online availability? New search portal or existing one? | Reuse the existing system; own UI that sends requests to it. | Elicitation 1 |
| 23.11.2026 | Scope | May students upload and publish formula collections? | No. | Elicitation 1 |
| 23.11.2026 | NFR-POR-01, NFR-POR-02 | Target platform? | Mobile app as main focus, multiplatform in mind. | Elicitation 1 |
| 23.11.2026 | NFR-ADA-01 | Only for the DHBW? | Should work for several universities, DHBW as the concrete example. | Elicitation 1 |
| 23.11.2026 | FR-USR-04, FR-USR-05, FR-TT-01, NFR-SEC-03 | Use-case diagram: missing permissions for lecturers and admins, laboratory managers missing, students cannot import calendars. | Text of the Inception Document is the reference; laboratory managers become a separate assignable user group; students can import calendars. | Elicitation 1 |
| 25.11.2026 | NFR-PERF-01, NFR-PERF-02 | Softening | Required time raised to 5 s (from 2 s). | RE |
| 25.11.2026 | NFR-ADA-02 | Added | Added to further specify FR-LIB-04 "modifiability". | RE |
| 25.11.2026 | 4.5 People directory | Appointments removed | Appointments with lecturers removed from 4.5 and added as a TBD question (scope) for the deadline 30.11.2026. | RE |
| 26.11.2026 | 2.3 User classes, 5.3 Security and privacy, 5.4 Software quality attributes, Appendix B | Added | Abstract user class "User" added as the baseline assigned to everyone. | RE |
| 26.11.2026 | Sources, cross-references, Appendix C | Review of sources and references | Sources and statuses corrected where the elicitation did not support them; TBD references updated to the new numbering; TBD-15 re-added for NFR-SEC-02; duplicate ID NFR-SEC-05 (Accounts) renamed to NFR-SEC-06. | RE |
| 26.11.2026 | Appendix B.1 | Use-case diagram aligned with the removal of appointments | "Book consultation appointment" removed from the diagram, "Maintain own profile and consultation slots" renamed to "Maintain own profile" (TBD-14). | RE |

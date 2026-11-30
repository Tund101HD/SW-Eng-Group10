# Software Requirements Specification: DHBWLingo

**Requirements Engineering Team:** TeamDHBP
**Customer (System Owner):** DHBWLingo
**Status:** 27.11.2026, draft after Client Review Meeting
**Version:** 0.2
**Document structure:** based on the IEEE-based SRS template

---

## Revision History

| Name | Date | Reason For Changes | Changes | Version |
| --- | --- | --- | --- | --- |
| TeamDHBP (Development) | 27.11.2026 | Draft after Client Review Meetings |  | 0.1 |
| DHBWLingo (Customer) | 28.11.2026 | Updated "Status" and "Notes" columns to all tables in first client revision. | Open: C-001, FR-013, NFR-004, NFR-005, Moodle (interface), KL-001, KL-003, KL-004, KL-006. Agreed with notes: FR-015, NFR-008, NFR-009, KL-002, KL-005. | 0.2 |

---

## 1. Introduction

### 1.1 Purpose
This document specifies the requirements for the web application "DHBWLingo". The app is intended to motivate students to learn consistently throughout the semester through daily learning tasks, gamification, and rewards.

### 1.2 Scope
A web application for students, professors, and administrators within the DHBW infrastructure. Out of scope: replacing examinations or contributing to module grades.

### 1.3 Definitions

| Term | Meaning | Status | Notes |
|---|---|---|---|
| Learning task | A short exercise that can be completed on a daily basis | agreed | |
| Streak | Number of consecutive days with at least one completed learning task | agreed | |
| Points | Credits awarded for completed learning tasks, basis for rewards | agreed | |
| Reward | A benefit defined by the course owner or administration, redeemable with points | agreed | |
| Level | A stage within a learning path | agreed | |
| Learning path | A thematically ordered sequence of learning tasks | agreed | |
| Task database | Central collection of all approved learning materials | agreed | |
| Internship phase | A study period spent outside the university | agreed | |

### 1.4 References
- IEEE SRS template (Karl Wiegers): https://web.cs.dal.ca/~hawkey/3130/srs_template-ieee.doc
- Client Review Meeting notes, 24.11.2026

---

## 2. Overall Description

### 2.1 Product Perspective
DHBWLingo is a standalone web system. It uses the existing university authentication and stores all data exclusively within the DHBW infrastructure.

### 2.2 User Classes

| Role | Description | Status | Notes |
|---|---|---|---|
| Student | Completes learning tasks, collects points, redeems rewards | agreed | |
| Professor | Provides learning materials and tasks for their own courses | agreed | |
| Administration | Maintains rewards, internship periods, and configuration | agreed | |

### 2.3 Assumptions and Constraints

**Assumptions**

| ID | Assumption | Rationale | Consequence if the assumption is wrong | Status | Notes |
|---|---|---|---|---|---|
| ASM-001 | The automatic evaluation in the MVP covers only multiple-choice tasks. Free-text tasks are evaluated through self-assessment. | Reduces complexity; AI-based evaluation requires domain knowledge and time | An evaluation service is added (e.g., an existing library or an LLM service). FR-002 remains valid unchanged. | agreed | |
| ASM-002 | The university identity provider supplies identity, degree programme, and courses. | Custom authentication would be security-critical and time-consuming | If course data is unavailable, administration assigns courses manually | agreed | |
| ASM-003 | Rewards are entries in the system. Their financing lies outside the software. | Financing is not yet clarified and is not a software function | No impact on the software, only on the administrative process | agreed | |
| ASM-004 | Internship phases are stored as time periods in the system and maintained by administration. | The study administration system does not provide this data reliably | Without maintenance, the streak continues normally and users may lose their streak | agreed | |
| ASM-005 | The DHBW data protection officer reviews the concept before productive operation. | Responsibility for data protection does not lie with the development team | If rejected, the architecture must be reassessed | agreed | |
| ASM-006 | Uploaded materials are reviewed by lecturers before release. Previous exams are published only with the consent of the lecturers. | Protects against incorrect content and reduces copyright risks | The operator bears the legal risk; the review process must be binding | agreed | |
| ASM-007 | Points per task, thresholds, and streak rules are configurable and not hard-coded. | Allows adjustments without new development; see NFR-007 | Changes require a deployment instead of a configuration change | agreed | |
| ASM-008 | Tasks from professors are optional by default. The course can mark them as mandatory. | Avoids pressure on students and questions about grading | Mandatory tasks require stricter traceability requirements | agreed | |
| ASM-009 | Load assumption: approx. 5,000 students per campus, peak load of 10% concurrent users. Availability of 99% during lecture periods as a target value. | Enables architectural decisions; must be confirmed by the customer team | Infrastructure is adjusted; NFR-004 and NFR-006 are reassessed | agreed | |

**Constraints**

| ID | Constraint | Status | Notes                                                                                                                |
|---|---|--------|----------------------------------------------------------------------------------------------------------------------|
| C-001 | The application is a web app. | Open   | Web App implies multiplatform which has been excluded by meeting 2 for the mvp. Proposed fix: Change to mobile only. |
| C-002 | Operation exclusively within the DHBW infrastructure. | agreed |                                                                                                                      |
| C-003 | Financing of rewards is not part of the system (see ASM-003). | agreed |                                                                                                                      |

---

## 3. Functional Requirements

| ID | Requirement                                                                                                                                                   | Source / Reference | Status | Notes                                                                                                                       |
|---|---------------------------------------------------------------------------------------------------------------------------------------------------------------|---|--------|-----------------------------------------------------------------------------------------------------------------------------|
| FR-001 | The system shall provide students with a selection of learning tasks each day. The number and duration of tasks are configurable.                             | Client Review (daily learning impulse); ASM-007 | agreed |                                                                                                                             |
| FR-002 | The system shall evaluate a student's answer to a learning task and provide immediate feedback.                                                               | ASM-001 | agreed |                                                                                                                             |
| FR-003 | The system shall award points for each completed learning task.                                                                                               | Client Review (points system); ASM-007 | agreed |                                                                                                                             |
| FR-004 | The system shall maintain a streak counter that increases for each day with at least one completed learning task and resets when a day passes without a task. | Client Review (streaks) | agreed |                                                                                                                             |
| FR-005 | The system shall organize learning content into levels and learning paths.                                                                                    | Client Review (levels and learning paths) | agreed |                                                                                                                             |
| FR-006 | The system shall display the student's progress (points, level, streak).                                                                                      | Project motivation goal | agreed |                                                                                                                             |
| FR-007 | The system shall allow students to redeem collected points for a reward once a configured threshold is reached.                                               | Client Review (reward system); ASM-003, C-003 | agreed |                                                                                                                             |
| FR-008 | The system shall allow professors to upload learning materials (scripts, exercises, previous exams) to the task database.                                     | Client Review (task database) | agreed |                                                                                                                             |
| FR-009 | The system shall allow students to suggest learning materials. Suggestions are reviewed before publication.                                                   | Client Review (uploads by students); ASM-006 | agreed |                                                                                                                             |
| FR-010 | The system shall allow professors to provide tasks for their courses.                                                                                         | Client Review (tasks by professors); ASM-008 | agreed |                                                                                                                             |
| FR-011 | The system shall allow students to choose between self-directed learning and course-related tasks.                                                            | Client Review (combination of both approaches) | agreed |                                                                                                                             |
| FR-012 | The system shall show students only learning content relevant to their degree programme and enrolled courses.                                                 | Client Review (degree-relevant content); ASM-002 | agreed |                                                                                                                             |
| FR-013 | The system shall allow logins only using existing DHBW credentials.                                                                                           | Client Review (DHBW login); ASM-002 | Open   | Narrowed to exclude external logins (meeting 2)                                                                             |
| FR-014 | The system shall distinguish the roles student, professor, and administration and restrict rights accordingly.                                                | Derived from FR-008, FR-010, FR-015 | agreed |                                                                                                                             |
| FR-015 | The system shall allow administration to maintain the reward catalogue (create, modify, set threshold).                                                       | ASM-003, ASM-007 | agreed | "restrict accordingly" sounds a bit spongy. Add new requirement for system to use fine grain perms model and link it here ? |
| FR-016 | The system shall protect the streak from expiring during defined internship periods.                                                                          | Client Review (streaks during internship phases); ASM-004 | agreed |                                                                                                                             |

---

## 4. Non-Functional Requirements

| ID | Category | Requirement                                                                                                    | Source / Reference | Status | Notes                                                                                                     |
|---|---|----------------------------------------------------------------------------------------------------------------|---|--------|-----------------------------------------------------------------------------------------------------------|
| NFR-001 | Data protection | All personal data and learning progress shall be stored within the DHBW infrastructure and shall not leave it. | Client Review (data protection); C-002, ASM-005 | agreed |                                                                                                           |
| NFR-002 | Data protection | The system shall restrict access to personal data to the roles required for the respective function.           | Derived from NFR-001, FR-014 | agreed |                                                                                                           |
| NFR-003 | Performance | Under normal operation, the system should load learning tasks within 2 seconds.                                | ASM-009 | agreed |                                                                                                           |
| NFR-004 | Scalability | The system shall support concurrent use by at least 100 students.                                              | ASM-009 | open   | Softened from 500; Bottleneck by infrastructure unclear. We would be satisfied with 100 concurrent users. |
| NFR-005 | Usability | The application shall be usable on common smartphone layouts (responsive layout).                              | C-001 | open   | Aligned with mobile-only mvp (See constraints)                                                            |
| NFR-006 | Usability | A new user shall be able to start the first learning task without instruction.                                 | Verifiable through a usability test in Phase 5 | agreed |                                                                                                           |
| NFR-007 | Maintainability | Points, thresholds, and streak rules shall be configurable without changing the program code.                  | ASM-007 | agreed |                                                                                                           |
| NFR-008 | Language | The user interface shall be written in German only.                                                            | Assumption, to be confirmed in KL-006 | agreed | Changed phrasing                                                                                          |
| NFR-009 | Data protection | Personal data shall be deleted or anonymized after a student is de-registered.                                 | Client Review (data protection); retention concept open in KL-004 | agreed | GDPR compliance mandates a max 30 day time-to-delete                                                      |

---

## 5. Interfaces

| Interface | Description                                                                                    | Reference | Status | Notes                                                               |
|---|------------------------------------------------------------------------------------------------|---|--------|---------------------------------------------------------------------|
| DHBW login | Single sign-on via SAML or OIDC; identity and study data from the university identity provider | ASM-002, FR-013 | agreed |                                                                     |
| Study data | Degree programme and enrolled courses per user                                                 | ASM-002, FR-012 | agreed |                                                                     |
| Moodle | Excluded by scoping.                                                                           | Clarification point KL-003 | open   | Moodle shall stay a separate platfrom with no interface to the app. |

**Data overview (rough)**
- User (role, degree programme, courses)
- Learning task (content, source, course, status approved/blocked)
- Progress (points, level, streak, last activity)
- Learning path and level
- Reward (description, point threshold, responsible person)
- Internship period (degree programme, start, end)

---

## 6. Use Cases

| UC | Actor | Brief description | Main flow | Reference | Status | Notes |
|---|---|---|---|---|---|---|
| UC-01 | Student | Complete daily learning tasks | Login → show daily tasks → solve task → feedback and points → update streak | FR-001 to FR-004 | agreed | |
| UC-02 | Student | Redeem points | Login → check point balance → select reward → confirm redemption | FR-007 | agreed | |
| UC-03 | Professor | Upload learning material | Login → select material → enter metadata (course, type) → save and submit for review | FR-008 | agreed | |
| UC-04 | Professor | Provide tasks for a course | Login → select course → select tasks from database → set mandatory or optional | FR-010 | agreed | |
| UC-05 | Student | Follow a learning path | Login → open learning path → view level progress → start next task | FR-005, FR-006 | agreed | |
| UC-06 | Administration | Maintain reward catalogue | Login → create or modify reward → set threshold | FR-015 | agreed | |
| UC-07 | Administration | Record internship period | Login → select degree programme → enter period | FR-016 | agreed | |

*Alternative flows and error cases (e.g., failed login, invalid file format, redemption with insufficient points) will be added during the Negotiation phase.*

---

## 7. Clarification Points for the Customer Team

These points are covered by assumptions but should be confirmed in the next meeting.

| ID | Question | Affected requirement | Assumption | Status | Notes                                                                       |
|---|---|---|---|--------|-----------------------------------------------------------------------------|
| KL-001 | Is the secretariat the contact point for rewards, and is there a budget? | FR-007, FR-015 | ASM-003 | open   | Rewards have been scoped as non material (in app) in meeting 2.             |
| KL-002 | Does the customer team confirm the load assumption of approx. 5,000 students per campus? | NFR-004, NFR-006 | ASM-009 | agreed | Yes.                                                                        |
| KL-003 | Should Moodle be connected in a later version? | Interfaces | Not in MVP | open   | no.                                                                         |
| KL-004 | How long are learning records stored after de-registration? | NFR-009 | Deletion or anonymization | open   | Deletion shall occur within 14 days and not after 30 days (GDPR compliance) |
| KL-005 | Should professors see individual progress or only aggregated data? | NFR-002, FR-014 | Aggregated data only | agreed | Aggregated data only.                                                       |
| KL-006 | Is English desired in addition to German? | NFR-008 | German only | open   | The mvp shall only include a german language pack.                          |
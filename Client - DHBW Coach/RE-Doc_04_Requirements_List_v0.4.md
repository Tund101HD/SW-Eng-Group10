# DHBW Coach – Requirements List v0.4

| | |
|---|---|
| Version | 0.4 – 30.11.2026 – reviewed by the customer (Team DHBWLingo). Decisions on the TBD list, open items in §5.1 |
| RE phase | Elaboration → Specification (Section IV F40, F45) |
| Input | Candidate requirements C-01 … C-64 (RE-Doc 02), conflicts K-xx and open questions Q-xx (RE-Doc 03) |
| Status of all requirements | `proposed`. Not yet negotiated or validated with Team DHBWLingo. |

## Revision History

| Name | Date | Reason For Changes | Changes | Version |
|---|---|---|---|---|
| TeamDHBP (Development) | 27.11.2026 | Revised all requirements | All requirements revised | 0.3 |
| DHBWLingo (Customer) | 30.11.2026 | Customer review of the TBD list. Requirements themselves left unchanged; the RE team updates them after agreement. | TBD-01 to TBD-08 answered (§5), TBD-09 scoring rule added (§5), open items and contradictions listed in §5.1 | 0.4 |

## 0. Conventions

- **Abstraction level:** software requirements (Section IV F17). Each feature starts with a short description of the user goal (user level).
- **Order:** same as the SRS. §1 = SRS ch. 3.1 (user interfaces), §2 = SRS ch. 4 (system features 4.1–4.11), §3 = SRS ch. 2.5, 5 and 6 (constraints and non-functional requirements).
- **ID scheme:** `SW-<AREA>-<nnn>`. Areas: UI, AUTH, CRS, PATH, TASK, CONT, STAT, COM, FOR, PTS, LDB, NOT, ADM (functional) and PERF, SEC, USA, REL, PORT, MAIN, CON (non-functional / constraints).
- **Wording:** one "shall" per requirement (criterion *Singular*). No technology is prescribed unless the customer imposed it as a constraint (Section IV F13). The learning path generation is therefore specified as a system function, not as "AI" (see TBD-07).
- **Priority:** **H** = essential for the MVP · **M** = part of the MVP, can be simplified · **L** = desirable / later.
- **Source** (backward traceability): candidate ID from RE-Doc 02. `RE` = derived by the RE team during elaboration and still to be confirmed by the customer.
- **TBD-nn** = value or decision still open (see §5), numbered in order of first appearance. A requirement containing a TBD is not yet *verifiable*.
- **NFR classes** per Sommerville (Section IV F14) and ISO/IEC 25010 (Section III F4–7).

---

## 1. User interfaces (SRS 3.1)

| ID | Requirement | Prio | Source | Acceptance criterion |
|---|---|---|---|---|
| SW-UI-001 | After login, the system shall display a home screen listing all courses of the student. | H | C-56 | All courses of the student are listed. |
| SW-UI-002 | The system shall open the learning path of a course when the student selects the course on the home screen. | H | C-56 | Selecting a course opens its path. |
| SW-UI-003 | The system shall provide navigation from the home screen to the points and leaderboard page. | M | C-56 | Page reachable from the home screen. |
| SW-UI-004 | The system shall provide navigation from the home screen to the account settings. | M | C-56 | Settings reachable from the home screen. |
| SW-UI-006 | The system shall provide navigation from the home screen to the message point. | M | RE | The message point can be opened from the home screen. |
| SW-UI-007 | The system shall provide a navigation button from a course to its associated course forum. | M | RE | Selecting the button opens the forum of the selected course. |
| SW-UI-008 | The system shall provide an administrator home screen with access to course and user access management functions. | H | RE | The administrator can access the course and user access management functions from the home screen. |
| SW-UI-009 | The system shall provide a lecturer home screen with access to task comments and course material management. | H | RE | The lecturer can access task comments and course material management from the home screen. |
---

## 2. Functional requirements (SRS 4 – System Features)

### F1 Authentication and roles (SRS 4.1)
*Users access DHBW Coach with their existing DHBW account. What they can do depends on their role.*

| ID | Requirement | Prio | Source | Acceptance criterion |
|---|---|---|---|---|
| SW-AUTH-001 | During Login the system shall authenticate users with their existing DHBW credentials. | H | C-01 | A user with a valid DHBW account can log in. Invalid credentials are rejected with an error message. |
| SW-AUTH-002 | The system shall not provide a self-registration function. | H | C-01 | No registration function exists in the app. |
| SW-AUTH-003 | The system shall keep a user logged in until the session expires. | M | C-02 | The user remains logged in until the configured session expiration time is reached. |
| SW-AUTH-004 | The system shall allow a user to log out of the application at any time. | M | C-02 | After logout, the login screen is shown and no user data is accessible. |
| SW-AUTH-005 | The system shall allow a logged-in user to log out. | M | RE (Q-15) | After logout, the login screen is shown and no user data is accessible. |
| SW-AUTH-006 | The system shall assign each user account one of the roles Student, Lecturer or Administrator. | H | C-03 | Every account in the system has exactly one role (assumption A-02). |
| SW-AUTH-007 | The system shall restrict the functions based on the users role | H | C-03, C-07 | For each role, functions not marked in the role matrix are not available. |

### F2 Courses and enrolment (SRS 4.2)
*Students automatically see the courses they belong to and can request missing ones.*

| ID | Requirement | Prio | Source | Acceptance criterion |
|---|---|---|---|---|
| SW-CRS-001 | The system shall assign a student to the courses recorded for the student in the DHBW course data. | H | C-06 | After first login, the student's course list matches the DHBW course data (dependency D-01). |
| SW-CRS-002 | After the first login, the system shall display the assigned courses to the student for confirmation. | M | C-08 | The confirmation view lists all assigned courses. |
| SW-CRS-003 | The system shall allow a student to request membership in a course the student is not assigned to. | M | C-09 | A request can be sent for any existing course if there was an error while assigning. |
| SW-CRS-004 | The system shall add a student to a requested course only after admin has approved the request. | M | C-09, K-09 | Without approval the student has no access to the course. After approval, access is granted. |
| SW-CRS-005 | The system shall grant a student access to course content only for courses the student is a member of. | H | C-07 | Content of other courses is neither listed nor accessible. |
| SW-CRS-006 | The system shall allow a lecturer to be assigned to more than one course. | M | C-11 | A lecturer assigned to two courses can manage both. |

### F3 Learning path (SRS 4.3)
*Each course has one structured learning path that students work through at their own pace.*

| ID | Requirement | Prio | Source | Acceptance criterion |
|---|---|---|---|---|
| SW-PATH-001 | The system shall provide exactly one learning path per course. | H | C-12 | A course cannot have a second path. |
| SW-PATH-002 | A learning path shall consist of an ordered sequence of sections. | H | C-13 | Sections are displayed in the order defined by the lecturer. |
| SW-PATH-003 | A section shall consist of an ordered sequence of path points | H | C-13 | No path point without a task can be released. |
| SW-PATH-004 | Each path point shall contain at least one task. | H | C-14 | Each released path point has at least one task. |
| SW-PATH-005 | The system shall end each section with a final test consisting of transfer tasks (details TBD-03). | M | C-14 | Each released section contains a final test as its last element. |
| SW-PATH-006 | The system shall display the learning path of a course together with the student's completion status of each path point. | H | C-13, C-56 | Completed and open path points are visually distinguishable. |
| SW-PATH-007 | The system shall allow a student to open any section of a released learning path regardless of the progress in previous sections. | M | C-24, K-10 | *Proposal pending K-10 / TBD-03.* A student without progress can open the last section. |
| SW-PATH-008 | The system shall allow a student to repeat any task of a released learning path any number of times. | H | C-21 | A completed task can be started again, with no daily or total limit. |
| SW-PATH-009 | When a change to a released learning path is released, the system shall retain each student's progress for all unchanged path points. | H | C-25 | Progress on unchanged path points is identical before and after the change. |
| SW-PATH-010 | When a change to a released learning path is released, the system shall mark changed path points that a student had already completed as "changed" for that student. | M | C-25 | The student sees the mark on exactly the changed path points. |
| SW-PATH-011 | The system shall not block a student's access to any path point because of a change to a path point the student had already completed. | H | C-25 | All path points remain accessible after a change. |

### F4 Tasks and evaluation (SRS 4.4)
*Students solve short tasks in the app and get immediate feedback.*

| ID | Requirement | Prio | Source | Acceptance criterion |
|---|---|---|---|---|
| SW-TASK-001 | The system shall support multiple-choice tasks. | H | C-16 | A multiple-choice task can be created, answered and evaluated. |
| SW-TASK-002 | The system shall support calculation tasks in which the student enters a numerical result. | H | C-16 | A numerical answer can be entered and evaluated. |
| SW-TASK-003 | The system shall support calculation tasks in which the student enters a mathematical expression using the Wolfram-alpha syntax. | M | C-16, C-17 | An expression entered according is evaluated correctly. |
| SW-TASK-004 | The system shall evaluate each submitted answer automatically against the stored correct answer. | H | C-18 | No manual grading step is required. |
| SW-TASK-005 | The system shall accept a numerical answer as correct if it deviates from the stored result by no more than 10% of the stored correct answer. | H | C-18, Q-04 | Answers within the 10% tolerance are evaluated as correct. |
| SW-TASK-006 | The system shall evaluate each answer as either correct or incorrect (no partial credit for an answer). | H | C-19, K-14 | No other evaluation result occurs. |
| SW-TASK-007 | The system shall display the evaluation result to the student after each submitted answer. | H | C-18 | The result is shown within the time defined in SW-PERF-002. |
| SW-TASK-008 | The system shall provide the student with a button to request the hint of a task at any time while working on the task. | H | C-22, RE | The hint button is available from the beginning of the task and displays the stored hint when selected. |
| SW-TASK-009 | The system shall allow a hint to reference a course document uploaded to the course, including a page number. | M | C-22 | Selecting the reference opens the document at the given page. |
| SW-TASK-010 | The system shall store a fixed maximum number of points for each task. | H | C-19 | Every released task has a maximum point value. |

### F5 Content creation and release (lecturer) (SRS 4.5)
*Lecturers upload their material. The system proposes a learning path, which the lecturer checks and releases.*

| ID | Requirement | Prio | Source | Acceptance criterion |
|---|---|---|---|---|
| SW-CONT-001 | The system shall allow a lecturer to upload course material (task sheets, lecture slides) to a course the lecturer is assigned to. | H | C-26 | An uploaded file is listed in the course material. |
| SW-CONT-002 | The system shall generate draft sections from the uploaded course material. | H | C-23, C-27 | A draft learning path containing sections is available after upload. |
| SW-CONT-003 | The system shall generate draft path points from the uploaded course material. | H | C-23, C-27 | The generated draft contains path points. |
| SW-CONT-004 | The system shall generate draft tasks from the uploaded course material. | H | C-23, C-27 | The generated draft contains tasks. |
| SW-CONT-005 | The system shall generate correct answers for draft tasks from the uploaded course material. | H | C-23, C-27 | Each generated task contains a correct answer. |
| SW-CONT-006 | The system shall generate hints for draft tasks from the uploaded course material. | H | C-23, C-27 | Each generated task contains a hint. |
| SW-CONT-007 | The system shall generate an estimated processing time for each task of a draft learning path. | M | C-28 | Each generated task has an estimated processing time (basis TBD-08). |
| SW-CONT-008 | The system shall make a learning path or a change to it visible to the students of a course only after the lecturer has released it. | H | C-29 | Students do not see draft content. After release, they do. |
| SW-CONT-009 | The system shall allow the lecturer to edit every element of a draft or released learning path (section, path point, task, correct answer, hint, estimated time). | H | C-29, C-30 | Each element type can be changed and saved. |
| SW-CONT-010 | The system shall allow the lecturer to create path points manually. | H | C-30, C-34 | A path point can be created without generated content. |
| SW-CONT-011 | The system shall allow the lecturer to delete path points manually. | H | C-30, C-34 | A path point can be deleted. |
| SW-CONT-012 | The system shall allow the lecturer to create tasks manually. | H | C-30, C-34 | A task can be created without generated content. |
| SW-CONT-013 | The system shall allow the lecturer to delete tasks manually. | H | C-30, C-34 | A task can be deleted. |
| SW-CONT-014 | The system shall allow the lecturer to attach PDF files to a path point. | M | C-30 | An attached PDF can be opened by students from the path point. |
| SW-CONT-015 | The system shall generate proposed changes to a released learning path from additional course material uploaded by the lecturer. | M | C-31 | After the additional upload, the lecturer receives a change proposal in draft state. |
| SW-CONT-016 | The system shall allow the lecturer to schedule the release of a section for a specified date. | L | C-33 | *Open Q-08.* The section becomes visible on the specified date. |
| SW-CONT-017 | The system shall allow the lecturer to review the students submissions. | M | C-36 | The lecturer can see the submissions of all students for each task. |

### F6 Statistics (SRS 4.6)

| ID | Requirement | Prio | Source | Acceptance criterion |
|---|---|---|---|---|
| SW-STAT-001 | The system shall display to a student, per course, the number of correctly answered tasks. | M | C-34 | The number matches the student's stored correctly answered attempts. |
| SW-STAT-002 | The system shall display to a student, per course, the number of incorrectly answered tasks. | M | C-34 | The number matches the student's stored incorrectly answered attempts. |
| SW-STAT-003 | The system shall display to a student, per course, the average number of attempts per completed task. | M | C-34 | The value matches the stored attempts. |
| SW-STAT-004 | The system shall display to the lecturer, for each task of the course, the share of incorrect answers. | H | C-35 | The value matches all stored attempts for the task. |
| SW-STAT-005 | The system shall display to the lecturer, for each task of the course, the average processing time. | H | C-35 | The value matches all stored attempts for the task. |
### F7 Task comments (SRS 4.7)

| ID | Requirement | Prio | Source | Acceptance criterion |
|---|---|---|---|---|
| SW-COM-001 | The system shall allow a student to add a comment to a task. | M | C-37 | The comment is saved and assigned to the task. |
| SW-COM-002 | The system shall display a task comment to its author. | M | C-37, C-38 | The author can see the comment. |
| SW-COM-003 | The system shall display a task comment to the lecturers of the course. | M | C-37, C-38 | The lecturers of the course can see the comment. |
| SW-COM-004 | The system shall prevent other students from seeing a task comment. | M | C-37, C-38 | Other students cannot see the comment. |
| SW-COM-005 | The system shall show the lecturer no author information for each task comment. | M | C-37, K-08 | The lecturer can't see the author's name. |
| SW-COM-006 | The system shall allow the author of a task comment to delete it. | M | C-39 | The comment is no longer displayed after deletion. |
| SW-COM-007 | The system shall allow a lecturer to delete any comment on a task of the lecturer's course. | M | C-39 | As above. |
| SW-COM-008 | When the lecturer releases a modified version of a task, the system shall delete all comments attached to that task. | L | C-39 | After release of the modified task, it has no comments. |
| SW-COM-009 | The system shall allow a lecturer to reply to a student's task comment. | M | RE | The lecturer can submit a reply to a task comment and the reply is visible to the comment author. |

### F8 Course forum (SRS 4.8)

| ID | Requirement | Prio | Source | Acceptance criterion |
|---|---|---|---|---|
| SW-FOR-001 | The system shall provide one forum per course. | M | C-45 | Each course has its own forum. |
| SW-FOR-002 | The system shall restrict access to a course forum to members of that course. | M | C-45 | Non-members cannot see the forum. |
| SW-FOR-003 | The system shall allow course members to create forum posts containing text. | M | C-45 | A text post can be created and opened by other members. |
| SW-FOR-004 | The system shall allow course members to create forum posts containing file attachments. | M | C-45 | A post with an attachment can be created and opened by other members. |
| SW-FOR-005 | The system shall display the name of the author with each forum post. | M | C-45 | Every post shows its author's name. |
| SW-FOR-006 | The system shall allow course members to comment on forum posts. | M | C-46 | A comment is displayed below the post. |
| SW-FOR-007 | The system shall allow a lecturer of the course to mark a forum post as verified. | L | C-47 | Marking is optional for the lecturer. |
| SW-FOR-008 | The system shall display the verification mark of a forum post to all course members. | L | C-47 | Verified posts are visibly marked. |

### F9 Points and leaderboard (SRS 4.9)

| ID | Requirement | Prio | Source | Acceptance criterion |
|---|---|---|---|---|
| SW-PTS-001 | The system shall award points for a task only for a student's first completion of that task. | H | C-49, C-50 | Repeating a completed task does not change the student's points. |
| SW-PTS-002 | The system shall calculate the points of a first completion based on the correctness of the first attempt according to the scoring rule. | H | C-49 | Test cases give the expected points. |
| SW-PTS-003 | The system shall calculate the points of a first completion based on the number of attempts according to the scoring rule TBD-08. | H | C-49 | Test cases derived from TBD-08 give the expected points. |
| SW-PTS-004 | The system shall calculate the points of a first completion based on the processing time relative to the estimated processing time according to the scoring rule TBD-08. | H | C-49 | Test cases derived from TBD-08 give the expected points. |
| SW-PTS-005 | The system shall display to a student the student's total points per course. | M | C-56 | The total equals the sum of awarded points. |
| SW-LDB-001 | The system shall provide one leaderboard per course that ranks participating students by their total points in the course. | M | C-51 | The ranking order matches the point totals. |
| SW-LDB-002 | The system shall display the leaderboard of a course only to members of that course. | M | C-51, RE | Non-members cannot see it. |
| SW-LDB-003 | The system shall display the real name of each participating student on the leaderboard. | M | C-52 | Names correspond to the DHBW account names. |
| SW-LDB-004 | The system shall include a student in a leaderboard only if the student has activated leaderboard participation. | H | C-52 | *Opt-in proposal (assumption A-03).* Non-participants do not appear and do not occupy a rank. |
| SW-LDB-005 | The system shall allow a student to activate leaderboard participation in the settings at any time. | H | C-52 | The leaderboard reflects the activation at its next display. |
| SW-LDB-006 | The system shall allow a student to deactivate leaderboard participation in the settings. | H | C-52 | The leaderboard reflects the deactivation at its next display. |
| SW-LDB-007 | The system shall award points to students who do not participate in the leaderboard in the same way as to participants. | M | C-52 | Points are identical for the same performance. |
| SW-LDB-008 | The system shall allow lecturers to view the leaderboard of courses they are assigned to. | M | RE | A lecturer can access and view the leaderboard of each assigned course. |

### F10 Notifications (SRS 4.10)

| ID | Requirement | Prio | Source | Acceptance criterion |
|---|---|---|---|---|
| SW-NOT-001 | When a change to a course's learning path is released, the system shall send a push notification to all members of the course. | M | C-32 | All members receive the notification. |
| SW-NOT-002 | The system shall send reminder push notifications to practise with the frequency once a day. | M | C-54 | Reminders arrive according to TBD-10. |
| SW-NOT-003 | The system shall list all notifications of a user in an in-app notification view. | M | C-54 | Every sent notification appears in the view. |
| SW-NOT-004 | The System shall allow the user to activate any type of notification | L | C-55 | A selected type is delivered. |
| SW-NOT-005 | The System shall allow the user to deactivate any type of notification | L | C-55 | A deselected type is no longer delivered. |

### F11 Administration (SRS 4.11)

| ID | Requirement | Prio | Source | Acceptance criterion |
|---|---|---|---|---|
| SW-ADM-001 | The system shall allow an administrator to create courses. | H | C-05, C-10 | Who creates courses: Q-06. |
| SW-ADM-002 | The system shall allow an administrator to edit courses. | H | C-05, C-10 | Who creates courses: Q-06. |
| SW-ADM-003 | The system shall allow an administrator to delete courses. | H | C-05, C-10 | Who creates courses: Q-06. |
| SW-ADM-004 | The system shall allow an administrator to assign lecturers to a course. | H | C-05, C-11 | An assigned lecturer can manage the course. |
| SW-ADM-005 | The system shall allow an administrator to change the role of a user account. | H | C-04 | The new role's permissions apply at the user's next login. |
| SW-ADM-006 | The system shall allow an administrator to deactivate a user account. | H | C-05 | A deactivated user cannot log in (consequences for data: Q-12). |
| SW-ADM-007 | The system shall allow an administrator to delete a user account. | H | C-05 | A deleted user cannot log in (consequences for data: Q-12). |
| SW-ADM-008 | The system shall allow an administrator to create a new user account with a specified role. | H | C-05 | The new user can log in with the assigned role. |
| SW-ADM-009 | The system shall allow an administrator to view the learning paths and course content of all courses. | H | RE | The administrator can access the learning paths and course content of every course. |
| SW-ADM-010 | The system shall allow an administrator to edit all learning paths and course content. | H | RE | The administrator can modify and save learning paths and course content of every course. |

---

## 3. Non-functional requirements and constraints

### 3.1 Performance (SRS 5.1)

| ID | Requirement | Class | Prio | Source | Acceptance criterion |
|---|---|---|---|---|---|
| SW-PERF-001 | The system shall display the learning path of a course within TBD-11 after the student selects the course. | Product › Efficiency › Performance | M | C-63 | Measured under the load TBD-11. |
| SW-PERF-002 | The system shall display the evaluation result of an answer within TBD-11 after submission. | Product › Efficiency › Performance | M | C-63 | As above. |

### 3.2 Security (SRS 5.3)

| ID | Requirement | Class | Prio | Source | Acceptance criterion |
|---|---|---|---|---|---|
| SW-SEC-001 | The system shall present statistics to lecturers only in aggregated form that does not identify individual students. | Product › Security | H | C-36 | No lecturer view shows per-student results. |

### 3.3 Software quality attributes (SRS 5.4)

| ID | Requirement | Class | Prio | Source | Acceptance criterion |
|---|---|---|---|---|---|
| SW-REL-001 | If the connection to the server is lost, the system shall inform the user. | Product › Dependability | M | C-60, C-61 | Simulated offline state: message shown. |
| SW-REL-002 | If the connection to the server is lost, the system shall block the input of answers until the connection is restored. | Product › Dependability | M | C-60, C-61 | Simulated offline state: input blocked. |
| SW-REL-003 | It shall be possible to add a client for further platforms (web, desktop) without changing the server-side functions. | Product › Portability | L | C-59 | Assessed in the architecture review (Part II). |
| SW-MAIN-001 | An administrator shall be able to add new courses without changes to the software. | Product › Maintainability | H | C-10 | A new course is created via the admin functions only. |

### 3.4 Design and implementation constraints (SRS 2.5)

| ID | Requirement | Class | Prio | Source | Acceptance criterion |
|---|---|---|---|---|---|
| SW-PORT-001 | The first release shall run on iOS smartphones. | Organizational / Constraint | H | C-58 | Installable and usable on iOS smartphones. |
| SW-PORT-002 | The first release shall run on Android smartphones. | Organizational / Constraint | H | C-58 | Installable and usable on Android smartphones. |

### 3.5 Other requirements (SRS 6)

| ID | Requirement | Class | Prio | Source | Acceptance criterion |
|---|---|---|---|---|---|
| SW-CON-001 | The app shall not provide offline functionality. | Constraint | H | C-60 | Without a connection, only the message from SW-REL-001 is shown. |
| SW-CON-002 | The app shall be operable in the in german and english . | Product › Usability | M | Q-14 | – |

---

## 4. Supporting information


### 4.21 Role matrix (supports SW-AUTH-006, SRS 5.5 Business Rules)
| Function | Student | Lecturer | Admin |
|---|:-:|:-:|:-:|
| Work on learning path, solve tasks | ✓ | | |
| Request course membership | ✓ | | |
| Post / comment in course forum | ✓ | ✓ | |
| Comment on task | ✓ | | |
| View / delete task comments of own course | own | ✓ | |
| Upload material, edit and release learning path | | ✓ | |
| View task statistics | own | ✓ | |
| Verify forum post | | ✓ | |
| Approve course request | |  | ✓ |
| Manage courses, roles, accounts | | | ✓ |
| Leaderboard participation | ✓ | | |
| View / edit all course content | | | ✓ |
| Reply to task comments | | ✓ | |
| View leaderboard | ✓ | ✓ | |
| Manage courses, roles, accounts | | | ✓ |


### 4.4 Assumptions and dependencies (SRS 2.7)
| ID | Assumption / dependency |
|---|---|
| D-01 | The DHBW provides access to its central login. |
| D-02 | The DHBW provides access to the course membership data.
| A-01 | All users have a DHBW account (students, lecturers, administrators). |
| A-02 | Each user has exactly one role. |
| A-03 | Privacy by default (RE-team proposal): leaderboard participation is opt-in. To be confirmed. |
| A-04 | Every course has at least one assigned lecturer. |

---

## 5. TBD list (SRS Appendix C)
| ID | Open value / decision | Used in | Related | Notes                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
|---|---|---|---|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| TBD-01 | Final test details, locking of sections (student can open every excercise)| SW-PATH-004, SW-PATH-006 | K-10, Q-03 | **Customer v0.4:**  Exercises are repeatable indefinetly and can be accessed out of order, locking is settled by this (matches SW-PATH-007, SW-PATH-008). "Used in" should be SW-PATH-005, SW-PATH-007 (both still reference "TBD-03").                                                                                                                                                                                                                                          |
| TBD-02 | Input syntax for expressions (Wolfram-Alpha-like?) (Wolfram-Alpha-like)| SW-TASK-003 | Q-04 | **Customer v0.4:** Yes.                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| TBD-03 | Tolerance for numerical answers (10%) | SW-TASK-005 | Q-04 | **Customer v0.4:** please change SW-TASK-005 from 10 % to 1 %. Please also define the case where the correct result is 0 (1 % of 0 = 0).                                                                                                                                                                                                                                                                                                                                         |
| TBD-04 | Leaderboard period (semester / all time) (as long as the course is ongoing)| SW-LDB-001 | Q-17 | **Customer v0.4:** per course run. The leaderboard starts with the course and ends when the course ends (replaces the earlier "this semester"). SW-LDB-001 might need to be revisted.                                                                                                                                                                                                                                                                                            |
| TBD-05 | Reminder frequency and notification types (5 per day)| SW-NOT-002 | Q-09 | **Customer v0.4:** once a day, as already in SW-NOT-002 (the "5 per day" here is contradicotry?). SW-NOT-002 still references "TBD-10". Notification types for SW-NOT-004/005 are not defined anywhere, proposal: Daily reminder, new course, upcoming deadline, response to forum post.                                                                                                                                                                                         |
| TBD-06 | Response times (max 10 seconds) | SW-PERF-001, SW-PERF-002 | Q-01 | **Customer v0.4:** max 2 seconds for both. SW-PERF-001/002 still reference "TBD-11", which also covers the load: load still to be agreed (proposal: 100 concurrent users).                                                                                                                                                                                                                                                                                                       |
| TBD-07 | App language(s) (german, english) | SW-CON-002 | Q-14 | **Customer v0.4:** the MVP is German only as established in v0.2. Please change SW-CON-002.                                                                                                                                                                                                                                                                                                                                                                                      |
| TBD-08 | When students see the full solution of a task (after 5 attempts) | – | C-23, new | **Customer v0.4:** agreed, after 5 attempts. No requirement exists yet ("Used in: –"); probably best fits F4.                                                                                                                                                                                                                                                                                                                                                                    |
| TBD-09 | Scoring rule (new, customer v0.4) | SW-PTS-002, SW-PTS-003, SW-PTS-004, SW-TASK-010 | C-49 | **Customer proposal:** points depend on processing time relative to the estimated time T (SW-CONT-007): time ≤ T → 3 points, T < time < 2T → 2 points, time ≥ 2T → 1 point; +1 point if the first attempt is correct. Example T = 2:30: 2:30 → 3, 4:00 → 2, 5:00+ → 1. Max. 4 points per task. The number of attempts (SW-PTS-003) is not part of the rule. After 5 failed attempts (answer revealed, TBD-08) receive 0 points. These requirements currently reference "TBD-08". |

### 5.1 Open items from the customer review (v0.4)

Points for the RE team to check and agree with us. The requirements above were left unchanged.

| No. | Location | Open item                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|---|---|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1 | Whole document | The TBD list doesn't match some "using" links, requirements still use what seems to be old numbers. Please align. The document also still references open questions from RE-Doc 03 that are not part of this document: Q-06 (SW-ADM-001 to 003), Q-08 (SW-CONT-016), Q-12 (SW-ADM-006/007) and Q-15 (source of SW-AUTH-005). Please remove these references or replace them with the question itself. The questions from 0.2 have been added below (§5.2), please confirm they are still up-to-date.                                                                          |
| 2 | SW-SEC-001, SW-CONT-017, SW-LDB-008, role matrix §4.21 | **Lecturer view (customer decision):** lecturers can see the leaderboard, but not per-student data such as how long a specific student took or how many errors they made. SW-CONT-017 ("submissions of all students for each task") contradicts this; SW-SEC-001 should cover it.                                                                                                                                                                                                                                                                                             |
| 3 | SW-CONT-007 | Basis for the estimated processing time is not defined (needed for TBD-09). In meeting 2 it was planned to use AI for this. Confirm?                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| 4 | SW-ADM-001 to 003, SW-CONT-016, SW-ADM-006/007 | The acceptance criteria of these requirements contain a reference to an open question instead of a criterion ("Who creates courses: Q-06", "Open Q-08", "consequences for data: Q-12"). These questions are not part of this document (see item 1). Please replace the references with verifiable acceptance criteria. If a question is still open, add it to the TBD list (§5), or map it to one of the v0.2 questions in §5.2. For Q-12 (data after deactivation/deletion) our answer to KL-004 in §5.2 applies: deletion within 14 days and not later than 30 days (GDPR). |
| 5 | SW-ADM-008 vs. SW-AUTH-001/002, A-01 | An administrator creates accounts, but login is only via DHBW credentials. How does an admin-created account log in? Proposal: An Admin can bypass the DHBW only rule or they create one with only DHBW credentials. The latter seems favorable, confirm?                                                                                                                                                                                                                                                                                                                      |
| 6 | SW-AUTH-004, SW-AUTH-005 | Duplicate requirements.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| 7 | SW-PATH-003 / SW-PATH-004 | The acceptance criterion of SW-PATH-003 belongs to SW-PATH-004.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| 8 | §4.21 role matrix | Row "Manage courses, roles, accounts" appears twice.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |

### 5.2 Clarification points from v0.2

Questions from the previous SRS version (v0.2) with the customer answers given there. The requirement IDs refer to v0.2 and also include the previous answers.

| ID | Question | Affected requirement (v0.2) | Assumption | Customer answer (v0.2) |
|---|---|---|---|---|
| KL-001 | Is the secretariat the contact point for rewards, and is there a budget? | FR-007, FR-015 | ASM-003 | Rewards have been scoped as non material (in app) in meeting 2. |
| KL-002 | Does the customer team confirm the load assumption of approx. 5,000 students per campus? | NFR-004, NFR-006 | ASM-009 | Yes. |
| KL-003 | Should Moodle be connected in a later version? | Interfaces | Not in MVP | No. |
| KL-004 | How long are learning records stored after de-registration? | NFR-009 | Deletion or anonymization | Deletion shall occur within 14 days and not after 30 days (GDPR compliance). |
| KL-005 | Should professors see individual progress or only aggregated data? | NFR-002, FR-014 | Aggregated data only | Aggregated data only. |
| KL-006 | Is English desired in addition to German? | NFR-008 | German only | The MVP shall only include a German language pack. |

## 6. Self-check against the quality criteria (Section IV F21–26)
- **Necessary:** every requirement traces back to a customer statement (C-xx). Those marked `RE` are derived and must be confirmed.
- **Unambiguous / Verifiable:** each requirement has an acceptance criterion. Requirements containing a TBD are **not yet verifiable** and stay `proposed` until the TBD is resolved.
- **Singular:** one "shall" per requirement. Combined statements from the interview were split (e.g. C-52 → SW-LDB-003 to 006).
- **Feasible:** SW-CONT-002/003/008 (automatic generation) carry a feasibility risk for Part II (TBD-07).
- **Traceable:** unique IDs plus a source column. Forward traceability to use cases and analysis classes follows in the SRS and OOA.
- **No design decisions:** "AI", databases and frameworks are not prescribed. Exceptions are customer constraints: DHBW login (SW-AUTH-001), iOS/Android (SW-PORT-001) and push without e-mail (SW-NOT-001/004).

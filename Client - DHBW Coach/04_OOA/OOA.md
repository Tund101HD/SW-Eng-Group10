# DHBW Coach – Object-Oriented Analysis

| | |
|---|---|
| Project | DHBW Coach (own project idea of Team 10) |
| Baseline | SRS v1.1 of 01.12.2026, written by Team DHBP and accepted by us as customer |
| Method | Linguistic analysis (Section V, slides 100–121), UML use-case, class and sequence diagrams |
| Version | 1.0 draft, 06.12.2026 – to be reviewed by the whole team |

## 1 Introduction

This document contains the object-oriented analysis (OOA) of DHBW Coach. It describes the problem domain, not a software design: the classes are concepts of the domain (courses, tasks, points), not software modules, and no technology is chosen. The analysis is based only on the accepted SRS v1.1. Every element names the requirement it comes from.

The document contains the following analysis artifacts:

| # | Artifact | Section | Source files (`04_OOA/`) |
|---|---|---|---|
| 1 | Refined use-case model (4 diagrams) | 2 | `use-cases/UC-1 … UC-4 .puml/.svg` |
| 2 | Linguistic analysis, steps 1–7 | 3 | – |
| 3 | Analysis class diagram (problem domain) | 4 | `OOA.puml`, `OOA.svg` |
| 4 | List of classes and responsibilities | 5 | – |
| 5 | List of relationships | 6 | – |
| 6 | System-level sequence diagrams (3) | 7 | `sequences/SD-1 … SD-3 .puml/.svg` |
| 7 | Open points for the team review | 8 | – |

Notation: UML 2. In the class diagram, `/attr` is a derived attribute, `{id}` identifies an object, `{readOnly}` is not changed after creation and `{unique}` is unique among all objects of the class. Associations are named with the verb phrase from the SRS; `>` gives the reading direction.

## 2 Refined use-case model

The SRS v1.1 describes 26 use cases in text (sections 4.x.2) and lists them in four groups in Appendix B, but contains no use-case diagrams. We drew the four diagrams of Appendix B and refined the model as follows:

- **Generalized actor `User`.** UC-01, UC-21 and UC-22 are used by all three roles. Instead of three associations each, a general actor `User` is introduced; Student, Lecturer and Administrator inherit from it. The same generalization appears as a class in the class diagram (step 4).
- **Extend relationships with guards.** UC-06 and UC-07 extend UC-05 under the conditions stated in the SRS ("student selects the hint button", "5th incorrect answer"). No `<<include>>` was needed.
- **External systems as secondary actors.** DHBW Login (D-01), DHBW Course Data (D-02) and the Push Notification Service are outside the system boundary.
- **Shared use cases.** UC-10, UC-11 and UC-13 appear in diagram 2 (lecturer) and diagram 4 (administrator), as in Appendix B.

Each diagram stays within the lecture's guideline of 3–8 actors and 5–15 use cases.

| Actor | Type | Role |
|---|---|---|
| Student | Primary, person | Works through learning paths, solves tasks, uses forum and leaderboard |
| Lecturer | Primary, person | Provides material, reviews and releases learning paths, handles task comments |
| Administrator | Primary, person | Manages courses, lecturer assignments, user accounts and course requests |
| DHBW Login | Secondary, external system | Checks DHBW credentials (D-01) |
| DHBW Course Data | Secondary, external system | Delivers the course membership of students (D-02) |
| Push Notification Service | Secondary, external system | Delivers push notifications to iOS and Android devices |

![Use cases 1: Learning](use-cases/UC-1_Learning.svg)

![Use cases 2: Content management](use-cases/UC-2_Content-Management.svg)

![Use cases 3: Community and gamification](use-cases/UC-3_Community-Gamification.svg)

![Use cases 4: Administration](use-cases/UC-4_Administration.svg)

## 3 Linguistic analysis

The class model was derived with the seven steps of the linguistic analysis method (slide 101). The input was the text of SRS v1.1: system features (chapter 4), glossary (Appendix A) and business rules (section 5.5).

### 3.1 Step 1 – Identify objects and classes

All nouns of the SRS were collected as candidates. The table shows each candidate and the decision. Following slide 106, implementation concepts and nouns that are only properties of another class were not made classes.

**Kept as classes**

| Candidate noun (SRS) | Class | Source |
|---|---|---|
| user, user account, DHBW account | `User` | FR-AUTH-001, FR-ADM-005 … 008 |
| student, lecturer, administrator (roles) | `Student`, `Lecturer`, `Administrator` | FR-AUTH-005, glossary |
| course | `Course` | FR-CRS-001 … 008, glossary |
| cohort | `Cohort` | FR-CRS-008, D-03, glossary |
| course membership request, course request | `MembershipRequest` | FR-CRS-003/004, FR-ADM-011 |
| course material, task sheet, lecture slides, course document | `CourseMaterial` | FR-CONT-001, FR-TASK-009 |
| learning path | `LearningPath` | FR-PATH-001 |
| section | `Section` | FR-PATH-002 |
| path point | `PathPoint` | FR-PATH-003/004 |
| final test | `FinalTest` | FR-PATH-005 |
| progress, completion status of a path point | `PathPointProgress` | FR-PATH-006, FR-PATH-009/010 |
| task; multiple-choice task, calculation task (number / expression) | `Task`, `MultipleChoiceTask`, `NumericalTask`, `ExpressionTask` | FR-TASK-001 … 003 |
| hint | `Hint` | FR-TASK-008/009 |
| answer, attempt | `Answer` | FR-TASK-004, glossary "Attempt" |
| first completion | `TaskCompletion` | FR-PTS-001 … 007, glossary |
| task comment, question on a task | `TaskComment` | FR-COM-001 … 008 |
| reply | `Reply` | FR-COM-009 |
| forum | `Forum` | FR-FOR-001/002 |
| forum post | `ForumPost` | FR-FOR-003 … 005 |
| comment on a forum post | `ForumComment` | FR-FOR-006 |
| file attachment | `Attachment` | FR-FOR-004 |
| leaderboard | `Leaderboard` | FR-LDB-001 |
| notification, push notification, in-app notification | `Notification` | FR-NOT-001 … 008 |

**Not kept as classes**

| Candidate noun (SRS) | Decision | Reason |
|---|---|---|
| app, server, smartphone, iOS, Android, client | discarded | Technology and platform (NFR-PORT, NFR-CON), not a domain concept (slide 106) |
| session | discarded | Technical login mechanism (FR-AUTH-003) |
| home screen, view, button, settings page | discarded | User interface, not domain |
| DHBW login, DHBW course data, push notification service | actor | External systems outside the system boundary (section 2) |
| role, role matrix | generalization | The roles are the subclasses of `User`; the role matrix (5.5) defines functions, not data |
| points, total points, base points | attribute | `TaskCompletion./points`; the total per course is derived from the completions (step 5, Q1) |
| processing time, estimated processing time | attribute | `TaskCompletion.processingTime`, `Task.estimatedTime` |
| full solution | attribute | `Task.solution`, shown after five incorrect answers |
| correct answer, correct result, tolerance | attribute | of the task subclasses |
| course run, archived course | attribute | `Course.courseRun`, `Course.runEnd`, `Course.state = ARCHIVED` |
| draft, release, released | attribute | `LearningPath.state`, enumeration `ReleaseState` |
| generated content | attribute | `LearningPath.generated` (FR-CONT-018) |
| verification mark | attribute | `ForumPost.verified` |
| notification type (change, reminder, new course, forum response, rejection) | enumeration | `NotificationType`; values without own properties |
| statistics (share of incorrect answers, average time, counts) | derived attributes | Computed from `Answer` and `TaskCompletion`; no data of their own |
| transfer task | role | A task in a final test (association "consists of transfer") |
| formula collection | discarded | Content of a forum post, no own properties |
| Wolfram Alpha syntax | constraint | Input format of `ExpressionTask` (FR-TASK-003) |
| change proposal | state | Draft state of the learning path (FR-CONT-015), see open point 3 |

### 3.2 Step 2 – Identify associations and aggregations

Verbs and verb phrases of the SRS became named associations (slide 108). Compositions were used only where the SRS says "consists of" and the part cannot exist without the whole. The complete list with multiplicities is in section 6. Examples:

| Verb phrase in the SRS | Association |
|---|---|
| "A student … is a member of the course" (FR-CRS-001, FR-CRS-005) | Student – *is member of* – Course |
| "lecturer to be assigned to more than one course" (FR-CRS-006) | Lecturer – *is assigned to* – Course |
| "request membership in a course" (FR-CRS-003) | Student – *submits* – MembershipRequest – *for* – Course |
| "an administrator approves or rejects" (FR-CRS-004, FR-ADM-011) | Administrator – *decides on* – MembershipRequest |
| "A learning path shall consist of … sections" (FR-PATH-002) | LearningPath ◆– *consists of* – Section |
| "end each section with a final test" (FR-PATH-005) | Section ◆– *ends with* – FinalTest |
| "generate draft … from the uploaded course material" (FR-CONT-002 … 007) | LearningPath ‑‑> *generated from* ‑‑> CourseMaterial |
| "released only after a lecturer … has reviewed it" (FR-CONT-018) | Lecturer – *reviews* – LearningPath |
| "a hint [may] reference a course document" (FR-TASK-009) | Hint – *references* – CourseMaterial |
| "mark a forum post as verified" (FR-FOR-007) | Lecturer – *verifies* – ForumPost |
| "ranks participating students" (FR-LDB-001, FR-LDB-004) | Leaderboard – *ranks participating* – Student |

### 3.3 Step 3 – Identify attributes

Attributes come from nouns with a possessive phrase ("processing time *of a first completion*", "estimated time *of a task*") and from adjectives ("*verified* post", "*archived* course"). Rules applied (slide 113):

- **Something with its own properties is a class, not an attribute.** For example, `Hint` has a text and an optional page reference, so it is a class and not a string attribute of `Task`.
- **Link attributes go into an association class.** The points, processing time and number of attempts belong neither to the student nor to the task alone, but to the link "student has completed task". They form the association class `TaskCompletion`. In the same way, the completion status and the "changed" mark of a path point belong to one student and one path point (FR-PATH-010), so they form `PathPointProgress`.
- **Derived attributes** (`/`) are kept where the SRS asks for a displayed value that can be computed: `/points` (FR-PTS-002/004/006), `Task./shareIncorrect` (FR-STAT-004), `Task./averageProcessingTime` (FR-STAT-005) and `PathPointProgress./completed` (FR-PATH-006).
- **Identifiers.** Each class whose objects are referenced on their own has an `{id}` attribute. `{readOnly}` marks values that never change after creation (for example `maxPoints = 4`, FR-TASK-010), and `{unique}` marks values that are unique among all objects of the class (the DHBW account, the matriculation number).

The attributes of each class are listed in section 5.

### 3.4 Step 4 – Simplify classes using inheritance

- **`User` ← `Student`, `Lecturer`, `Administrator`.** All roles share the DHBW account, the deactivation (FR-ADM-006), the notification settings (FR-NOT-004/005), forum posts and notifications. Each account has exactly one role (A-02), so the generalization is complete and disjoint and `User` is abstract.
- **`Task` ← `MultipleChoiceTask`, `NumericalTask`, `ExpressionTask`.** All tasks share the question, solution, hint, estimated time and points. Only the stored correct answer and its evaluation differ (FR-TASK-001 … 003, FR-TASK-005, FR-TASK-012).

### 3.5 Step 5 – Verify access paths for likely queries

For the questions that the use cases have to answer, we checked that a connected path through the model exists (slide 117):

| # | Query (requirement) | Access path | Result |
|---|---|---|---|
| Q1 | Total points of student S in course C (FR-PTS-005) | Student → *has completed* → TaskCompletion (/points) → Task → PathPoint or FinalTest → Section → LearningPath → Course | ✓ |
| Q2 | Ranking of course C (FR-LDB-001, FR-LDB-004) | Course → Leaderboard → *ranks participating* → Student (leaderboardParticipation) → Q1, restricted to `completedAt` within the course run | ✓ |
| Q3 | Share of incorrect answers of task T (FR-STAT-004) | Task ← *answers* ← Answer (correct) → `/shareIncorrect`; no student is needed (NFR-SEC-001) | ✓ |
| Q4 | Average attempts per completed task of S (FR-STAT-003) | Student → TaskCompletion (attempts) | ✓ |
| Q5 | Which completed path points of S are marked "changed"? (FR-PATH-010) | Student → *works through* → PathPointProgress (changed) | ✓ |
| Q6 | Who receives the change notification of course C? (FR-NOT-001) | Course ← *is member of* ← Student; Course ← *is assigned to* ← Lecturer; filter by `User.activeNotificationTypes` | ✓ |
| Q7 | Who receives the rejection notification? (FR-NOT-008) | MembershipRequest ← *submits* ← Student → *receives* → Notification (REQUEST_REJECTED) | ✓ |
| Q8 | Which document and page does the hint of task T open? (FR-TASK-009) | Task → *offers* → Hint (pageNumber) → *references* → CourseMaterial | ✓ |
| Q9 | May the draft of course C be released? (FR-CONT-018, FR-PATH-004/005) | Course → LearningPath (generated, state) ← *reviews* ← Lecturer → *is assigned to* → Course; LearningPath → Section → PathPoint → Task, Section → FinalTest | ✓ |
| Q10 | Which comments are deleted when a modified task is released? (FR-COM-008) | Task (version) ← *is about* ← TaskComment → *is answered by* → Reply | ✓ |
| Q11 | Which courses are deleted at the end of the cohort's studies? (FR-CRS-008) | Cohort (endOfStudies) ← *belongs to* ← Course | ✓ |
| Q12 | Who verified forum post P? (FR-FOR-007/008) | ForumPost ← *verifies* ← Lecturer | ✓ |

All queries can be answered. Q2 and Q3 showed that the attempt data (`Answer`) must be stored separately from the first completion (`TaskCompletion`). Otherwise the share of incorrect answers could not be computed for repeated attempts.

### 3.6 Step 6 – Iterate and refine the model

The class model went through four iterations:

| Iteration | Change | Reason |
|---|---|---|
| 0 | Team draft in draw.io | First version of the domain model |
| 1 | Rewritten in the lecture's OOA form | The draft was a design-level class diagram with lists and pointers as attribute types, duplicated associations, a wrong aggregation direction and conflicting multiplicities. It was redrawn from the SRS nouns and verbs with named associations, multiplicities at both ends and a legend. |
| 2 | Identifiers and attributes from the SRS | Each attribute is backed by a requirement; `{id}`, `{readOnly}`, `{unique}` added |
| 3 | Aligned with SRS v1.1 | `Lecturer` *reviews* `LearningPath` and `generated` (FR-CONT-018); `Cohort`, `CourseState`, `runEnd` (FR-CRS-007/008); `REQUEST_REJECTED` and *decides on* (FR-NOT-008, FR-ADM-011); `PathPointProgress` (FR-PATH-010); lecturer statistics as derived attributes (FR-STAT-004/005) |
| 4 | Multiplicity Administrator – Course changed from `1` to `*` | SRS: every administrator can manage every course (FR-ADM-001 … 003, FR-ADM-009/010); there is no single responsible administrator. |

The signs of slide 119 were checked:

- **Unnecessary classes** (no attributes or associations of their own). `Lecturer` and `Administrator` have no attributes, but they have their own associations (*reviews*, *verifies*, *decides on*), so they stay. `Forum` and `Leaderboard` have only an identifier, but they are named objects in the SRS and have their own associations.
- **Redundant associations.** Statistics and total points are derived values, not separate associations (Q1, Q3).
- **Missing associations.** None were found in step 5.

### 3.7 Step 7 – Group classes into modules

To make the 28 classes easier to read, they are grouped into functional areas. These groups follow the system features of the SRS. They are not software components; the architecture is decided in Part II.

| Module | Classes | SRS feature |
|---|---|---|
| Users and courses | User, Student, Lecturer, Administrator, Course, Cohort, MembershipRequest | 4.1, 4.2, 4.11 |
| Content creation | CourseMaterial | 4.5 |
| Learning path | LearningPath, Section, PathPoint, FinalTest, PathPointProgress | 4.3 |
| Tasks and evaluation | Task, MultipleChoiceTask, NumericalTask, ExpressionTask, Hint, Answer, TaskCompletion | 4.4, 4.6, 4.9 |
| Task comments | TaskComment, Reply | 4.7 |
| Course forum | Forum, ForumPost, ForumComment, Attachment | 4.8 |
| Points and leaderboard | Leaderboard | 4.9 |
| Notifications | Notification | 4.10 |

## 4 Analysis class diagram

![Analysis class diagram](OOA.svg)

## 5 List of classes and responsibilities

The responsibilities say what each object knows and what it is responsible for in the domain. Operations are not modelled yet; they are part of the design in Part II.

| Class | Responsibility (knows / is responsible for) | Attributes | Requirements |
|---|---|---|---|
| User *(abstract)* | Knows the person's DHBW account, name, whether the account is deactivated, and which notification types are switched on | userId {id}, name, dhbwAccount {unique}, deactivated, activeNotificationTypes [0..4] | FR-AUTH-001 … 006, FR-ADM-005 … 008, FR-NOT-004/005 |
| Student | Knows the matriculation number, whether the course list was confirmed, and whether the student takes part in the leaderboard | matriculationNumber {unique, readOnly}, coursesConfirmed, leaderboardParticipation | FR-CRS-002, FR-LDB-004 … 006, A-03 |
| Lecturer | Role that uploads material, reviews learning paths, answers task comments and verifies forum posts | – | FR-CONT-001, FR-CONT-018, FR-COM-009, FR-FOR-007 |
| Administrator | Role that manages courses, accounts and lecturer assignments and decides on membership requests | – | FR-ADM-001 … 014 |
| Course | Knows its name, course run, end of the run and whether it is active or archived; groups learning path, forum, leaderboard and material | courseId {id}, name, courseRun, runEnd, state | FR-CRS-001 … 008, FR-ADM-001 … 003 |
| Cohort | Knows the end of studies after which all its courses are deleted | cohortId {id}, name, endOfStudies | FR-CRS-008, D-03 |
| MembershipRequest | Knows which student asked for which course, when, and the decision | requestId {id}, requestedAt, state, decidedAt [0..1] | FR-CRS-003/004, FR-ADM-011, FR-NOT-008 |
| CourseMaterial | Knows an uploaded file of a course and its type; source for generation, hints and PDF attachments | materialId {id}, fileName, type, uploadedAt | FR-CONT-001 … 007, FR-CONT-014/015, FR-TASK-009 |
| LearningPath | Knows the ordered sections of a course, whether it is a draft or released, and whether it contains generated content | learningPathId {id}, state, generated, releasedAt [0..1] | FR-PATH-001/002, FR-CONT-008, FR-CONT-018 |
| Section | Knows its title, its position in the path and an optional scheduled release date | sectionId {id}, title, position, scheduledRelease [0..1] | FR-PATH-002/003, FR-PATH-007, FR-CONT-016 |
| PathPoint | Knows its title and position in the section; holds tasks and attached PDF files | pathPointId {id}, title, position | FR-PATH-003/004, FR-CONT-010/011, FR-CONT-014 |
| FinalTest | Last element of a section; holds the transfer tasks | finalTestId {id} | FR-PATH-005 |
| PathPointProgress *(association class)* | Knows for one student and one path point whether it is completed and whether it was changed after completion | /completed, changed | FR-PATH-006, FR-PATH-009 … 011 |
| Task *(abstract)* | Knows question, solution, estimated time, maximum points and version; provides the lecturer statistics | taskId {id}, title, question, solution, estimatedTime, maxPoints = 4 {readOnly}, version, /shareIncorrect, /averageProcessingTime | FR-TASK-004 … 011, FR-STAT-004/005, FR-COM-008 |
| MultipleChoiceTask | Knows the options and the correct option | options [2..*], correctOption | FR-TASK-001 |
| NumericalTask | Knows the correct result and the tolerance of 1 % (exactly 0 if the result is 0) | correctResult, tolerance = 1 % | FR-TASK-002, FR-TASK-005, FR-TASK-012 |
| ExpressionTask | Knows the correct expression in Wolfram Alpha syntax | correctExpression | FR-TASK-003 |
| Hint | Knows the help text and an optional page of a course document | text, pageNumber [0..1] | FR-TASK-008/009 |
| Answer | Knows one submitted attempt of a student: value, number, time and result | answerId {id}, value, attemptNumber, submittedAt, correct | FR-TASK-004, FR-TASK-006/007, FR-CONT-017, FR-STAT-001 … 004 |
| TaskCompletion *(association class)* | Knows the first completion of a task by a student: time, processing time, attempts, first answer correct, solution shown, and the resulting points | completedAt, processingTime, attempts, firstAnswerCorrect, solutionShown, /points | FR-PTS-001 … 007, FR-STAT-003 |
| TaskComment | Knows a student's question on a task; visible only to its author and (without author) to the lecturers | commentId {id}, text, createdAt | FR-COM-001 … 008 |
| Reply | Knows a lecturer's answer to a task comment | replyId {id}, text, createdAt | FR-COM-009 |
| Forum | The one forum of a course; holds its posts | forumId {id} | FR-FOR-001/002 |
| ForumPost | Knows title, text, author, time and whether it was verified by a lecturer | postId {id}, title, text, createdAt, verified | FR-FOR-003 … 008 |
| ForumComment | Knows a comment on a forum post | commentId {id}, text, createdAt | FR-FOR-006, FR-NOT-007 |
| Attachment | Knows a file attached to a forum post | attachmentId {id}, fileName | FR-FOR-004 |
| Leaderboard | Ranks the participating students of a course by points in the current course run | leaderboardId {id} | FR-LDB-001 … 008 |
| Notification | Knows type, message, sending time and whether it was read | notificationId {id}, type, message, sentAt, read | FR-NOT-001 … 008 |

**Enumerations**

| Enumeration | Values | Requirements |
|---|---|---|
| NotificationType | CHANGE_NOTIFICATION, PRACTICE_REMINDER, NEW_COURSE, FORUM_RESPONSE, REQUEST_REJECTED | FR-NOT-001 … 008; REQUEST_REJECTED cannot be switched off |
| CourseState | ACTIVE, ARCHIVED | FR-CRS-007 |
| ReleaseState | DRAFT, RELEASED | FR-CONT-008 |
| RequestState | PENDING, APPROVED, REJECTED | FR-CRS-004, FR-ADM-011 |
| MaterialType | TASK_SHEET, LECTURE_SLIDES, OTHER | FR-CONT-001 |

## 6 List of relationships

◆ = composition, ⇢ = dependency, ▷ = generalization. Multiplicities are given as *left end – right end*.

| # | Class | Relationship | Class | Multiplicity | Requirements |
|---|---|---|---|---|---|
| 1 | Student, Lecturer, Administrator | ▷ is a | User | – | FR-AUTH-005, A-02 |
| 2 | MultipleChoiceTask, NumericalTask, ExpressionTask | ▷ is a | Task | – | FR-TASK-001 … 003 |
| 3 | Student | is member of | Course | * – * | FR-CRS-001, FR-CRS-004/005 |
| 4 | Lecturer | is assigned to | Course | * – * | FR-CRS-006, FR-ADM-004 |
| 5 | Administrator | manages | Course | * – * | FR-ADM-001 … 003 |
| 6 | Student | submits | MembershipRequest | 1 – * | FR-CRS-003 |
| 7 | MembershipRequest | for | Course | * – 1 | FR-CRS-003 |
| 8 | Administrator | decides on | MembershipRequest | 0..1 – * | FR-CRS-004, FR-ADM-011 |
| 9 | Course | belongs to | Cohort | * – 1 | FR-CRS-008, D-03 |
| 10 | Student | belongs to | Cohort | * – 1 | FR-CRS-007 |
| 11 | Lecturer | uploads | CourseMaterial | 1 – * | FR-CONT-001 |
| 12 | Course | contains | CourseMaterial | 1 – * | FR-CONT-001 |
| 13 | Course | ◆ has | LearningPath | 1 – 1 | FR-PATH-001 |
| 14 | LearningPath | ◆ consists of | Section | 1 – 1..* | FR-PATH-002 |
| 15 | Section | ◆ consists of | PathPoint | 1 – 1..* | FR-PATH-003 |
| 16 | Section | ◆ ends with | FinalTest | 1 – 1 | FR-PATH-005 |
| 17 | LearningPath | ⇢ generated from | CourseMaterial | – | FR-CONT-002 … 007 |
| 18 | PathPoint | has attached PDF | CourseMaterial | * – * | FR-CONT-014 |
| 19 | Lecturer | reviews | LearningPath | 0..1 – * | FR-CONT-018 |
| 20 | Student | works through | PathPoint (+ PathPointProgress) | * – * | FR-PATH-006, FR-PATH-009 … 011 |
| 21 | PathPoint | contains | Task | 0..1 – 1..* | FR-PATH-004 |
| 22 | FinalTest | consists of transfer | Task | 0..1 – 1..* | FR-PATH-005 |
| 23 | Task | offers | Hint | 1 – 1 | FR-TASK-008 |
| 24 | Hint | references | CourseMaterial | * – 0..1 | FR-TASK-009 |
| 25 | Student | submits | Answer | 1 – * | FR-TASK-004 |
| 26 | Answer | answers | Task | * – 1 | FR-TASK-004 |
| 27 | Student | has completed | Task (+ TaskCompletion) | * – * | FR-PTS-001 … 007 |
| 28 | Student | writes | TaskComment | 1 – * | FR-COM-001 |
| 29 | TaskComment | is about | Task | * – 1 | FR-COM-001, FR-COM-008 |
| 30 | Lecturer | writes | Reply | 1 – * | FR-COM-009 |
| 31 | TaskComment | is answered by | Reply | 1 – * | FR-COM-009 |
| 32 | Course | ◆ has | Forum | 1 – 1 | FR-FOR-001 |
| 33 | Forum | contains | ForumPost | 1 – * | FR-FOR-003 |
| 34 | User | writes | ForumPost | 1 – * | FR-FOR-003, FR-FOR-005 |
| 35 | ForumPost | has | Attachment | 1 – * | FR-FOR-004 |
| 36 | ForumPost | is commented by | ForumComment | 1 – * | FR-FOR-006 |
| 37 | User | writes | ForumComment | 1 – * | FR-FOR-006 |
| 38 | Lecturer | verifies | ForumPost | 0..1 – * | FR-FOR-007/008 |
| 39 | Course | has | Leaderboard | 1 – 1 | FR-LDB-001 |
| 40 | Leaderboard | ranks participating | Student | * – * | FR-LDB-001, FR-LDB-004 |
| 41 | User | receives | Notification | 1 – * | FR-NOT-001 … 008 |

## 7 System-level sequence diagrams

The sequence diagrams show the dynamic behaviour of three central use cases. In line with the OOA level (slide 63), DHBW Coach is shown as one black box (`:DHBW Coach`); its internal structure is designed in Part II. Synchronous messages have a filled arrowhead, asynchronous messages (push notifications) an open one, and return messages are dashed. The guards are taken from the alternative flows of the use cases.

**SD-1 Solve task (UC-05 with UC-06 and UC-07).** This is the core interaction of the product. It shows the automatic evaluation (FR-TASK-004 … 006), the repetition up to the fifth incorrect answer, the hint (UC-06), the full solution (UC-07) and the point calculation for a first completion (FR-PTS-001 … 007).

![SD-1 Solve task](sequences/SD-1_Solve-Task.svg)

**SD-2 Request course membership (UC-03) and handle the request (UC-25).** Shows the interaction between two actors over a stored request and the two notification rules: the new-course push notification depends on the user's settings, while the rejection is always delivered in-app (FR-NOT-008).

![SD-2 Course request](sequences/SD-2_Course-Request.svg)

**SD-3 Upload course material (UC-09) and release the learning path (UC-10).** Shows the generation of a draft, the lecturer's review and edits (UC-11), the release check (FR-PATH-004/005, FR-CONT-018) and what happens when a released path is changed (FR-PATH-009 … 011, FR-COM-008, FR-NOT-001).

![SD-3 Upload and release](sequences/SD-3_Upload-and-Release.svg)

## 8 Open points for the team review

1. **Lecturer – Course multiplicity.** A-04 assumes that every course has at least one lecturer. The model keeps `*` because UC-24 assigns the lecturer after the course has been created. Should the end be `1..*`, with a note that this applies from the first release?
2. **Leaderboard per course run.** FR-LDB-001 asks for one leaderboard per course run. The model has one leaderboard per course and restricts the points to the current run (Q2), because a course object stands for one run (`courseRun`, `runEnd`). If a course spans several runs, `CourseRun` should become its own class.
3. **Change proposal.** FR-CONT-015 creates a change proposal while the released path stays visible to students. The model expresses this only through the draft state of the single learning path. If both versions must exist at the same time, a separate class `ChangeProposal` (or a version of `LearningPath`) is needed.
4. **Operations.** The classes have no operations yet. If the lecturer expects them in the OOA, they can be taken from the messages of the sequence diagrams (for example `submitAnswer`, `release`, `approve`).

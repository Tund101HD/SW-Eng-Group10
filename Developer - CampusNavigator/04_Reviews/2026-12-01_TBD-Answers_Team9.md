# TBD Answers

1. TBD-01: Is the live location in scope for release 1? Outdoor GPS only, or also indoors?
   > Lennart: Live location is in scope for release 1. It is available when the device can obtain a GPS position. Indoor tracking using Wi-Fi beacons is outside the project scope.

2. TBD-02: Are grades in scope?
   > Lennart: Yes. Students should be able to enter their grades manually and import and export them as CSV files.

3. TBD-03: With the induction flag, is a laboratory booking valid immediately, or does it still need approval by a laboratory manager? Who sets the flag?
   > Lennart: The assigned lab manager sets the induction flag. Once the flag is set, the user can book without individual approval. We still need to decide whether the flag applies to a specific lab or to a category such as electrical, mechanical, or 3D-printing labs.

4. TBD-04: Are accounts created by administrators, or does sign-in use the university's identity provider (SSO)?
   > Lennart: Users create their own accounts using a university email address on an approved domain. Administrators manage the list of approved domains. University SSO is outside the project scope.

5. TBD-05: What happens to an existing reservation if a lecture is scheduled in the same room later?
   > Lennart: The lecture takes priority. If it overlaps an existing reservation in the same room, the system cancels that reservation and notifies the affected user.

6. TBD-06: Which student information may lecturers and administrators see?
   > Lennart: Account information is private by default. We still need to specify which data lecturers and administrators can access in their respective roles.

7. TBD-07: How is the audience of an assignment defined (course, class, group)?
   > Lennart: Lecturers select the audience for each assignment. We still need to decide which audience types they can choose, such as a group, a course, or a year of study.

8. TBD-08: Are teaching assistants a separate user class with own rights?
   > Lennart: Teaching assistants belong to the same user group as lecturers and have the same permissions.

9. TBD-09: Which interface does the existing library system offer?
   > Lennart: We still need to identify the library interface so we can assess whether the integration is feasible.

10. TBD-10: Are the proposed performance values acceptable?
    > Lennart: The RE team proposed these performance targets. We still need to agree on them.

11. TBD-11: Can reservations and appointments be cancelled, and until when?
    > Lennart: Lab bookings require at least 12 hours' notice to cancel. Consultation appointments with lecturers require at least 24 hours' notice. We still need to agree on the deadline for seminar rooms and whether cancellation is allowed exactly at each cutoff.

12. TBD-12: Android, iOS or both for mvp?
    > Lennart: Android and iOS are both intended. Whether support for both needs to be a requirement for the current project scope is still open.

13. TBD-13: User interface language(s)?
    > Lennart: The user interface should be available in German and English.

14. TBD-14: Should users be able to book appointments with lecturers / laboratory managers in the app?
    > Lennart: Yes. Users should be able to book appointments with lecturers and laboratory managers in the app.

15. TBD-15: May anyone besides the owner, including administrators, see private timetable entries?
    > Lennart: The owner and any audiences they select can see the details of a timetable entry. Details are private by default. My proposed default for other users is to show only that the time is occupied. We still need to agree on which roles can see that indication, including administrators.

# Missing Functionality

1. Please add a requirement for the assignment deadline reminders mentioned in Section 2.2. Specify when reminders are sent and who receives them.
2. Lecturers should select the audience for each assignment (TBD-07). Please specify which audiences they can choose, such as a group, a course, or a year of study.

# Understandability

Please clarify how the distinction between mandatory and desired functionality affects the agreed scope. Should every requirement in the agreed SRS be mandatory?

Please specify which calendar data formats the system imports. Define supported subscription links and access protocols separately so it is clear which inputs the system accepts.

# Are the Requirements Realistic?

Yes. The requirements appear realistic overall.

# Use-Case Detail

For this phase, please focus the deliverable on written use cases and treat the diagram as supporting material. The two current use cases leave core workflows uncovered. Please add descriptions for the remaining core workflows and expand the steps, alternatives, and outcomes in the existing cases.

# Ambiguities and Contradictions

- **Concurrent bookings (`FR-BOOK-02/03`, `BR-03`, `NFR-PERF-03`).** Please distinguish between seminar rooms and labs. A seminar room can have only one booking at a time. Labs should allow overlapping bookings as long as enough workstations are available. The same rule should apply to requests submitted simultaneously.

- **Lab approval (`TBD-03`, `FR-BOOK-05/08`, `UC2`).** Please align the requirements and UC2 with the proposed booking flow. The assigned lab manager sets the induction flag, and users with the relevant flag can book without individual approval. The choice between a flag per lab and a flag per lab category is still open.

- **Accounts and roles (`TBD-04/08`).** Please describe self-registration using a university email address on a domain approved by administrators. University SSO is outside the project scope. Please specify how email addresses are verified and how roles are assigned. Teaching assistants should have the same permissions as lecturers. Please reflect this in the role descriptions and any accompanying diagram.

- **Lecture conflicts (`TBD-05`, `FR-BOOK-09`).** When a lecture is scheduled later and overlaps an existing reservation in the same room, the lecture takes priority. The system should cancel the reservation and notify the affected user. Please specify what the room availability view and the user's timetable show afterward.

- **Booking duration and cancellation (`BR-01`, `TBD-11`).** Please clarify whether the 24-hour limit is a maximum duration or whether a booking must start and end on the same calendar day. The proposed cancellation deadlines are at least 12 hours before a lab booking and at least 24 hours before a consultation appointment with a lecturer. We still need to agree on a deadline for seminar rooms and specify whether cancellation is allowed exactly at each cutoff.

- **Student data and private timetable entries (`TBD-06/15`, `NFR-SEC-02/03`).** Account information should be private by default. Please specify which data each role can access. The timetable should show details to the owner and any audiences they select. The proposed default for other users is to show only that the time is occupied. Please specify which roles can see that indication, including administrators, and when the entry should be hidden entirely.

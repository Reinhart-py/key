# Best Parts: Learning Management Systems (LMS)

What to reuse from each project, found by reading its code. 4 projects: 4 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Calculate grades with drop-lowest rules and weights | **instructure/canvas-lms** [`lib/grade_calculator.rb:863`](https://github.com/instructure/canvas-lms/blob/1c9f0bb8013ed69c4f2efe11fd483025469b7e6c/lib/grade_calculator.rb#L863) (upstream) | The only one read here that finds the best set to drop when assignments have different points. | For recalculating grades in background jobs, study openedx/edx-platform. |
| Build a quiz engine that can regrade old attempts | **moodle/moodle** [`public/question/engine/questionattempt.php:1434`](https://github.com/moodle/moodle/blob/a8cfae9d7aa3eab9c4771e5f667eef0f60c92b2c/public/question/engine/questionattempt.php#L1434) (upstream) | Stores every step and replays it, so a corrected question can be applied to past attempts. | For a simple timed quiz in a Frappe app, use frappe/lms. |
| Lock lessons until conditions are met | **moodle/moodle** [`public/availability/classes/tree.php:245`](https://github.com/moodle/moodle/blob/a8cfae9d7aa3eab9c4771e5f667eef0f60c92b2c/public/availability/classes/tree.php#L245) (upstream) | Nested AND, OR and NOT rules that also explain what is missing and can filter a whole class. | If the rule is only a start date inherited through a course tree, openedx/edx-platform is simpler to follow. |
| Work out visibility in a course tree with shared content | **openedx/edx-platform** [`openedx/core/lib/graph_traversals.py:116`](https://github.com/openedx/openedx-platform/blob/1ab564dec51f5453f94b4f53e10c42a5be103e70/openedx/core/lib/graph_traversals.py#L116) (upstream) | Handles items with several parents, which simple tree code gets wrong. | If each lesson has exactly one parent, a plain loop is enough. |
| Give each student their own due date in bulk | **instructure/canvas-lms** [`lib/submission_lifecycle_manager.rb:481`](https://github.com/instructure/canvas-lms/blob/1c9f0bb8013ed69c4f2efe11fd483025469b7e6c/lib/submission_lifecycle_manager.rb#L481) (upstream) | Writes only changed rows in batches and retries deadlocks. | For small classes, work out the date when it is read. |
| Book one-to-one sessions with teachers | **frappe/lms** [`lms/lms/doctype/lms_certificate_request/lms_certificate_request.py:264`](https://github.com/frappe/lms/blob/54c52a4d7387faaf1fb6e233e9de2539fa3cfbe5/lms/lms/doctype/lms_certificate_request/lms_certificate_request.py#L264) (upstream) | Rechecks the slot under a lock, so two learners cannot take the same time. | For a full public booking site, start from alextselegidis/easyappointments and add this guard. |
| Stop two customers booking the same slot | **frappe/lms** [`lms/lms/doctype/lms_certificate_request/lms_certificate_request.py:264`](https://github.com/frappe/lms/blob/54c52a4d7387faaf1fb6e233e9de2539fa3cfbe5/lms/lms/doctype/lms_certificate_request/lms_certificate_request.py#L264) (upstream) | Locks the evaluator and rechecks after inserting. Easy!Appointments has no such guard in the code read. | On PostgreSQL, prefer an exclusion constraint on staff member and time range. |

## Every project

### frappe/lms

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/frappe/lms)

Python learning app on the Frappe framework. Besides courses and quizzes it books one-to-one evaluations: it builds free slots from a weekly schedule, picks a free evaluator, and guards the booking against two people taking the same slot.

- **Booking guard against double booking**: [`lms/lms/doctype/lms_certificate_request/lms_certificate_request.py:264`](https://github.com/frappe/lms/blob/54c52a4d7387faaf1fb6e233e9de2539fa3cfbe5/lms/lms/doctype/lms_certificate_request/lms_certificate_request.py#L264) (upstream) `validate_slot_against_committed_rows`. Locks the evaluator's row first, then rechecks for an overlapping booking with a locking read after its own insert. That catches a booking saved while this request waited for the lock, which a normal check in the same transaction would miss. The one-upcoming-booking and booking-limit rules are rechecked the same way.
- **Slots grouped by the viewer's date**: [`lms/lms/evaluations/slots.py:150`](https://github.com/frappe/lms/blob/54c52a4d7387faaf1fb6e233e9de2539fa3cfbe5/lms/lms/evaluations/slots.py#L150) (upstream) `group_slots_by_display_date`. Converts first and groups afterwards, so a Monday morning slot in India appears under Sunday for a US viewer. Each slot keeps both the stored time and the shown time, plus a separate end date when it crosses midnight.
- Use it to: prevent double booking of a time slot; show booking slots in user's timezone; assign next free evaluator in turn; limit bookings per user safely under load
- Needs: Python; Frappe framework; MariaDB
- Change: AGPL: use it as a Frappe app, or follow the pattern: lock the resource row, insert, then recheck overlaps with a locking read in the same transaction.
- Watch out: The locked checks are written for MariaDB-style snapshots and gap locks; PostgreSQL rejects FOR UPDATE on a COUNT query, so there use an exclusion constraint instead. A booking must match a weekly slot exactly, and the picker looks 60 days ahead, both fixed in code. Time zones that are not valid names are shown unconverted. Turn-taking reads every past booking in the batch.

### instructure/canvas-lms

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/instructure/canvas-lms)

Rails learning platform. A calculator turns submissions into assignment group and course totals, with drop rules and weights. A separate manager works out each student's due date and creates, updates or removes submission rows in bulk.

- **Drop-lowest and drop-highest grade rules**: [`lib/grade_calculator.rb:863`](https://github.com/instructure/canvas-lms/blob/1c9f0bb8013ed69c4f2efe11fd483025469b7e6c/lib/grade_calculator.rb#L863) (upstream) `drop_assignments`. Dropping the lowest percentage is wrong when assignments have different points. This searches by bisection for the set that gives the best (or worst) total, honours never-drop items, keeps at least one submission, and has a separate path for groups worth zero points.
- **Bulk due date and submission sync**: [`lib/submission_lifecycle_manager.rb:481`](https://github.com/instructure/canvas-lms/blob/1c9f0bb8013ed69c4f2efe11fd483025469b7e6c/lib/submission_lifecycle_manager.rb#L481) (upstream) `perform_submission_upsert`. Updates only rows whose values really changed (IS DISTINCT FROM), inserts the missing ones, works in batches of 1,000, and turns deadlocks and duplicate-key errors into job retries. The caller queues one job strand per course so runs do not collide.
- Use it to: drop lowest grades calculation; weighted gradebook total; bulk recompute due dates per student; current grade versus final grade; batch upsert submissions in Postgres
- Needs: Ruby on Rails; PostgreSQL; delayed job queue
- Change: AGPL: use Canvas through its API, or write your own from the method. The drop logic only needs a list of score and points pairs, so it is easy to reimplement and test. Use decimals as Canvas does for sums.
- Watch out: Tied to Canvas sharding, feature flags and its delayed-job system; the retries do nothing without a queue that honours RetriableError. The upsert is assembled as a SQL string, so every value must be quoted before it gets there. The bisection stops early when floats cannot get closer. The browser has a second copy of the grade logic in ui/shared/grading that must stay in step.

### moodle/moodle

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/moodle/moodle)

PHP learning platform. Course items carry a JSON tree of access conditions that is checked per user or turned into SQL for a whole class. Each quiz answer is stored as a list of steps, so an attempt can be replayed when a question changes.

- **Access rule tree (AND, OR, NOT AND, NOT OR)**: [`public/availability/classes/tree.php:245`](https://github.com/moodle/moodle/blob/a8cfae9d7aa3eab9c4771e5f667eef0f60c92b2c/public/availability/classes/tree.php#L245) (upstream) `check_available`. Passes negation down to the children, keeps checking an AND group after the first failure so every unmet condition can be shown, and has a show-or-hide flag per condition. The same tree can filter a user list or build one INTERSECT/UNION query instead of testing users one by one.
- **Quiz attempt that can be regraded**: [`public/question/engine/questionattempt.php:1434`](https://github.com/moodle/moodle/blob/a8cfae9d7aa3eab9c4771e5f667eef0f60c92b2c/public/question/engine/questionattempt.php#L1434) (upstream) `regrade`. Rebuilds an attempt by replaying every saved step with its original time, user and step ID through the current question and marking behaviour. Keeps autosaved answers separate from submitted ones and carries the random variant over.
- Use it to: quiz engine with regrading; conditional access rules AND OR NOT; unlock lesson after conditions are met; replay quiz attempt after fixing a question; adaptive quiz with penalties
- Needs: PHP; Moodle core; SQL database
- Change: GPL: run Moodle and extend it with plugins, or design your own version from these ideas. For access rules, write a small tree of conditions behind one interface. For quizzes, store steps rather than only the final mark.
- Watch out: Both classes depend on Moodle globals, the plugin manager and its database layer. When the tree is loaded in lax mode, a condition whose plugin is missing or disabled is dropped silently, so the restriction disappears instead of blocking access. The code comment itself says filtering user lists is likely to be fairly slow.

### openedx/edx-platform

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/openedx/openedx-platform)

Django monolith behind Open edX (now named openedx-platform). Courses are stored as a graph of blocks; transformers walk it to work out what each learner may see. Celery tasks recalculate grades when a score changes.

- **Graph walkers for trees with shared children**: [`openedx/core/lib/graph_traversals.py:116`](https://github.com/openedx/openedx-platform/blob/1ab564dec51f5453f94b4f53e10c42a5be103e70/openedx/core/lib/graph_traversals.py#L116) (upstream) `traverse_topologically`. Visits a node only after all its parents, without recursion, and can filter as it goes. You pass in functions for parents and children, so it works on any data. A node with several parents stays visible if any one of them is visible.
- **Safe background grade update**: [`lms/djangoapps/grades/tasks.py:212`](https://github.com/openedx/openedx-platform/blob/1ab564dec51f5453f94b4f53e10c42a5be103e70/lms/djangoapps/grades/tasks.py#L212) (upstream) `_recalculate_subsection_grade`. Each task carries the time the score was changed and checks that the database already shows it, retrying if the web request has not committed yet. Skips frozen courses, handles deleted scores separately, and caps run time and retries.
- Use it to: walk course tree with shared children; inherit start dates down a content tree; recalculate grades in background after score change; topological traversal in Python
- Needs: Python; Django; Celery
- Change: AGPL: use Open edX as a service or plugin. The traversal idea is small enough to write yourself; in Django, transaction.on_commit is a simpler cure for the not-yet-saved race.
- Watch out: The topological walk silently skips a node if one of its parents lies outside the part being walked, and there is no cycle detection; a cycle would make the post-order walk loop forever. In compute_grades_for_course the first learner with an error stops the rest of that batch, and batches use offsets ordered only by enrolment time, so learners can be missed or repeated if enrolments change.

---
[← Learning Management Systems (LMS)](./README.md) · [All best parts](../../BEST-PARTS.md)

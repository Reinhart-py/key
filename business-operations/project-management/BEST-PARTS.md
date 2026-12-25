# Best Parts: Project & Agile Task Management

What to reuse from each project, found by reading its code. 2 projects: 2 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Move dependent tasks when a date changes | **opf/openproject** [`app/services/work_packages/schedule_dependency.rb:59`](https://github.com/opf/openproject/blob/ba46bbfdb957c33b592a2d25c89e7f7069e0d058/app/services/work_packages/schedule_dependency.rb#L59) (upstream) | Works out the right order through predecessors, parents and children. | makeplane/plane if you need issues and cycles, not dependent dates. |
| Send webhooks to customers | **makeplane/plane** [`apps/api/plane/bgtasks/webhook_task.py:255`](https://github.com/makeplane/plane/blob/6f1405541db8882ba343e8cf428ad1f56568735c/apps/api/plane/bgtasks/webhook_task.py#L255) (upstream) | Signing, target check, time limit, log and auto turn-off in one task. Add a retry for HTTP errors. | openproject was not read for webhooks. |
| Offer saved filters with AND, OR and NOT | **makeplane/plane** [`apps/api/plane/utils/filters/filter_backend.py:20`](https://github.com/makeplane/plane/blob/6f1405541db8882ba343e8cf428ad1f56568735c/apps/api/plane/utils/filters/filter_backend.py#L20) (upstream) | Limits fields and depth before building the query. | openproject when you want a finished tool with Gantt and time tracking. |

## Every project

### makeplane/plane

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/makeplane/plane)

Issue tracker with cycles, modules, boards and pages. Django API and React front end.

- **Webhook sender**: [`apps/api/plane/bgtasks/webhook_task.py:255`](https://github.com/makeplane/plane/blob/6f1405541db8882ba343e8cf428ad1f56568735c/apps/api/plane/bgtasks/webhook_task.py#L255) (upstream) `webhook_send_task`. Signs the body, checks and fixes the target IP, limits total time and saved response size, retries with growing waits and turns off dead hooks.
- **Nested filters from JSON**: [`apps/api/plane/utils/filters/filter_backend.py:20`](https://github.com/makeplane/plane/blob/6f1405541db8882ba343e8cf428ad1f56568735c/apps/api/plane/utils/filters/filter_backend.py#L20) (upstream) `ComplexFilterBackend`. Accepts and/or/not trees but only for allowed fields and to a set depth, then builds one query.
- Use it to: send signed webhooks with retries; nested AND OR filters in Django; Jira Linear alternative; issue tracker with cycles
- Needs: Python; Django REST framework; Celery; PostgreSQL
- Change: AGPL code cannot be pasted into a closed product. Run it as a separate service and use its API.
- Watch out: An HTTP 500 answer from the receiver is logged as sent and not retried; only network errors retry. The signature is made from a separate JSON dump and carries no timestamp. The delivery id changes on each retry, so receivers cannot spot repeats.

### opf/openproject

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/opf/openproject)

Project management suite: tasks, Gantt, boards, time and cost tracking, wiki.

- **Order tasks for rescheduling**: [`app/services/work_packages/schedule_dependency.rb:59`](https://github.com/opf/openproject/blob/ba46bbfdb957c33b592a2d25c89e7f7069e0d058/app/services/work_packages/schedule_dependency.rb#L59) (upstream) `in_schedule_order`. Loads all linked tasks once, then gives predecessors before successors and children before parents.
- **Move dates after a change**: [`app/services/work_packages/set_schedule_service.rb:111`](https://github.com/opf/openproject/blob/ba46bbfdb957c33b592a2d25c89e7f7069e0d058/app/services/work_packages/set_schedule_service.rb#L111) (upstream) `reschedule`. Parents take dates from children, single tasks from predecessors, and tasks set to manual stay put.
- Use it to: reschedule dependent tasks; Gantt chart predecessor scheduling; project management with work packages; parent task dates from children
- Needs: Ruby on Rails; PostgreSQL
- Change: GPL: run it as a separate service and use its API v3; do not copy code into closed software.
- Watch out: Tied to the app's own database queries. Changing one task can move many others; the caller must save them all together.

---
[← Project & Agile Task Management](./README.md) · [All best parts](../../BEST-PARTS.md)

# Best Parts: Customer Helpdesk, Ticketing & SLA

What to reuse from each project, found by reading its code. 5 projects: 1 adapt, 4 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Work out SLA deadlines in business hours | **Open-HelpDesk/open-helpdesk** [`packages/rules/src/business-hours.ts:150`](https://github.com/Open-HelpDesk/open-helpdesk/blob/5818c7b182ad990546a34a7842c712e3b9c62140/packages/rules/src/business-hours.ts#L150) (upstream) | One file with no library needs; handles clock changes, breaks and holidays. AGPL: rewrite it. | abhinavxd/libredesk for Go; frappe/helpdesk for Python. |
| Pause an SLA while waiting for the customer | **frappe/helpdesk** [`helpdesk/helpdesk/doctype/hd_service_level_agreement/hd_service_level_agreement.py:216`](https://github.com/frappe/helpdesk/blob/728ebc3dcfc490b83a913e030d313a498e288f2f/helpdesk/helpdesk/doctype/hd_service_level_agreement/hd_service_level_agreement.py#L216) (upstream) | Counts held time in working hours and handles reopened tickets. | zammad/zammad for first reply, next reply and close targets together. |
| Match an email reply to the right ticket | **zammad/zammad** [`app/models/channel/filter/follow_up_check.rb:5`](https://github.com/zammad/zammad/blob/fb5f344cd1705aab3059a6372c163ed6943666a9/app/models/channel/filter/follow_up_check.rb#L5) (upstream) | Checks ticket number, then mail headers with a subject check. | helpyio/helpy is permissive but uses only the subject number. |
| Accept inbound email from Brevo or Mailjet | **Open-HelpDesk/open-helpdesk** [`packages/mail/src/inbound-adapters.ts:118`](https://github.com/Open-HelpDesk/open-helpdesk/blob/5818c7b182ad990546a34a7842c712e3b9c62140/packages/mail/src/inbound-adapters.ts#L118) (upstream) | Turns both formats into one shape and never fails on bad input. | helpyio/helpy for what to do after parsing, in Rails. |
| Copy ticket code into a closed product | **helpyio/helpy** [`lib/email_processor.rb:1`](../../business-operations/helpdesk/vendored/helpy/lib/email_processor.rb#L1) | The only MIT project here. Fix the reply matching before use. | Run zammad or libredesk as a service for a stronger helpdesk. |
| Run a full support desk with chat and WhatsApp | **abhinavxd/libredesk** [`internal/sla/sla.go:948`](https://github.com/abhinavxd/libredesk/blob/eccb00340f494d6cb3990b15d2259645ff8a32e1/internal/sla/sla.go#L948) (upstream) | One Go program with email, live chat, WhatsApp, rules and SLAs. | zammad for more channels and a longer feature list; frappe/helpdesk if you already use Frappe. |

## Every project

### helpyio/helpy

**Adapt** · `MIT` · [local copy](../../business-operations/helpdesk/vendored/helpy/) · [upstream](https://github.com/helpyio/helpy)

Rails helpdesk with tickets, forum, knowledge base and email intake.

- **Email to ticket**: [`lib/email_processor.rb:1`](../../business-operations/helpdesk/vendored/helpy/lib/email_processor.rb#L1) `EmailProcessor`. Splits mail into reply, forward or new ticket, scores spam at two levels, creates missing users and routes by plus-address.
- **Merge tickets into one**: [`app/models/topic.rb:231`](../../business-operations/helpdesk/vendored/helpy/app/models/topic.rb#L231) `merge_topics`. Builds a new ticket from the chosen ones, skips repeated first messages, leaves a note and moves the originals to trash.
- Use it to: turn incoming email into tickets; merge support tickets; Rails helpdesk; ticket reply by email
- Copy with it: `app/models/post.rb`; `app/models/user.rb`
- Needs: Ruby on Rails; PostgreSQL; griddler-style parsed email object; acts-as-taggable-on
- Change: Use it as a guide for a new Rails intake. Replace the global AppSettings and the fixed ids, and match replies by mail headers or a signed address.
- Watch out: A reply is attached using only the number in the subject, so any sender can post into any ticket. Unknown reply senders get an account. Fixed user id 2 and forum ids 1 to 3. A reply to an unassigned ticket errors when Google Analytics is on. Merging is not in one transaction. A forward without a readable From line crashes.

### abhinavxd/libredesk

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/abhinavxd/libredesk)

Support desk in one Go program with email, live chat and WhatsApp, automation rules, SLAs and AI agents.

- **SLA deadline in working hours**: [`internal/sla/calculator.go:28`](https://github.com/abhinavxd/libredesk/blob/eccb00340f494d6cb3990b15d2259645ff8a32e1/internal/sla/calculator.go#L28) (upstream) `CalculateDeadline`. Skips holidays and closed days in the team's timezone and carries part-used hours into the next day.
- **Record met and missed SLAs**: [`internal/sla/sla.go:948`](https://github.com/abhinavxd/libredesk/blob/eccb00340f494d6cb3990b15d2259645ff8a32e1/internal/sla/sla.go#L948) (upstream) `evaluateSLA`. Sends breach alerts only when its own update changed a row, so two runs do not alert twice.
- Use it to: SLA deadline with business hours in Go; helpdesk automation rules; live chat and email inbox; WhatsApp support inbox
- Needs: Go; PostgreSQL; Redis
- Change: AGPL code cannot be pasted into a closed product. Run it as a separate service and use its API and webhooks.
- Watch out: Shifts that cross midnight work for the open or closed check but not in the deadline maths. Very long gaps in the calendar can hit the loop limit and return an error.

### frappe/helpdesk

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/frappe/helpdesk)

Ticketing app on the Frappe framework with SLAs, assignment rules, portal and knowledge base.

- **SLA rules with pause and resume**: [`helpdesk/helpdesk/doctype/hd_service_level_agreement/hd_service_level_agreement.py:216`](https://github.com/frappe/helpdesk/blob/728ebc3dcfc490b83a913e030d313a498e288f2f/helpdesk/helpdesk/doctype/hd_service_level_agreement/hd_service_level_agreement.py#L216) (upstream) `set_hold_time`. Counts only working time on hold, adds it back to the close deadline and treats reopened tickets as held while they were resolved.
- **Deadline over working spans**: [`helpdesk/helpdesk/doctype/hd_service_level_agreement/hd_service_level_agreement.py:314`](https://github.com/frappe/helpdesk/blob/728ebc3dcfc490b83a913e030d313a498e288f2f/helpdesk/helpdesk/doctype/hd_service_level_agreement/hd_service_level_agreement.py#L314) (upstream) `calc_time`. One list of working spans, minus breaks and holidays, drives both the deadline and the time used, so they always agree.
- Use it to: pause SLA while ticket on hold; working hours with breaks and holidays; ticketing on Frappe
- Needs: Python; Frappe framework; MariaDB
- Change: AGPL code cannot be pasted into a closed product. Run it on Frappe as a separate service and use its REST API.
- Watch out: Hold time extends the close deadline only, not the first reply. A calendar whose every day is a holiday could loop for a very long time.

### Open-HelpDesk/open-helpdesk

**Reference only** · `AGPL-3.0 / EE License` · link only · [upstream](https://github.com/Open-HelpDesk/open-helpdesk)

Multi-tenant helpdesk in TypeScript with tickets, email, automations, SLAs and a customer portal.

- **Add working minutes to a date**: [`packages/rules/src/business-hours.ts:150`](https://github.com/Open-HelpDesk/open-helpdesk/blob/5818c7b182ad990546a34a7842c712e3b9c62140/packages/rules/src/business-hours.ts#L150) (upstream) `addBusinessMinutes`. No library needed: handles timezones, clock changes, several open ranges a day and holidays.
- **One format for inbound email webhooks**: [`packages/mail/src/inbound-adapters.ts:118`](https://github.com/Open-HelpDesk/open-helpdesk/blob/5818c7b182ad990546a34a7842c712e3b9c62140/packages/mail/src/inbound-adapters.ts#L118) (upstream) `parseBrevoInbound`. Bad input is skipped instead of raising an error, so the provider does not resend forever; header names cannot attack the object.
- Use it to: business hours deadline TypeScript; inbound email webhook parser; SLA timers with warnings; Brevo Mailjet inbound email
- Needs: TypeScript; Drizzle ORM; PostgreSQL; BullMQ
- Change: AGPL code cannot be pasted into a closed product. Rewrite the idea from this description, or run it as a separate service. The ee folder has its own licence.
- Watch out: A calendar with no usable range falls back to 24/7 time without warning. The default timezone is Europe/Paris. The SLA sweep reads 1000 tickets with no order and has no lock, so two workers could alert twice. These parsers do not check who sent the webhook.

### zammad/zammad

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/zammad/zammad)

Helpdesk with email, chat, phone and social channels, plus rules, SLAs and a knowledge base.

- **SLA due times on a ticket**: [`lib/escalation.rb:188`](https://github.com/zammad/zammad/blob/fb5f344cd1705aab3059a6372c163ed6943666a9/lib/escalation.rb#L188) (upstream) `calculate_next_escalation`. Tracks first reply, next reply and close deadlines in working time, and recalculates only what changed.
- **Match an email to its ticket**: [`app/models/channel/filter/follow_up_check.rb:5`](https://github.com/zammad/zammad/blob/fb5f344cd1705aab3059a6372c163ed6943666a9/app/models/channel/filter/follow_up_check.rb#L5) (upstream) `run`. Tries ticket number in subject, then optionally body and attachments, then mail reference headers with a same-subject check.
- Use it to: ticket SLA escalation; match email reply to ticket; business hours response time; helpdesk with email and chat
- Needs: Ruby on Rails; PostgreSQL; Redis; Elasticsearch (optional)
- Change: AGPL code cannot be pasted into a closed product. Run it as a separate service and use its REST API.
- Watch out: If an SLA changes, old reply-time figures are not fully recalculated (stated in the code). A ticket number in the subject is trusted at this step without checking the sender.

---
[← Customer Helpdesk, Ticketing & SLA](./README.md) · [All best parts](../../BEST-PARTS.md)

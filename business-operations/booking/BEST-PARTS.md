# Best Parts: Appointment & Service Scheduling

What to reuse from each project, found by reading its code. 1 projects: 1 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Calculate free appointment times | **alextselegidis/easyappointments** [`application/libraries/Availability.php:61`](https://github.com/alextselegidis/easyappointments/blob/b81e68d732db079dea595b3a94cdb3ad2420c340/application/libraries/Availability.php#L61) (upstream) | Covers breaks, exceptions, time off, group seats, minimum notice and booking limits. | For fixed weekly slots shown in the visitor's time zone, study frappe/lms slots.py. |
| Connect to a calendar server the user types in | **alextselegidis/easyappointments** [`application/libraries/Caldav_sync.php:528`](https://github.com/alextselegidis/easyappointments/blob/b81e68d732db079dea595b3a94cdb3ad2420c340/application/libraries/Caldav_sync.php#L528) (upstream) | Blocks private addresses, DNS tricks and cross-server redirects before connecting. | If only Google Calendar is needed, use its official client and skip CalDAV. |

## Every project

### alextselegidis/easyappointments

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/alextselegidis/easyappointments)

PHP (CodeIgniter) appointment site. It builds free start times from each provider's weekly plan, breaks, special days, blocked periods and existing bookings, and syncs with Google Calendar and CalDAV.

- **Free slot calculation**: [`application/libraries/Availability.php:61`](https://github.com/alextselegidis/easyappointments/blob/b81e68d732db079dea595b3a94cdb3ad2420c340/application/libraries/Availability.php#L61) (upstream) `get_available_hours`. Combines weekly hours, one-off exceptions, breaks, time off, company-wide blocked periods and existing bookings. Supports group services with a seat limit, ignores the booking being edited, and applies minimum notice and maximum days ahead in the provider's time zone.
- **Safe client for user-supplied CalDAV servers**: [`application/libraries/Caldav_sync.php:528`](https://github.com/alextselegidis/easyappointments/blob/b81e68d732db079dea595b3a94cdb3ad2420c340/application/libraries/Caldav_sync.php#L528) (upstream) `assert_safe_caldav_url`. Resolves the host and refuses private addresses, including IPv4 hidden inside IPv6. Then pins the connection to the checked address so DNS cannot change in between, and blocks redirects to another server. An admin list can allow a local calendar server.
- Use it to: calculate free appointment slots; book group class with limited seats; assign any available staff member; sync bookings with CalDAV calendar; block SSRF on user-supplied calendar URL
- Needs: PHP 8.2+; CodeIgniter; MySQL; guzzlehttp/guzzle; sabre/vobject; google/apiclient
- Change: GPL: run it as its own service and use its REST API and webhooks, or write your own version of the slot steps. Add a database lock or constraint around the final booking.
- Watch out: Double booking is possible: Booking.php register checks the slot and later saves it, with no lock or transaction in the code read. Shifts that pass midnight give no slots. Group services run two queries per slot. The check for a customer's other bookings only catches one that fully covers the new time. Calendar sync runs inside the booking request, and the CalDAV client sets a connect timeout but no total timeout. A calendar entry that cannot be parsed is only logged, so that time looks free. The availability tests cover the period and slot helpers, not the main function.

---
[← Appointment & Service Scheduling](./README.md) · [All best parts](../../BEST-PARTS.md)

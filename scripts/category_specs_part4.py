"""Category specifications (Part 4: Business Operations - PM, LMS, Docs, PDF/eSign, Helpdesk, Marketing, Analytics, Booking)."""

CATEGORIES_PART_4 = {
    "business-operations/project-management": {
        "title": "Project & Agile Task Management",
        "domain": "Business Operations",
        "tags": ["project-management", "openproject", "plane", "agile", "gantt", "sprints", "issues"],
        "summary": "Agile issue trackers, roadmaps, sprints, and Gantt planning systems (OpenProject, Plane) plus a core PM PostgreSQL schema.",
        "when_to_use": (
            "| System | Stack | License | Best For |\n"
            "| :--- | :--- | :--- | :--- |\n"
            "| **Plane** | Django, React, PostgreSQL | AGPL-3.0 | Modern Linear/Jira alternative with cycles & modules |\n"
            "| **OpenProject** | Ruby on Rails, Angular | GPL-3.0 | Enterprise agile, Gantt charts, time tracking, budgeting |"
        ),
        "diagram": (
            "erDiagram\n"
            "  PM_PROJECTS ||--o{ PM_SPRINTS : schedules\n"
            "  PM_PROJECTS ||--o{ PM_ISSUES : tracks\n"
            "  PM_ISSUES ||--o{ PM_TIME_LOGS : records"
        ),
        "dependencies": ["PostgreSQL 15+ (for `schemas/pm-core.sql`) or Docker (for Plane / OpenProject)"],
        "quickstart": (
            "```bash\n"
            "psql \"$DATABASE_URL\" -f business-operations/project-management/schemas/pm-core.sql\n"
            "```"
        ),
        "local_artifacts": [
            ("schemas/pm-core.sql", "Projects, Sprints, Issues, and Time Logs PostgreSQL schema"),
        ],
        "repos": [
            "opf/openproject",
            "makeplane/plane",
        ],
        "external_links": [],
    },
    "business-operations/lms": {
        "title": "Learning Management Systems (LMS)",
        "domain": "Business Operations",
        "tags": ["lms", "education", "courses", "moodle", "canvas", "openedx", "frappe-lms"],
        "summary": "Course platforms (Moodle, Canvas LMS, Open edX, Frappe Learning) and a reusable LMS enrollment & progress schema.",
        "when_to_use": (
            "| Platform | Stack | License | Best For |\n"
            "| :--- | :--- | :--- | :--- |\n"
            "| **Frappe Learning** | Python / Frappe / Vue | AGPL-3.0 | Clean creator/cohort alternative to Teachable & Thinkific |\n"
            "| **Moodle** | PHP | GPL-3.0 | Universities, schools, SCORM compliance |\n"
            "| **Canvas LMS / Open edX** | Rails / Django | AGPL-3.0 | Large-scale institutional & MOOC deployments |"
        ),
        "diagram": (
            "erDiagram\n"
            "  LMS_COURSES ||--o{ LMS_MODULES : contains\n"
            "  LMS_MODULES ||--o{ LMS_LESSONS : contains\n"
            "  LMS_COURSES ||--o{ LMS_ENROLLMENTS : registers\n"
            "  LMS_ENROLLMENTS ||--o{ LMS_LESSON_PROGRESS : tracks"
        ),
        "dependencies": ["PostgreSQL 15+ (for `schemas/lms-core.sql`)"],
        "quickstart": (
            "```bash\n"
            "psql \"$DATABASE_URL\" -f business-operations/lms/schemas/lms-core.sql\n"
            "```"
        ),
        "local_artifacts": [
            ("schemas/lms-core.sql", "Courses, Modules, Lessons, Enrollments, and Progress schema"),
        ],
        "repos": [
            "moodle/moodle",
            "instructure/canvas-lms",
            "frappe/lms",
            "openedx/edx-platform",
        ],
        "external_links": [],
    },
    "business-operations/document-management": {
        "title": "Document Management & Archiving (DMS)",
        "domain": "Business Operations",
        "tags": ["dms", "ocr", "paperless-ngx", "teedy", "archiving", "documents"],
        "summary": "OCR document scanning, full-text indexing, and self-hosted archiving (Paperless-ngx, Teedy).",
        "when_to_use": (
            "| Tool | Stack | License | Best For |\n"
            "| :--- | :--- | :--- | :--- |\n"
            "| **Paperless-ngx** | Python / Django / OCR | GPL-3.0 | Automated OCR ingestion, tagging, full-text search |\n"
            "| **Teedy (sismics/docs)** | Java (WAR) | GPL-2.0 | Lightweight self-hosted team document vault |"
        ),
        "diagram": (
            "flowchart LR\n"
            "  Scan[\"PDF / Email / Scanner\"] --> OCR[\"Tesseract OCR + Metadata Extractor\"]\n"
            "  OCR --> Index[\"Full-Text Index + Tags\"]\n"
            "  Index --> Vault[\"Paperless-ngx Web UI\"]"
        ),
        "dependencies": ["Docker & Docker Compose"],
        "quickstart": (
            "```bash\n"
            "docker compose -f business-operations/document-management/configs/docker-compose.paperless.yml up -d\n"
            "```"
        ),
        "local_artifacts": [
            ("configs/docker-compose.paperless.yml", "Self-hosted Paperless-ngx + PostgreSQL + Valkey Compose stack"),
        ],
        "repos": [
            "paperless-ngx/paperless-ngx",
            "sismics/docs",
        ],
        "external_links": [],
    },
    "business-operations/pdf-and-esignature": {
        "title": "PDF Generation, Invoices & E-Signature",
        "domain": "Business Operations",
        "tags": ["pdf", "pdfme", "pdfkit", "esignature", "docuseal", "documenso", "opensign", "invoices"],
        "summary": "Vendored MIT PDF designer/generator (`pdfme`, `PDFKit`), invoice PDF tools, and open-source e-signature platforms (DocuSeal, Documenso, OpenSign, LibreSign).",
        "when_to_use": (
            "| Need | Recommended Tool | License | Why |\n"
            "| :--- | :--- | :--- | :--- |\n"
            "| **Visual PDF Template Designer (TS/React)** | `pdfme` (vendored) | MIT | Browser & Node PDF generation with drag-and-drop schema |\n"
            "| **Programmatic Node PDFs** | `PDFKit` (vendored) | MIT | Streamed invoices, reports, vector graphics in Node.js |\n"
            "| **Java HTML-to-PDF** | `OpenPDF` | LGPL / MPL | JVM invoice/report generation |\n"
            "| **Self-Hosted E-Signature** | `DocuSeal` / `Documenso` / `OpenSign` / `LibreSign` | AGPL-3.0 | DocuSign alternatives with audit trails |"
        ),
        "diagram": (
            "flowchart LR\n"
            "  JSON[\"Invoice / Contract Data\"] --> Gen[\"pdfme / PDFKit Engine\"]\n"
            "  Gen --> PDF[\"Generated PDF\"]\n"
            "  PDF --> Sign[\"DocuSeal / Documenso Signing + Audit Trail\"]"
        ),
        "dependencies": ["Node.js 20+ (for `pdfme` / `PDFKit`)"],
        "quickstart": (
            "```bash\n"
            "# Explore vendored pdfme core packages & PDFKit examples\n"
            "ls business-operations/pdf-and-esignature/examples/pdfme/packages\n"
            "ls business-operations/pdf-and-esignature/examples/pdfkit-examples/examples\n"
            "```"
        ),
        "local_artifacts": [
            ("examples/pdfme/", "Vendored `pdfme` schemas, generator, and common packages (`MIT`)"),
            ("examples/pdfkit-examples/", "Vendored `PDFKit` Node.js PDF generation examples (`MIT`)"),
        ],
        "repos": [
            "pdfme/pdfme",
            "foliojs/pdfkit",
            "VladSez/easy-invoice-pdf",
            "LibrePDF/OpenPDF",
            "docusealco/docuseal",
            "OpenSignLabs/OpenSign",
            "documenso/documenso",
            "LibreSign/libresign",
        ],
        "external_links": [],
    },
    "business-operations/helpdesk": {
        "title": "Customer Helpdesk, Ticketing & SLA",
        "domain": "Business Operations",
        "tags": ["helpdesk", "ticketing", "sla", "zammad", "libredesk", "helpy", "support"],
        "summary": "Multi-channel helpdesk systems (Zammad, Libredesk, Frappe Helpdesk, Helpy, Open-HelpDesk) and a core Ticketing/SLA schema. See also [Chatwoot](../../ai-and-agents/chatbots/README.md).",
        "when_to_use": (
            "| Platform | Stack | License | Best For |\n"
            "| :--- | :--- | :--- | :--- |\n"
            "| **Libredesk** | Go / Single Binary | AGPL-3.0 | Ultra-lightweight self-hosted ticketing |\n"
            "| **Zammad** | Rails / PostgreSQL | AGPL-3.0 | Full omnichannel email, chat, phone & social helpdesk |\n"
            "| **Helpy** | Rails | MIT | Permissive Rails ticketing & knowledge base |\n"
            "| **Frappe Helpdesk / Open-HelpDesk** | Frappe / TypeScript | AGPL-3.0 | SLA tracking, customer portal & KB |"
        ),
        "diagram": (
            "erDiagram\n"
            "  HD_SLA_POLICIES ||--o{ HD_TICKETS : governs\n"
            "  HD_TICKETS ||--o{ HD_MESSAGES : contains"
        ),
        "dependencies": ["PostgreSQL 15+ (for `schemas/helpdesk-core.sql`)"],
        "quickstart": (
            "```bash\n"
            "psql \"$DATABASE_URL\" -f business-operations/helpdesk/schemas/helpdesk-core.sql\n"
            "```"
        ),
        "local_artifacts": [
            ("schemas/helpdesk-core.sql", "Tickets, SLA policies, and conversation messages schema"),
        ],
        "repos": [
            "zammad/zammad",
            "abhinavxd/libredesk",
            "frappe/helpdesk",
            "helpyio/helpy",
            "Open-HelpDesk/open-helpdesk",
        ],
        "external_links": [],
    },
    "business-operations/marketing-and-social": {
        "title": "Marketing Automation, Newsletters & Social Scheduling",
        "domain": "Business Operations",
        "tags": ["marketing-automation", "email-marketing", "social-media", "mautic", "postiz", "mixpost"],
        "summary": "Email marketing & newsletter platforms (Mautic, Notifuse, BillionMail) and social media schedulers (Postiz, Mixpost, Postmill).",
        "when_to_use": (
            "| Tool | Focus | License | Notes |\n"
            "| :--- | :--- | :--- | :--- |\n"
            "| **Mautic** | Full marketing automation (campaigns, segments) | GPL-3.0 | Mature PHP platform |\n"
            "| **Notifuse / BillionMail** | Newsletters & transactional campaigns | Multi / AGPL-3.0 | Self-hosted Mailchimp alternatives |\n"
            "| **Postiz / Mixpost / Postmill** | Social media scheduling across X, IG, FB, LinkedIn | AGPL-3.0 | Verify Postmill maturity before production |"
        ),
        "diagram": (
            "flowchart LR\n"
            "  Audience[\"Segments / Contacts\"] --> Campaign[\"Mautic / Notifuse\"]\n"
            "  Content[\"Posts / Media\"] --> Social[\"Postiz / Mixpost / Postmill\"]\n"
            "  Social --> Channels[\"FB / IG / X / LinkedIn\"]"
        ),
        "dependencies": ["Docker, PostgreSQL, Valkey/Redis"],
        "quickstart": (
            "```bash\n"
            "ls business-operations/marketing-and-social/configs\n"
            "```"
        ),
        "local_artifacts": [
            ("configs/docker-compose.marketing-infra.yml", "PostgreSQL + Valkey baseline stack for marketing/social workers"),
        ],
        "repos": [
            "mautic/mautic",
            "Notifuse/notifuse",
            "aaPanel/BillionMail",
            "gitroomhq/postiz-app",
            "inovector/mixpost",
            "postmill-ai/postmill-app",
        ],
        "external_links": [],
    },
    "business-operations/analytics": {
        "title": "Privacy-First Web & Product Analytics",
        "domain": "Business Operations",
        "tags": ["analytics", "umami", "plausible", "matomo", "privacy", "telemetry"],
        "summary": "Self-hosted Google Analytics alternatives (Umami MIT vendored schema, Plausible, Matomo) with Docker Compose.",
        "when_to_use": (
            "| Platform | Stack | License | Best For |\n"
            "| :--- | :--- | :--- | :--- |\n"
            "| **Umami** | Next.js / PostgreSQL / ClickHouse | MIT | Lightweight, permissive privacy-first analytics |\n"
            "| **Plausible** | Elixir / ClickHouse / PostgreSQL | AGPL-3.0 | High-throughput SaaS analytics |\n"
            "| **Matomo** | PHP / MySQL | GPL-3.0 | Full-featured GA replacement with heatmaps & funnels |"
        ),
        "diagram": (
            "flowchart LR\n"
            "  Browser[\"Site Script (<2KB)\"] -->|POST /api/send| Collector[\"Umami / Plausible\"]\n"
            "  Collector --> DB[(\"PostgreSQL / ClickHouse\")]"
        ),
        "dependencies": ["Docker & Docker Compose"],
        "quickstart": (
            "```bash\n"
            "docker compose -f business-operations/analytics/configs/docker-compose.umami.yml up -d\n"
            "```"
        ),
        "local_artifacts": [
            ("configs/docker-compose.umami.yml", "Self-hosted Umami + PostgreSQL Compose config (`MIT`)"),
            ("examples/umami-schema/", "Vendored Umami PostgreSQL/ClickHouse/Prisma schemas (`MIT`)"),
        ],
        "repos": [
            "umami-software/umami",
            "plausible/analytics",
            "matomo-org/matomo",
        ],
        "external_links": [],
    },
    "business-operations/booking": {
        "title": "Appointment & Service Scheduling",
        "domain": "Business Operations",
        "tags": ["booking", "appointments", "scheduling", "calendar", "easyappointments"],
        "summary": "Appointment scheduling schema (providers, availability rules, conflict-indexed slots) and Easy!Appointments reference. See also [Cal.com](../../saas-and-billing/saas/README.md).",
        "when_to_use": (
            "| Option | Stack | License | Best For |\n"
            "| :--- | :--- | :--- | :--- |\n"
            "| **Easy!Appointments** | PHP / MySQL | GPL-3.0 | Clinics, salons, service providers self-hosting |\n"
            "| **Cal.com** | Next.js / Prisma | MIT (core) | Multi-tenant SaaS & team scheduling |"
        ),
        "diagram": (
            "erDiagram\n"
            "  BOOKING_PROVIDERS ||--o{ BOOKING_AVAILABILITY_RULES : defines\n"
            "  BOOKING_SERVICES ||--o{ BOOKING_APPOINTMENTS : books\n"
            "  BOOKING_PROVIDERS ||--o{ BOOKING_APPOINTMENTS : serves"
        ),
        "dependencies": ["PostgreSQL 15+ (for `schemas/booking-core.sql`)"],
        "quickstart": (
            "```bash\n"
            "psql \"$DATABASE_URL\" -f business-operations/booking/schemas/booking-core.sql\n"
            "```"
        ),
        "local_artifacts": [
            ("schemas/booking-core.sql", "Providers, services, availability rules, and appointments PostgreSQL schema"),
        ],
        "repos": [
            "alextselegidis/easyappointments",
        ],
        "external_links": [],
    },
}

"""Category specifications (Part 3: Frontend & Mobile, DevOps & Automation, AI & Agents)."""

CATEGORIES_PART_3 = {
    "frontend-and-mobile/frontend": {
        "title": "Frontend Frameworks, Animations & Templates",
        "domain": "Frontend & Mobile",
        "tags": ["react", "nextjs", "vue", "nuxt", "sveltekit", "astro", "tailwind", "motion", "templates"],
        "summary": "Core web frameworks (React, Next.js, Vue, Nuxt, SvelteKit, Astro), Tailwind CSS, animations, illustrations, and landing page templates.",
        "when_to_use": (
            "| Need | Recommended Stack | Why |\n"
            "| :--- | :--- | :--- |\n"
            "| **Full-stack SaaS / App** | `Next.js` + `React` + `Tailwind CSS` | Largest ecosystem, SSR/RSC, App Router |\n"
            "| **Content / Docs / Marketing** | `Astro` | Zero-JS by default, ultra-fast SEO pages |\n"
            "| **Vue / Svelte Ecosystems** | `Nuxt` / `SvelteKit` | Great DX with built-in routing & SSR |\n"
            "| **Animations** | `Motion` / `AutoAnimate` / `Lottie` / `Rive` | Declarative UI transitions or vector animations |"
        ),
        "diagram": (
            "flowchart LR\n"
            "  User[\"Browser\"] --> Framework[\"Next.js / Astro / Nuxt / SvelteKit\"]\n"
            "  Framework --> Styling[\"Tailwind CSS + Design Tokens\"]\n"
            "  Framework --> Motion[\"Motion / Lottie / Rive\"]"
        ),
        "dependencies": ["Node.js 20+"],
        "quickstart": (
            "```bash\n"
            "# Inspect starter Next.js + Tailwind root layout\n"
            "cat frontend-and-mobile/frontend/configs/nextjs-tailwind-layout.tsx\n"
            "```"
        ),
        "local_artifacts": [
            ("configs/nextjs-tailwind-layout.tsx", "Minimal Next.js App Router + Tailwind CSS root layout"),
        ],
        "repos": [
            "facebook/react",
            "vercel/next.js",
            "vuejs/core",
            "nuxt/nuxt",
            "sveltejs/kit",
            "withastro/astro",
            "tailwindlabs/tailwindcss",
            "motiondivision/motion",
            "greensock/GSAP",
            "airbnb/lottie-web",
            "rive-app/rive-wasm",
            "formkit/auto-animate",
        ],
        "external_links": [
            ("unDraw Illustrations", "https://undraw.co/"),
            ("Open Peeps", "https://www.openpeeps.com/"),
            ("Humaaans", "https://www.humaaans.com/"),
            ("Storyset", "https://storyset.com/"),
            ("Tailwind UI", "https://tailwindui.com/"),
            ("HTML5 UP", "https://html5up.net/"),
            ("Start Bootstrap", "https://startbootstrap.com/"),
            ("Astro Themes", "https://astro.build/themes/"),
        ],
    },
    "frontend-and-mobile/ui-components": {
        "title": "UI Component Systems, Charts & Data Tables",
        "domain": "Frontend & Mobile",
        "tags": ["shadcn-ui", "radix-ui", "mui", "mantine", "chakra", "daisyui", "recharts", "tanstack-table", "charts"],
        "summary": "Accessible component primitives (shadcn/ui, Radix, Mantine, MUI), data visualization charts (Recharts, ECharts, Chart.js), and TanStack Table examples.",
        "when_to_use": (
            "| Layer | Top Picks | License |\n"
            "| :--- | :--- | :--- |\n"
            "| **Copy-paste Tailwind Components** | `shadcn/ui` + `Radix UI` | MIT |\n"
            "| **Full Component Suites** | `Mantine` / `MUI` / `Chakra UI` / `Flowbite` | MIT |\n"
            "| **Data Tables** | `TanStack Table` (headless) / `AG Grid` (enterprise) | MIT / Dual |\n"
            "| **Charts** | `Recharts` / `Apache ECharts` / `Chart.js` / `Visx` | MIT / Apache-2.0 |"
        ),
        "diagram": (
            "flowchart TB\n"
            "  Primitives[\"Radix UI / Headless Logic\"] --> Components[\"shadcn/ui / Mantine / Flowbite\"]\n"
            "  Data[\"API JSON\"] --> Table[\"TanStack Table (Sort/Filter/Paginate)\"]\n"
            "  Data --> Charts[\"Recharts / ECharts / Visx\"]"
        ),
        "dependencies": ["React 18/19 + Node.js 20+"],
        "quickstart": (
            "```bash\n"
            "# Explore vendored TanStack Table React examples (basic, filters, pagination)\n"
            "ls frontend-and-mobile/ui-components/examples/tanstack-table-examples/examples/react\n"
            "```"
        ),
        "local_artifacts": [
            ("examples/tanstack-table-examples/", "TanStack Table React basic, filter, and pagination examples (`MIT`)"),
        ],
        "repos": [
            "shadcn-ui/ui",
            "radix-ui/primitives",
            "mui/material-ui",
            "mantinedev/mantine",
            "chakra-ui/chakra-ui",
            "saadeghi/daisyui",
            "themesberg/flowbite",
            "recharts/recharts",
            "chartjs/Chart.js",
            "apache/echarts",
            "apexcharts/apexcharts.js",
            "plouc/nivo",
            "airbnb/visx",
            "tremorlabs/tremor",
            "TanStack/table",
            "ag-grid/ag-grid",
            "mui/mui-x",
        ],
        "external_links": [],
    },
    "frontend-and-mobile/admin-dashboards": {
        "title": "Admin Dashboards & Back-Office Templates",
        "domain": "Frontend & Mobile",
        "tags": ["admin-dashboard", "tabler", "coreui", "adminlte", "ant-design-pro", "react"],
        "summary": "Production-ready admin templates (CoreUI React vendored, Tabler, AdminLTE, Ant Design Pro) and dashboard index.",
        "when_to_use": (
            "| Template | Stack | License | Best For |\n"
            "| :--- | :--- | :--- | :--- |\n"
            "| **CoreUI React** | React + Bootstrap/CoreUI | MIT | Ready-to-run React admin portal (vendored locally) |\n"
            "| **Tabler** | HTML / Bootstrap 5 | MIT | Clean, lightweight responsive admin UI |\n"
            "| **AdminLTE** | HTML / Bootstrap | MIT | Classic PHP/Laravel/Rails admin panels |\n"
            "| **Ant Design Pro** | React / TypeScript | MIT | Enterprise B2B data-dense internal tools |"
        ),
        "diagram": (
            "flowchart LR\n"
            "  Layout[\"Sidebar + Header Shell\"] --> Views[\"Analytics / Tables / Forms / Settings\"]\n"
            "  Views --> API[\"Admin REST / GraphQL API + RBAC\"]"
        ),
        "dependencies": ["Node.js 20+ (for CoreUI React)"],
        "quickstart": (
            "```bash\n"
            "cd frontend-and-mobile/admin-dashboards/examples/coreui-react-admin\n"
            "npm install && npm start\n"
            "```"
        ),
        "local_artifacts": [
            ("examples/coreui-react-admin/", "Complete CoreUI Free React Admin Dashboard template (`MIT`)"),
            ("examples/shadcn-dashboard/", "shadcn/ui React (Vite) & Next.js admin dashboard (`MIT`)"),
            ("examples/tremor-dashboard/", "Tremor Next.js OSS SaaS analytics dashboard (`Apache-2.0`)"),
            ("examples/flowbite-admin-dashboard/", "Flowbite Tailwind 15-page admin dashboard (`MIT`)"),
            ("examples/saas-dashboard-template/", "React 19 + Express 5 SaaS Dashboard with Orgs & RBAC (`MIT`)"),
            ("examples/providentia-dashboard/", "Providentia Angular 22 + Tailwind 4 + ECharts dashboard (`MIT`)"),
            ("examples/adminkit/", "AdminKit Bootstrap 5 dashboard source (`MIT`)"),
            ("examples/gentelella/", "Gentelella v4 Vanilla JS + SCSS + Vite dashboard (`MIT`)"),
        ],
        "repos": [
            "adamculpepper/awesome-dashboards",
            "tabler/tabler",
            "ColorlibHQ/AdminLTE",
            "coreui/coreui-free-react-admin-template",
            "ant-design/ant-design-pro",
            "shadcndashboard/shadcndashboard",
            "themesberg/flowbite-admin-dashboard",
            "tremorlabs/template-dashboard-oss",
            "rrstudioapps/providentia",
            "Serkanbyx/saas-dashboard-template",
            "adminkit/adminkit",
            "ColorlibHQ/gentelella",
        ],
        "external_links": [],
    },
    "frontend-and-mobile/svg-icons": {
        "title": "SVG Icons & Icon Libraries",
        "domain": "Frontend & Mobile",
        "tags": ["svg", "icons", "heroicons", "tabler-icons", "lucide", "simple-icons"],
        "summary": "Complete Heroicons MIT SVG library vendored locally, plus Tabler Icons (7,000+ MIT), Lucide (ISC), and Simple Icons (CC0-1.0).",
        "when_to_use": (
            "| Icon Set | License | Best For |\n"
            "| :--- | :--- | :--- |\n"
            "| **Heroicons** (vendored) | MIT | Tailwind UI / crisp 16px, 20px, 24px outline & solid icons |\n"
            "| **Lucide** | ISC | React/Vue/Svelte tree-shakable modern UI icons |\n"
            "| **Tabler Icons** | MIT | Massive 7,000+ consistent stroke icons |\n"
            "| **Simple Icons** | CC0-1.0 | Brand & technology logos (GitHub, Stripe, WhatsApp, etc.) |"
        ),
        "diagram": (
            "flowchart LR\n"
            "  SVG[\"vendored/heroicons/optimized/24/outline/*.svg\"] --> App[\"Inline SVG / React / Next.js\"]"
        ),
        "dependencies": ["None for raw SVGs; optional `@heroicons/react` or `lucide-react`"],
        "quickstart": (
            "```bash\n"
            "# Browse 1,290+ vendored Heroicons SVG files\n"
            "ls frontend-and-mobile/svg-icons/vendored/heroicons/optimized/24/outline\n"
            "```"
        ),
        "local_artifacts": [
            ("vendored/heroicons/", "Complete Heroicons optimized SVG pack (16/20/24px solid & outline, `MIT`)"),
        ],
        "repos": [
            "notlmn/awesome-icons",
            "tabler/tabler-icons",
            "lucide-icons/lucide",
            "tailwindlabs/heroicons",
            "simple-icons/simple-icons",
            "FortAwesome/Font-Awesome",
        ],
        "external_links": [],
    },
    "frontend-and-mobile/mobile-apps": {
        "title": "Mobile Apps, PWA, File Uploads & Object Storage",
        "domain": "Frontend & Mobile",
        "tags": ["mobile", "react-native", "expo", "flutter", "capacitor", "pwa", "workbox", "uppy", "seaweedfs"],
        "summary": "Cross-platform mobile (Expo/React Native, Flutter, Ionic/Capacitor), PWA offline caching (Workbox), file uploaders (Uppy, FilePond), and S3 object storage.",
        "when_to_use": (
            "| Need | Recommended Choice | License |\n"
            "| :--- | :--- | :--- |\n"
            "| **Cross-Platform JS Mobile** | `React Native` + `Expo` | MIT |\n"
            "| **Single-Codebase Compiled Mobile** | `Flutter` | BSD-3-Clause |\n"
            "| **Web-to-Mobile Wrapper / PWA** | `Capacitor` / `Workbox` + `PWABuilder` | MIT |\n"
            "| **Chunked / Resumable Uploads** | `Uppy` / `FilePond` | MIT |\n"
            "| **Self-Hosted S3 Object Storage** | `SeaweedFS` (Apache-2.0) or `MinIO` (AGPL-3.0) | Apache-2.0 / AGPL-3.0 |"
        ),
        "diagram": (
            "sequenceDiagram\n"
            "  participant Client as Mobile / Web (Uppy)\n"
            "  participant API as Backend API\n"
            "  participant S3 as SeaweedFS / S3\n"
            "  Client->>API: Request presigned upload URL\n"
            "  API-->>Client: Signed PUT URL\n"
            "  Client->>S3: Direct multipart/tus upload"
        ),
        "dependencies": ["Docker (for SeaweedFS)", "Node.js 20+ (Expo/Workbox/Uppy) or Flutter SDK"],
        "quickstart": (
            "```bash\n"
            "# Boot S3-compatible SeaweedFS object storage locally\n"
            "docker compose -f frontend-and-mobile/mobile-apps/configs/docker-compose.seaweedfs.yml up -d\n"
            "```"
        ),
        "local_artifacts": [
            ("configs/docker-compose.seaweedfs.yml", "SeaweedFS S3-compatible object storage Compose config (`Apache-2.0`)"),
            ("examples/pwa-service-worker.js", "Workbox runtime caching service worker blueprint"),
        ],
        "repos": [
            "facebook/react-native",
            "expo/expo",
            "flutter/flutter",
            "ionic-team/ionic-framework",
            "ionic-team/capacitor",
            "GoogleChrome/workbox",
            "pwa-builder/PWABuilder",
            "transloadit/uppy",
            "pqina/filepond",
            "dropzone/dropzone",
            "minio/minio",
            "seaweedfs/seaweedfs",
            "ceph/ceph",
            "nextcloud/server",
            "owncloud/core",
        ],
        "external_links": [],
    },
    "devops-and-automation/deployment": {
        "title": "Deployment, Containers, CI/CD & Reverse Proxies",
        "domain": "DevOps & Automation",
        "tags": ["docker", "kubernetes", "caddy", "traefik", "nginx", "github-actions", "coolify", "dokploy", "sops"],
        "summary": "Production Dockerfiles, Caddyfile, GitHub Actions starter workflows, self-hosted PaaS (Coolify, Dokploy), reverse proxies, and secrets management.",
        "when_to_use": (
            "| Scale / Need | Recommended Choice | Why |\n"
            "| :--- | :--- | :--- |\n"
            "| **Single VPS / Self-Hosted PaaS** | `Coolify` or `Dokploy` + `Caddy`/`Traefik` | Heroku-like git push deployments on your own VPS |\n"
            "| **Multi-node Orchestration** | `K3s` or `Kubernetes` + `Argo CD` | Declarative GitOps & autoscaling |\n"
            "| **CI/CD Pipelines** | `GitHub Actions` | Vendored official starter workflows ready to copy |\n"
            "| **Secrets Management** | `SOPS` (git-encrypted) or `Infisical` / `Vault` | Never commit plaintext `.env` secrets |"
        ),
        "diagram": (
            "flowchart LR\n"
            "  Git[\"Git Push\"] --> GHA[\"GitHub Actions CI/CD\"]\n"
            "  GHA --> Reg[\"Container Registry\"]\n"
            "  Reg --> PaaS[\"Coolify / Dokploy / K3s\"]\n"
            "  Internet[\"HTTPS Traffic\"] --> Proxy[\"Caddy / Traefik / Nginx\"] --> PaaS"
        ),
        "dependencies": ["Docker 24+ / Docker Compose v2"],
        "quickstart": (
            "```bash\n"
            "# Browse vendored GitHub Actions CI/CD workflows\n"
            "ls devops-and-automation/deployment/workflows/github-starter-workflows/ci\n"
            "```"
        ),
        "local_artifacts": [
            ("workflows/github-starter-workflows/", "Official GitHub Actions CI, Deployment & Code-Scanning workflows (`MIT`)"),
            ("configs/Caddyfile", "Production Caddy reverse proxy with automatic HTTPS & security headers"),
            ("configs/Dockerfile.node-multistage", "Non-root multi-stage Node.js 22 production Dockerfile"),
            ("configs/Dockerfile.python-multistage", "Non-root multi-stage Python 3.12 production Dockerfile"),
        ],
        "repos": [
            "veggiemonk/awesome-docker",
            "moby/moby",
            "docker/compose",
            "containers/podman",
            "kubernetes/kubernetes",
            "k3s-io/k3s",
            "hashicorp/nomad",
            "coollabsio/coolify",
            "Dokploy/dokploy",
            "caprover/caprover",
            "actions/starter-workflows",
            "gitlabhq/gitlabhq",
            "jenkinsci/jenkins",
            "argoproj/argo-cd",
            "drone/drone",
            "nginx/nginx",
            "caddyserver/caddy",
            "traefik/traefik",
            "portainer/portainer",
            "ansible/ansible",
            "hashicorp/terraform",
            "hashicorp/vault",
            "Infisical/infisical",
            "getsops/sops",
        ],
        "external_links": [],
    },
    "devops-and-automation/testing": {
        "title": "Unit, Integration, E2E & Load Testing",
        "domain": "DevOps & Automation",
        "tags": ["testing", "playwright", "vitest", "jest", "pytest", "locust", "k6", "testcontainers"],
        "summary": "Unit testing (Vitest, Jest, Pytest), E2E browser testing (Playwright, Cypress), Testcontainers, and load testing (Locust, k6, Artillery).",
        "when_to_use": (
            "| Test Layer | Recommended Tool | License |\n"
            "| :--- | :--- | :--- |\n"
            "| **Unit / Component (TS)** | `Vitest` (modern/fast) or `Jest` | MIT |\n"
            "| **Unit / API (Python)** | `Pytest` | MIT |\n"
            "| **End-to-End Browser** | `Playwright` | Apache-2.0 |\n"
            "| **Load Testing** | `Locust` (MIT, Python) / `Artillery` (MPL-2.0) / `k6` (AGPL-3.0) | MIT / MPL-2.0 / AGPL-3.0 |"
        ),
        "diagram": (
            "flowchart TB\n"
            "  Unit[\"Unit Tests (Vitest / Pytest)\"] --> Int[\"Integration Tests (Testcontainers)\"]\n"
            "  Int --> E2E[\"E2E Tests (Playwright)\"]\n"
            "  E2E --> Load[\"Load Tests (Locust / k6)\"]"
        ),
        "dependencies": ["Node.js 20+ (Vitest/Playwright) or Python 3.10+ (Pytest/Locust)"],
        "quickstart": (
            "```bash\n"
            "# Explore vendored Vitest & Locust examples\n"
            "ls devops-and-automation/testing/examples/vitest-examples/examples\n"
            "ls devops-and-automation/testing/examples/locust-examples/examples\n"
            "```"
        ),
        "local_artifacts": [
            ("examples/vitest-examples/", "Vitest unit & React Testing Library examples (`MIT`)"),
            ("examples/locust-examples/", "Locust distributed Python load-testing examples (`MIT`)"),
        ],
        "repos": [
            "atinfo/awesome-test-automation",
            "microsoft/playwright",
            "cypress-io/cypress",
            "SeleniumHQ/selenium",
            "vitest-dev/vitest",
            "jestjs/jest",
            "pytest-dev/pytest",
            "grafana/k6",
            "locustio/locust",
            "artilleryio/artillery",
            "testcontainers/testcontainers-java",
        ],
        "external_links": [],
    },
    "devops-and-automation/automation": {
        "title": "Workflow Automation & Orchestration",
        "domain": "DevOps & Automation",
        "tags": ["automation", "n8n", "activepieces", "windmill", "huginn", "workflows", "webhooks"],
        "summary": "Self-hosted workflow engines (n8n, Activepieces, Windmill, Huginn), Docker Compose stack, and webhook-to-CRM workflow blueprint.",
        "when_to_use": (
            "| Platform | License | Best For |\n"
            "| :--- | :--- | :--- |\n"
            "| **Activepieces** | MIT (core) / EE | Extensible TypeScript SaaS/embedded workflow automation |\n"
            "| **n8n** | Sustainable Use License | Rich visual integrations & AI nodes for internal automation |\n"
            "| **Windmill** | AGPL-3.0 / Apache-2.0 | Code-first scripts turned into internal tools, webhooks & DAGs |\n"
            "| **Huginn** | MIT | Lightweight personal event/scraper agents |"
        ),
        "diagram": (
            "flowchart LR\n"
            "  Trigger[\"Webhook / Cron / App Event\"] --> Engine[\"Activepieces / n8n / Windmill\"]\n"
            "  Engine --> Transform[\"Validate & Enrich\"]\n"
            "  Transform --> CRM[\"Upsert CRM\"]\n"
            "  Transform --> Msg[\"Send WhatsApp / Email / Slack\"]"
        ),
        "dependencies": ["Docker & Docker Compose"],
        "quickstart": (
            "```bash\n"
            "docker compose -f devops-and-automation/automation/configs/docker-compose.automation.yml up -d\n"
            "```"
        ),
        "local_artifacts": [
            ("configs/docker-compose.automation.yml", "Self-hosted Activepieces + PostgreSQL + Valkey Compose stack"),
            ("workflows/webhook-to-crm-blueprint.json", "Webhook -> Deduplicate -> CRM Upsert -> WhatsApp Template blueprint"),
        ],
        "repos": [
            "n8n-io/n8n",
            "activepieces/activepieces",
            "windmill-labs/windmill",
            "huginn/huginn",
        ],
        "external_links": [],
    },
    "ai-and-agents/ai-agents": {
        "title": "AI Agents, LLM Frameworks, MCP & Local Serving",
        "domain": "AI, Voice & Chatbots",
        "tags": ["ai-agents", "mcp", "vercel-ai-sdk", "langchain", "llamaindex", "ollama", "vllm", "dify", "langflow"],
        "summary": "LLM agent frameworks, official MCP reference servers, local inference (Ollama, vLLM, llama.cpp), and visual AI builders (Dify, Flowise, Langflow).",
        "when_to_use": (
            "| Layer | Top Picks | License | Best For |\n"
            "| :--- | :--- | :--- | :--- |\n"
            "| **TypeScript Agents & Streaming UI** | `Vercel AI SDK` | Apache-2.0 | Tool calling, structured output, React streaming |\n"
            "| **Python Orchestration / RAG** | `LangChain` / `LlamaIndex` | MIT | Multi-step workflows, RAG pipelines |\n"
            "| **Tool Standardization** | `MCP Servers` | MIT / Apache-2.0 | Connecting agents to files, DBs, memory, APIs |\n"
            "| **Local LLM Serving** | `Ollama` / `vLLM` / `llama.cpp` | MIT / Apache-2.0 | Private/offline inference & GPU batch serving |\n"
            "| **Visual Builders** | `Langflow` (MIT) / `Dify` / `Flowise` | MIT / Modified Apache | Drag-and-drop prompt & agent flows |"
        ),
        "diagram": (
            "flowchart LR\n"
            "  User[\"User Prompt\"] --> Agent[\"Agent Runtime (Vercel AI / LangChain)\"]\n"
            "  Agent --> LLM[\"Cloud API or Ollama / vLLM\"]\n"
            "  Agent --> MCP[\"MCP Reference Servers (Filesystem / Memory / Time)\"]"
        ),
        "dependencies": ["Node.js 20+ or Python 3.11+", "Docker (optional for Ollama)"],
        "quickstart": (
            "```bash\n"
            "# Run local Ollama OpenAI-compatible server\n"
            "docker compose -f ai-and-agents/ai-agents/configs/docker-compose.ollama.yml up -d\n\n"
            "# Explore official MCP reference servers\n"
            "ls ai-and-agents/ai-agents/examples/mcp-reference-servers/src\n"
            "```"
        ),
        "local_artifacts": [
            ("examples/mcp-reference-servers/", "Official MCP reference servers: `memory`, `filesystem`, `time` (`MIT`/`Apache-2.0`)"),
            ("examples/vercel-ai-tool-agent.ts", "Vercel AI SDK tool-calling agent blueprint"),
            ("configs/docker-compose.ollama.yml", "Local Ollama LLM server Compose config (`MIT`)"),
        ],
        "repos": [
            "ianwieds/awesome-ai-agents",
            "langchain-ai/langchain",
            "run-llama/llama_index",
            "vercel/ai",
            "microsoft/semantic-kernel",
            "ollama/ollama",
            "vllm-project/vllm",
            "huggingface/transformers",
            "ggml-org/llama.cpp",
            "openai/openai-cookbook",
            "modelcontextprotocol/servers",
            "punkpeye/awesome-mcp-servers",
            "langgenius/dify",
            "FlowiseAI/Flowise",
            "langflow-ai/langflow",
        ],
        "external_links": [],
    },
    "ai-and-agents/voice-agents": {
        "title": "Real-Time Voice Agents",
        "domain": "AI, Voice & Chatbots",
        "tags": ["voice-agents", "livekit", "pipecat", "vocode", "webrtc", "stt", "tts", "turn-detection"],
        "summary": "Real-time WebRTC/telephony voice agent examples from LiveKit Agents and Pipecat, plus Vocode and Rasa integration notes.",
        "when_to_use": (
            "| Framework | License | Best For |\n"
            "| :--- | :--- | :--- |\n"
            "| **LiveKit Agents** | Apache-2.0 | Production WebRTC & SIP telephony voice agents with turn detection |\n"
            "| **Pipecat** | BSD-2-Clause | Composable real-time audio/video/STT/LLM/TTS pipelines |\n"
            "| **Vocode** | MIT | Voice bot experimentation across Twilio & LLM backends |\n"
            "| **Rasa** | Apache-2.0 | Structured NLU dialogue flows (see [Chatbots](../chatbots/README.md)) |"
        ),
        "diagram": (
            "flowchart LR\n"
            "  Caller[\"Phone / WebRTC Audio\"] --> Transport[\"LiveKit / Daily / Twilio Stream\"]\n"
            "  Transport --> VAD[\"VAD & Turn Detection\"]\n"
            "  VAD --> STT[\"Streaming STT\"] --> LLM[\"LLM\"] --> TTS[\"Streaming TTS\"] --> Transport"
        ),
        "dependencies": ["Python 3.10+", "LiveKit / Deepgram / OpenAI / Cartesia API keys (or local Whisper + Piper)"],
        "quickstart": (
            "```bash\n"
            "# Explore LiveKit Agents & Pipecat quickstart examples\n"
            "ls ai-and-agents/voice-agents/examples/livekit-agents-examples/examples\n"
            "ls ai-and-agents/voice-agents/examples/pipecat-quickstart/examples/quickstart\n"
            "```"
        ),
        "local_artifacts": [
            ("examples/livekit-agents-examples/", "LiveKit Agents real-time voice & telephony examples (`Apache-2.0`)"),
            ("examples/pipecat-quickstart/", "Pipecat voice & multimodal quickstart (`BSD-2-Clause`)"),
        ],
        "repos": [
            "whobot-ai/awesome-voice-agents",
            "livekit/agents",
            "pipecat-ai/pipecat",
            "vocodedev/vocode-core",
        ],
        "external_links": [],
    },
    "ai-and-agents/chatbots": {
        "title": "Chatbots & Customer Support Platforms",
        "domain": "AI, Voice & Chatbots",
        "tags": ["chatbots", "support", "botpress", "typebot", "chatwoot", "rasa", "omnichannel"],
        "summary": "Conversational bot builders (Botpress, Typebot, Rasa) and omnichannel live support (Chatwoot) with vendored Rasa examples.",
        "when_to_use": (
            "| Platform | License | Best For |\n"
            "| :--- | :--- | :--- |\n"
            "| **Botpress** | MIT | Visual conversational AI & NLU bot platform |\n"
            "| **Rasa** | Apache-2.0 | Deterministic NLU intents, forms, and custom Python actions |\n"
            "| **Typebot** | FSL-1.1-Apache-2.0 | Embeddable conversational lead-gen & onboarding forms |\n"
            "| **Chatwoot** | MIT / Enterprise | Omnichannel human-agent inbox (WhatsApp, IG, Web, Email) |"
        ),
        "diagram": (
            "flowchart LR\n"
            "  Channel[\"Web / WhatsApp / Telegram\"] --> Bot[\"Botpress / Rasa / Typebot\"]\n"
            "  Bot -->|Resolved| Done[\"Close Conversation\"]\n"
            "  Bot -->|Needs Human| Inbox[\"Chatwoot Agent Inbox\"]"
        ),
        "dependencies": ["Python 3.10+ (Rasa) or Docker (Chatwoot/Typebot)"],
        "quickstart": (
            "```bash\n"
            "# Explore vendored Rasa formbot & concertbot examples\n"
            "ls ai-and-agents/chatbots/examples/rasa-examples/examples\n"
            "```"
        ),
        "local_artifacts": [
            ("examples/rasa-examples/", "Rasa `concertbot` & `formbot` examples (`Apache-2.0`)"),
        ],
        "repos": [
            "RasaHQ/rasa",
            "botpress/botpress",
            "baptisteArno/typebot.io",
            "chatwoot/chatwoot",
        ],
        "external_links": [],
    },
}

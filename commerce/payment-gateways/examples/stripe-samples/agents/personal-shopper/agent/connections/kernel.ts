import { defineMcpClientConnection } from "eve/connections";

export default defineMcpClientConnection({
  url: "https://mcp.onkernel.com/mcp",
  description:
    "Kernel cloud browser. Manage browser sessions, run Playwright, and use mouse, keyboard, and screenshot controls.",
  auth: {
    principalType: "app",
    async getToken() {
      const token = process.env.KERNEL_API_KEY;
      if (!token) throw new Error("Set KERNEL_API_KEY in the server environment.");
      return { token };
    },
  },
  tools: {
    allow: [
      "manage_browsers",
      "execute_playwright_code",
      "computer_action",
      "manage_auth_connections",
      "manage_profiles",
      "manage_proxies",
      "manage_replays",
    ],
  },
});

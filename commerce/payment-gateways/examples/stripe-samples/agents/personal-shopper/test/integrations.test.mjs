import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import test from "node:test";
import { create_spend_request } from "@stripe/link-integrations-eve/tools";
import kernel from "../agent/connections/kernel.ts";

test("Eve discovers the wallet, browser guidance, and checkout confirmation tool", () => {
  const info = JSON.parse(
    execFileSync(process.execPath, ["node_modules/eve/bin/eve.js", "info", "--json"], {
      encoding: "utf8",
      env: { ...process.env, LINK_ACCESS_TOKEN: "test-link-token" },
    }),
  );
  assert.equal(info.status, "ready");
  assert.ok(info.tools.includes("ask_question"));
  assert.ok(info.tools.includes("link__create_spend_request"));
  assert.deepEqual(info.skills, [
    "kernel-browse",
    "link__create-payment-credential",
    "link__financial-insights",
  ]);
});

test("Link purchases still require approval on every call", async () => {
  assert.equal(await create_spend_request.approval({}), "user-approval");
  assert.equal(await create_spend_request.approval({}), "user-approval");
});

test("Kernel retains the browser extension's restricted tool set", () => {
  assert.deepEqual(kernel.tools.allow, [
    "manage_browsers",
    "execute_playwright_code",
    "computer_action",
    "manage_auth_connections",
    "manage_profiles",
    "manage_proxies",
    "manage_replays",
  ]);
});

test("Kernel requires a server credential and reads it at request time", async (t) => {
  const original = process.env.KERNEL_API_KEY;
  t.after(() => {
    if (original === undefined) delete process.env.KERNEL_API_KEY;
    else process.env.KERNEL_API_KEY = original;
  });

  assert.equal(kernel.auth.principalType, "app");
  delete process.env.KERNEL_API_KEY;
  await assert.rejects(kernel.auth.getToken(), /Set KERNEL_API_KEY/);
  process.env.KERNEL_API_KEY = "test-kernel-token";
  assert.deepEqual(await kernel.auth.getToken(), { token: "test-kernel-token" });
});

import crypto from "node:crypto";

/**
 * Verify Meta (WhatsApp Cloud API / Facebook / Instagram) Webhook X-Hub-Signature-256.
 * IMPORTANT: Always pass the raw unparsed request body Buffer/string before JSON.parse().
 */
export function verifyMetaWebhookSignature(
  rawBody: string | Buffer,
  signatureHeader: string | undefined,
  appSecret: string
): boolean {
  if (!signatureHeader || !signatureHeader.startsWith("sha256=")) {
    return false;
  }
  const expectedHex = crypto
    .createHmac("sha256", appSecret)
    .update(rawBody)
    .digest("hex");

  const providedHex = signatureHeader.slice("sha256=".length);
  const expectedBuf = Buffer.from(expectedHex, "hex");
  const providedBuf = Buffer.from(providedHex, "hex");

  if (expectedBuf.length !== providedBuf.length) {
    return false;
  }
  return crypto.timingSafeEqual(expectedBuf, providedBuf);
}

/**
 * Handle Meta Webhook GET verification handshake.
 */
export function handleMetaChallenge(
  query: Record<string, string | undefined>,
  verifyToken: string
): { status: number; body: string } {
  if (
    query["hub.mode"] === "subscribe" &&
    query["hub.verify_token"] === verifyToken &&
    query["hub.challenge"]
  ) {
    return { status: 200, body: query["hub.challenge"] };
  }
  return { status: 403, body: "Forbidden" };
}

import crypto from "node:crypto";

/**
 * Verify Razorpay webhook signature (`X-Razorpay-Signature` header).
 * Must receive raw unparsed JSON body string.
 */
export function verifyRazorpayWebhook(
  rawBody: string | Buffer,
  signatureHeader: string | undefined,
  webhookSecret: string
): boolean {
  if (!signatureHeader) return false;
  const expected = crypto
    .createHmac("sha256", webhookSecret)
    .update(rawBody)
    .digest("hex");
  const a = Buffer.from(expected, "utf8");
  const b = Buffer.from(signatureHeader, "utf8");
  return a.length === b.length && crypto.timingSafeEqual(a, b);
}

/**
 * Verify Razorpay payment checkout signature (`razorpay_order_id|razorpay_payment_id`).
 */
export function verifyRazorpayCheckoutPayment(
  orderId: string,
  paymentId: string,
  signature: string,
  keySecret: string
): boolean {
  const expected = crypto
    .createHmac("sha256", keySecret)
    .update(`${orderId}|${paymentId}`)
    .digest("hex");
  const a = Buffer.from(expected, "utf8");
  const b = Buffer.from(signature, "utf8");
  return a.length === b.length && crypto.timingSafeEqual(a, b);
}

/**
 * Verify Stripe `Stripe-Signature` header (v1 scheme) with timestamp tolerance.
 * In production, prefer `stripe.webhooks.constructEvent(rawBody, sig, secret)` from `stripe` SDK.
 */
export function verifyStripeSignatureManual(
  rawBody: string | Buffer,
  stripeSigHeader: string | undefined,
  webhookSecret: string,
  toleranceSeconds = 300
): boolean {
  if (!stripeSigHeader) return false;
  const parts = Object.fromEntries(
    stripeSigHeader.split(",").map((kv) => {
      const [k, v] = kv.split("=");
      return [k?.trim(), v?.trim()];
    })
  );
  const timestamp = Number(parts.t);
  const sigV1 = parts.v1;
  if (!timestamp || !sigV1) return false;

  const ageSeconds = Math.floor(Date.now() / 1000) - timestamp;
  if (Math.abs(ageSeconds) > toleranceSeconds) return false;

  const signedPayload = `${timestamp}.${typeof rawBody === "string" ? rawBody : rawBody.toString("utf8")}`;
  const expected = crypto
    .createHmac("sha256", webhookSecret)
    .update(signedPayload)
    .digest("hex");

  const a = Buffer.from(expected, "hex");
  const b = Buffer.from(sigV1, "hex");
  return a.length === b.length && crypto.timingSafeEqual(a, b);
}

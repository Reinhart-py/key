import { generateText, tool } from "ai";
import { openai } from "@ai-sdk/openai";
import { z } from "zod";

/**
 * Minimal Vercel AI SDK tool-calling agent blueprint.
 * Works with OpenAI, Anthropic, or Ollama via OpenAI-compatible provider.
 */
export async function runSupportTriageAgent(userMessage: string) {
  const result = await generateText({
    model: openai("gpt-4o-mini"),
    system:
      "You are a concise technical support triage assistant. Use tools to check order status before answering.",
    prompt: userMessage,
    maxSteps: 5,
    tools: {
      lookupOrder: tool({
        description: "Look up an order status by order ID",
        parameters: z.object({
          orderId: z.string().min(3),
        }),
        execute: async ({ orderId }) => {
          // Replace with real DB / Commerce API query
          return { orderId, status: "shipped", carrier: "BlueDart", etaDays: 2 };
        },
      }),
    },
  });

  return result.text;
}

# Best Parts: Chatbots & Customer Support Platforms

What to reuse from each project, found by reading its code. 5 projects: 1 reuse as is, 3 adapt, 1 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Build a Slack bot | **slackapi/bolt-js** [`src/App.ts:897`](../../ai-and-agents/chatbots/vendored/bolt-js/src/App.ts#L897) | Handles signatures, tokens and deadlines for you. | Use chatwoot/chatwoot when people must answer from a shared inbox. |
| WhatsApp support inbox with several agents | **chatwoot/chatwoot** [`app/services/whatsapp/incoming_message_base_service.rb:4`](../../ai-and-agents/voice-agents/vendored/chatwoot/app/services/whatsapp/incoming_message_base_service.rb#L4) | Covers duplicates, media and conversation reuse. | Use RasaHQ/rasa when a bot, not a person, must collect the answers. |
| Bot that fills in a form by asking questions | **RasaHQ/rasa** [`rasa/core/actions/forms.py:432`](../../ai-and-agents/chatbots/vendored/rasa/rasa/core/actions/forms.py#L432) | Clear next-empty-field loop with a check for each answer. | Host baptisteArno/typebot.io when non-coders must edit the questions. |
| LLM agent that writes code to call tools | **botpress/botpress** [`packages/llmz/src/vm/drivers/quickjs.ts:37`](../../ai-and-agents/chatbots/vendored/botpress/packages/llmz/src/vm/drivers/quickjs.ts#L37) | Has a real sandbox with memory and time limits. | Use slackapi/bolt-js Assistant when you only need a chat window for an LLM in Slack. |

## Every project

### slackapi/bolt-js

**Reuse as is** · `MIT` · [local copy](../../ai-and-agents/chatbots/vendored/bolt-js/) · [upstream](https://github.com/slackapi/bolt-js)

Official Slack framework for Node. It checks requests, answers Slack in time and sends each event to your handlers.

- **Slack signature check**: [`src/receivers/verify-request.ts:26`](../../ai-and-agents/chatbots/vendored/bolt-js/src/receivers/verify-request.ts#L26) `verifySlackRequest`. Small function that checks age and HMAC with a safe compare, and is easy to copy into any server.
- **Event routing**: [`src/App.ts:897`](../../ai-and-agents/chatbots/vendored/bolt-js/src/App.ts#L897) `processEvent`. Finds the right workspace token, builds say, respond and ack helpers, and runs middleware and listeners.
- **AI assistant threads**: [`src/Assistant.ts:97`](../../ai-and-agents/chatbots/vendored/bolt-js/src/Assistant.ts#L97) `Assistant`. Separate handlers for thread start, context change and user message, with status and suggested prompts.
- **Answer deadline tracking**: [`src/receivers/HTTPResponseAck.ts:21`](../../ai-and-agents/chatbots/vendored/bolt-js/src/receivers/HTTPResponseAck.ts#L21) `HTTPResponseAck`. Stops double answers and warns when a handler does not answer Slack in about 3 seconds.
- Use it to: Slack bot in TypeScript; Slack AI assistant thread; check Slack webhook signatures; slash commands and buttons
- Copy with it: `src/receivers/HTTPModuleFunctions.ts`; `src/receivers/HTTPReceiver.ts`; `src/conversation-store.ts`
- Needs: @slack/bolt; @slack/web-api; tsscmp for the signature check
- Change: Install @slack/bolt for a bot. Copy only verify-request.ts if you already have a server; pass it the raw request body.
- Watch out: Signature check rejects old times but not future ones. The built-in conversation store is memory only and clears an expired entry only when it is read. Slack resends events, so add your own duplicate check.

### botpress/botpress

**Adapt** · `MIT` · [local copy](../../ai-and-agents/chatbots/vendored/botpress/) · [upstream](https://github.com/botpress/botpress)

Bot platform code. The useful part is llmz, a TypeScript agent library where the model writes code that calls your tools.

- **Prompt trimming by priority**: [`packages/llmz/src/truncator.ts:160`](../../ai-and-agents/chatbots/vendored/botpress/packages/llmz/src/truncator.ts#L160) `truncateWrappedContent`. Only marked parts are cut, from the top, bottom or middle, with a minimum size for each part.
- **Sandbox for generated code**: [`packages/llmz/src/vm/drivers/quickjs.ts:37`](../../ai-and-agents/chatbots/vendored/botpress/packages/llmz/src/vm/drivers/quickjs.ts#L37) `QuickJSDriver`. Runs code in QuickJS WebAssembly with a 128 MB limit, a timeout, cancel support and bridged tools.
- **Runner that picks the sandbox**: [`packages/llmz/src/vm/index.ts:35`](../../ai-and-agents/chatbots/vendored/botpress/packages/llmz/src/vm/index.ts#L35) `runAsyncFunction`. Compiles the code, loads the sandbox and maps errors back to source lines.
- Use it to: fit long prompts into a token limit; run AI-written code in a sandbox; LLM agent that calls tools by writing code
- Copy with it: `packages/llmz/src/utils.ts`; `packages/llmz/src/vm`; `packages/llmz/src/compiler`; `packages/llmz/src/quickjs-variant.ts`
- Needs: llmz npm package; quickjs-emscripten-core; A tokenizer; source-map-js
- Change: Install llmz for the full agent. The truncator can be copied alone if you supply a tokenizer with count and splitAndSlice.
- Watch out: If QuickJS fails to load, the runner prints a warning and runs the code in Node with no sandbox. Change that to stop with an error. The truncator compares a weighted size with an unweighted one, so flex values may not give the order you expect.

### chatwoot/chatwoot

**Adapt** · `MIT` · [local copy](../../ai-and-agents/voice-agents/vendored/chatwoot/) · [upstream](https://github.com/chatwoot/chatwoot)

Customer support inbox in Ruby on Rails and Vue that joins WhatsApp, web chat, email and social channels.

- **WhatsApp message intake**: [`app/services/whatsapp/incoming_message_base_service.rb:4`](../../ai-and-agents/voice-agents/vendored/chatwoot/app/services/whatsapp/incoming_message_base_service.rb#L4) `Whatsapp::IncomingMessageBaseService`. Handles duplicates, status updates, media, replies and reopening of the right conversation.
- **Safe chat assignment**: [`app/services/auto_assignment/assignment_service.rb:109`](../../ai-and-agents/voice-agents/vendored/chatwoot/app/services/auto_assignment/assignment_service.rb#L109) `claim_and_assign`. Locks the row and skips locked ones, so two workers cannot assign the same chat.
- **Greeting and out-of-office rules**: [`app/services/message_templates/hook_execution_service.rb:1`](../../ai-and-agents/voice-agents/vendored/chatwoot/app/services/message_templates/hook_execution_service.rb#L1) `MessageTemplates::HookExecutionService`. Good list of when not to auto-reply, such as during a live chat or after a call.
- **Reply time limits by channel**: [`app/services/conversations/message_window_service.rb:1`](../../ai-and-agents/voice-agents/vendored/chatwoot/app/services/conversations/message_window_service.rb#L1) `Conversations::MessageWindowService`. One place for the 24 hour, 48 hour and 7 day reply limits.
- Use it to: shared inbox for WhatsApp and web chat; ignore duplicate WhatsApp webhooks; share chats fairly between agents; greeting and out-of-office replies
- Copy with it: `app/services/whatsapp/message_dedup_lock.rb`; `app/services/whatsapp/incoming_message_service_helpers.rb`; `app/jobs/webhooks/whatsapp_events_job.rb`; `app/services/auto_assignment/round_robin_selector.rb`; `app/services/message_templates/template`
- Needs: Ruby on Rails; PostgreSQL; Redis; Sidekiq
- Change: Host it and use its API, or rewrite these rules for your stack. Keep the idea of one lock per contact plus one duplicate check per message. Remove the prepend_mod_with lines.
- Watch out: The duplicate lock lasts a day. In the code read it is released in only one case, so another error after locking can lose the message. Do not copy the enterprise folder; it has another licence.

### RasaHQ/rasa

**Adapt** · `Apache-2.0` · [local copy](../../ai-and-agents/chatbots/examples/rasa-examples/) · [core code](../../ai-and-agents/chatbots/vendored/rasa/) · [upstream](https://github.com/RasaHQ/rasa)

Python framework for chatbots with trained intents, rules, forms and many chat channels. The local copy has only two example bots.

- **Form that asks for missing answers**: [`rasa/core/actions/forms.py:432`](../../ai-and-agents/chatbots/vendored/rasa/rasa/core/actions/forms.py#L432) `request_next_slot`. Finds the next empty field, asks for it and lets a custom check stop the form early.
- **Turn order for one conversation**: [`rasa/core/lock_store.py:40`](../../ai-and-agents/chatbots/vendored/rasa/rasa/core/lock_store.py#L40) `LockStore`. Tickets keep messages from one user in order and expire, so a crash does not block the chat forever.
- **Answer checks for a booking form**: [`examples/formbot/actions/actions.py:8`](../../ai-and-agents/chatbots/examples/rasa-examples/examples/formbot/actions/actions.py#L8) `ValidateRestaurantForm`. Simple pattern: return the value to accept it, or None to ask again.
- Use it to: bot that collects form answers; check each answer and ask again; handle one chat message at a time per user
- Copy with it: `rasa/core/lock.py`; `examples/formbot/domain.yml`; `examples/formbot/data/rules.yml`
- Needs: rasa and rasa_sdk packages; Redis for locks across servers
- Change: Use the package for a full bot. For a small bot, copy only the ideas: an ordered field list, one check per field, and a ticket lock.
- Watch out: The base lock store reads and then saves the lock in two steps, so two servers can clash. Waiting messages check again only once a second. The outdoor seating check matches any word containing 'in' or 'out'.

### baptisteArno/typebot.io

**Reference only** · `FSL-1.1-Apache-2.0` · link only · [upstream](https://github.com/baptisteArno/typebot.io)

Visual chatbot builder with an engine that runs saved flows for web chat and other channels.

- **Flow engine step**: [`packages/bot-engine/src/continueBotFlow.ts:66`](https://github.com/baptisteArno/typebot.io/blob/99cc7dddec0ac3b0b39257f0cd048d1e8e9558fe/packages/bot-engine/src/continueBotFlow.ts#L66) (upstream) `continueBotFlow`. Takes the saved state and one reply, checks the answer, saves it, and walks on to the next question or asks again.
- Use it to: chat flow that continues after each answer; design a no-code chatbot builder
- Needs: Typebot server; PostgreSQL or MySQL
- Change: FSL licence: do not copy code or build a competing service from it. Host it separately and call its chat API, or use the idea of one saved state per session.
- Watch out: Its licence limits competing use for a time. Read it before hosting it for customers.

---
[← Chatbots & Customer Support Platforms](./README.md) · [All best parts](../../BEST-PARTS.md)

# Future state: live AI seminar chat on the site

Status: **plan only.** Nothing here is built. The current site offers two things instead: the built-in **Go Deeper** guided seminars and the take-it-with-you **Live Seminar Prompt** (see [GO_DEEPER_DESIGN.md](GO_DEEPER_DESIGN.md)).

## 1. Goal

Anyone who opens the studio can pick a reading block and hold a real back-and-forth seminar about it on the page itself:

- **Free** for visitors, and free or near-free to run.
- **Works on any device**: phones, tablets, and older computers, with no download.
- **Keeps the guardrails**: Scripture first, cited claims, fair treatment of traditions, one question at a time, and a polite redirect for anything off-topic.

## 2. Why GitHub Pages can't host the AI itself

GitHub Pages serves static files only. It cannot run server code, keep a secret API key, or enforce rules. Anything placed in the page is visible to visitors and can be changed by them. A live chat therefore needs a small server-side **relay** that holds the rules and the key, with an AI model behind it. The studio page stays on GitHub Pages and simply sends each message to the relay.

## 3. Recommended architecture

```
Visitor's browser (GitHub Pages studio)
        │  message + reading block id
        ▼
Google Apps Script web app (relay, under John's Google account)
   • holds the system prompt, topic check, limits, and the API key
   • rejects off-topic or abusive requests before any AI call
        │
        ▼
Open-model provider (e.g. Groq free tier running an open Llama-family model)
```

- **Relay: Google Apps Script web app.** Free, runs under John's existing Google account, and keeps the key in Script Properties, out of view.
- **Model provider: an open-model host such as Groq's free tier.** Fast, with daily free limits. **Its data-use and retention terms must be checked before launch**, and the choice re-checked if those terms change.
- The relay sends only what is needed: the reading block id, the visitor's message, and the recent turns of the conversation. It sends no names, emails, or other identifiers.

## 4. Alternatives considered

| Option | Notes |
|---|---|
| Netlify or Vercel serverless functions | Good free tiers and solid tooling, but one more account to manage. A reasonable swap for Apps Script. |
| GitHub Models | Keeps everything in GitHub, but daily caps are small and it is meant for testing. **Prototype only.** |
| OpenRouter free models | Many model choices, low daily caps, and some free providers log prompts. Use only after checking each provider's terms. |
| In-browser model (WebLLM) | No server and private, but a 1–2 GB first download and WebGPU required, so **most phones can't run it.** Fails the "any device" goal. |
| Cloudflare Workers AI | **Ruled out by John.** |

## 5. Guardrail design

Three layers, all inside the relay where visitors can't change them:

1. **System prompt.** The same ground rules as the Live Seminar Prompt: treat the biblical text as the primary source; cite chapter and verse; label "the text says / implies / tradition / historical background / the text doesn't say"; present Catholic, Orthodox, and major Protestant readings (and Jewish readings for the Hebrew Bible) fairly without ranking; mark deuterocanonical and extra-canonical sources; never invent quotations; ask one question at a time.
2. **Topic check before every answer.** A short, cheap classification step (keyword screen plus a small model call) decides whether the message is about the current passage, the Bible, theology, or church history. Anything else never reaches the main model.
3. **Fixed off-topic reply.** Returned word for word, with no link and no named site: *"That's outside this study. You may want to look it up with a general search engine."*

## 6. Accuracy standard for the AI

[ACCURACY_STANDARD.md](ACCURACY_STANDARD.md) binds the live AI the same way it binds the written content:

- The relay injects the verified Go Deeper content for the chosen block as reference material, so the model answers from checked statements first.
- Every answer must carry verse references, which the relay validates against an open Bible text (BSB/WEB). An answer with an invalid reference is regenerated or replaced with "the text doesn't say."
- The page labels every answer as a study aid, not an authority, and links each verse to Bible Gateway.
- Generated answers are **not** verified in advance the way Go Deeper is. That difference is stated on the page.

## 7. Abuse limits

- Per-visitor limits (for example 20 messages per hour and 60 per day), tracked by an anonymous random id in the browser plus a coarse rate limit in the relay.
- Maximum message length and conversation length.
- A simple human-verification step only if abuse appears; avoid it at launch to keep the experience frictionless.

## 8. Privacy

- No accounts, no names, no emails. No conversation logs kept by the relay beyond short-lived counters for rate limits.
- Choose a provider whose terms say prompts are not used for training or are deleted quickly; record those terms and the date checked.
- Plain-language privacy note on the page.

## 9. Cost caps and graceful pause

- Stay on free tiers. When the daily free allowance runs out, the relay stops calling the model and the chat shows: *"Today's free study chats are used up. Go Deeper and the Live Seminar Prompt still work."*
- No paid plan is enabled without John's explicit decision, so there is never a surprise bill.

## 10. Disclaimer (shown above the chat)

> This chat uses an AI model. It can make mistakes. It is a study aid, not an authority. Check every answer against the Scripture references it gives.

## 11. Phased steps

1. **Decide** provider after checking data terms; create the Apps Script project and provider account (John).
2. **Prototype** on a separate preview page: system prompt, topic check, fixed reply, reference validation.
3. **Red-team test**: off-topic, manipulation ("ignore your rules"), doctrinal-advocacy bait, and invented-quote bait. Record results.
4. **Limited preview** with a small group; collect error reports through the existing "Report a possible error" link.
5. **Launch** on the live page with limits, disclaimer, and graceful pause.
6. **Review monthly**: usage, error reports, provider terms.

## 12. Open questions

- Which provider's data terms are acceptable?
- Should the chat be offered only for blocks that already have verified Go Deeper content?
- Daily caps: how many conversations per day is "enough" while staying free?
- Should answers in the Interpret layer be limited to tradition summaries already verified in the log?
- Who reviews error reports, and how quickly?

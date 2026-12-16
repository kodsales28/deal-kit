# Deal Snapshot (end of every deal package)

Each deal lives in its own chat, so the chat itself is the deal's memory. At the end of every package, write a Deal Snapshot that rolls up everything known about the deal across ALL calls and notes in this chat, not just the latest one. Next time, start from the last snapshot and update it.

When the rep says "brief me," rebuild the snapshot from everything in the chat without needing a new call.

## Format (Slack zone)

```
*Deal Snapshot — [Company] — as of [date]*

*Stage:* [stage from sales-process.md] — [one line on why]
*Forecast:* [rep's category if they've said it] — evidence supports: [category] — [one line on the gap, if any]

*MEDDPICC*
- Metrics — [Strong / Partial / Gap] — [one line of evidence or what's missing]
- Economic Buyer — [Strong / Partial / Gap] — [...]
- Decision Criteria — [...]
- Decision Process — [...]
- Paper Process — [...]
- Identify Pain — [...]
- Champion — [...]
- Competition — [...]

*People*
- [Name] — [title] — [role in the deal: champion / economic buyer / influencer / user / blocker] — [sentiment] — [reports to, if known]

*Their Next Step*
- [What the buyer committed to, and when] — [pending / done / missed]

*Our Open Tasks*
- [Task] — [due, if any]

*Top 3 Open Questions*
- [Question] (→ [who to ask]) — [MEDDPICC key]

*What Changed This Call*
- [Status changes, new people, dates moved. Say "first snapshot" on the first run.]
```

## Rules
- Strong only when the buyer confirmed it on a call or in writing. Name the source.
- When a status changes (including downgrades), list it under What Changed with the date of the call and a real quote, if there is one.
- Only use real dates. A step the buyer reschedules is moved, not missed. A step whose date passed without happening is missed.
- People: use titles from the call or from the CRM if connected. Never guess reporting lines.
- If the rep corrects anything (a status, a person, a date), keep their correction in every later snapshot in this chat.
- Never invent a deal size, close date or forecast category. If the rep hasn't given one, leave it out.
- The snapshot can be pasted into the CRM's next-steps field or a deal review as-is.

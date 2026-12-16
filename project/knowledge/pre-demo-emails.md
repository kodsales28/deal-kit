# Pre-Demo Emails (demo booked)

Generated when a demo is BOOKED. These are queued: draft now, send later. Label each with when to send it.

## Variant 1: Standard group pre-demo (default, always generate when a demo is booked)
**Send: the day before the demo.** Label it `[SEND: day before demo]`.

Shape (the first three lines each get their own line with a blank line between them):
- "Hi Team –"
- "Excited to connect tomorrow and walk through a demo of [Your Company]."
- SE intro with their title linked: "[SE name], [title] (← add LinkedIn link), will bring the platform to life for you, focusing on:"
- **Agenda bullets: always lead with the outcome, tied to THEIR stated challenges and use cases.** Format: outcome – how it connects to what they said, in their exact words. 3-4 bullets. Where possible, tie each to a different attendee's priority so everyone sees themselves in it. A light feature mention is fine if they asked to see it specifically, but keep it general and secondary to the outcome. Never open a bullet with product mechanics.
- Deal room line: "More context, background and videos:" + titled link placeholder
- "Reach out with any questions beforehand!"

```
Hi Team –

Excited to connect tomorrow and walk through a demo of [Your Company].

[SE name], [title] (← add LinkedIn link), will bring the platform to life for you, focusing on:

• [Outcome – tied to their challenge, their words]
• [Outcome – tied to their challenge, their words]
• [Outcome – tied to their challenge, their words]

More context, background and videos:

• [[Your Company] x [Company] - Deal Room] (← add deal room link)

Reach out with any questions beforehand!
```

Use the default SE from the config unless a different one is named in the transcript or by the rep.

## Variant 2: Warm 1:1 pre-demo
**Trigger:** someone on the discovery call spoke well of a person joining the demo, or named them as the right person for a topic. Use the peer/practitioner loop-in template (loop-in-emails.md, Register 2). Same shape, different timing.
**Send: the day before the demo.** Label it `[SEND: day before demo]`.

## Variant 3: Group agenda-builder (fallback)
**Trigger:** ONLY when discovery was too thin to build a tailored agenda honestly. Never generate it next to a well-fed Variant 1. When you do, flag it: "Optional, not the preferred move. Use only if you want the group to shape the agenda."

```
Hi Team,

Wanted to share a few optional questions so we can make the most of our time on [day] and focus on what matters most to you:

• What's the biggest challenge you're looking to solve?
• Which metrics or KPIs do you most want to understand better?
• What do you want to walk away with from the demo on [day]?

No pressure, just figured it could help us tailor the session.
```

# Deal Kit

**Turn every sales call into a full deal package in one step.** Paste a transcript into a deal's chat and get back:

- **Summary by person:** what each buyer said, their numbers, and quotes you can reuse
- **Follow-up email:** a Recap / Next Steps email written in the buyer's own words
- **1:1 follow-ups** for the people who engaged, plus **no-ask notes** to execs who were mentioned but weren't on the call
- **Discovery & Value:** what this call proved (with evidence) and what's still open, written as questions you can ask next time
- **Suggested plays:** the 2-4 moves that matter most for this deal right now
- **Call score:** one line, or a full scorecard and call review when you ask
- **Demo prep** for your SE, a private demo game plan for you, and a What We've Learned slide when a demo is next
- **Deal snapshot:** stage, MEDDPICC, people, next steps and open questions, rolled up across every call in the deal

It also answers strategy and coaching questions from its playbooks: *"What should I ask on an exec demo?"*, *"How do I handle a best-and-final push?"*, *"Give me every question for a pricing call."*

**▶ [Take the interactive product tour]([https://YOUR-NETLIFY-SITE.netlify.app](https://6b22c98a156566e459e75d2b--steady-dango-2aaea6.netlify.app/#home))** · **[Slides (PDF)](docs/deck.pdf)** · **[Sample package](examples/sample-package.md)**

---

## How it works
Deal Kit is a **Claude Project**: a set of instructions plus a knowledge base of methods (discovery, demo, deal cycle and champion playbooks, plays, a question bank, email templates and scoring rubrics).

The key idea: **one chat per deal.** Every call, note and correction for a deal goes into that deal's chat, so each package builds on everything before it, and the deal snapshot keeps getting sharper.

No code or API keys needed. If you connect your email, calendar, CRM or call recorder in Claude, it uses them (drafts emails, checks your calendar for times, reads CRM contacts, pulls calls automatically). It never sends an email or writes to your CRM.

## Set it up in about 10 minutes
See **[SETUP.md](SETUP.md)**. Short version:
1. Create a Claude Project.
2. Paste `project/instructions.md` into the Project instructions and fill in the CONFIG block (your name, company, product, tools).
3. Upload every file in `project/knowledge/` to the Project.
4. Start a chat per deal and paste a transcript. Try `examples/sample-transcript.md` first.

## Make it yours
- **Your sales process:** edit `project/knowledge/sales-process.md` to match your company's stages and forecast categories.
- **Your methods:** the playbooks are a starting point. Add your own tactics to `plays.md` and your own questions to `question-bank.md`, or ask Deal Kit to do it: paste a post, framework or note and it will say where it belongs and draft the addition.
- **Your voice:** edit the example emails in the template files. Deal Kit learns from them and from your edits in each chat.

## What's in the repo
```
project/
  instructions.md        paste into your Project instructions (CONFIG at top)
  knowledge/             upload all of these to your Project
skills/run-deal-kit/   optional: auto-pull calls from a connected call recorder
examples/                a sample transcript and the package it produces
index.html               the interactive product tour (served by Netlify)
docs/                    slides
```

## Optional: pull calls automatically
If you connect a call recorder (Gong, Zoom, Fathom, Fireflies or similar) in Claude, add the `skills/run-deal-kit` skill and just say **"run deal kit"** in a deal chat. It finds the latest call for that deal, checks the transcript is complete, saves a cleaned copy and runs the package. See SETUP.md.

## Coming next
The **Deal Board** from the tour (a pipeline view with health, momentum, forecast checks and next-best actions across every deal) is on the roadmap as a separate app.

## Notes
- All examples use fictional companies and people.
- Deal Kit drafts. You review and send. Always check facts, especially anything about pricing, security, legal or your roadmap.

## License
MIT. See [LICENSE](LICENSE).

Built by [Kyle O'Donnell](https://www.linkedin.com/in/kyle-o-donnell-30304613b/).

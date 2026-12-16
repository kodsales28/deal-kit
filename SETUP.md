# Setup

About 10 minutes. You need a Claude plan that includes Projects.

## 1. Create the Project
In Claude, create a new Project and name it **Deal Kit**.

## 2. Add the instructions
1. Open `project/instructions.md`.
2. Fill in the **CONFIG** block at the top: your name, role, company, what you sell, who you sell to, your default SE, timezone, working hours, and which tools you use. Write "none connected" for anything you don't have.
3. Copy everything below the comment line into the Project's **instructions**.

## 3. Upload the knowledge files
Upload every file in `project/knowledge/` to the Project's files. They're plain markdown.

Before you start, edit `sales-process.md` to match your company's stages and forecast categories. It takes about 5 minutes and makes the deal snapshot match how your team talks about deals.

## 4. Run your first deal
1. Start a new chat in the Project and name it after the deal (for example "Lakemont Financial").
2. Paste a transcript or your call notes. To test it, paste `examples/sample-transcript.md`.
3. You'll get the full package in one response.

For every later call on that deal, use the **same chat**. That's what lets the package and the deal snapshot build over time.

Things to try in a deal chat:
- "review this call" for the full scorecard and call review
- "brief me" to rebuild the deal snapshot
- "give me a room banner" for a deal room header
- "help me build the business case"

And in any chat in the Project:
- "What should I ask on an exec demo?"
- "Give me a pre-demo email template."
- "Here's a LinkedIn post I liked. Where does it belong?"

## 5. Optional: connect your tools
In Claude's connector settings, connect whatever you use. Deal Kit picks them up automatically:
- **Email:** saves package emails as drafts (never sends)
- **Calendar:** proposes meeting times based on your availability
- **CRM:** reads contacts, titles and opportunity details (read-only)
- **Call recorder:** lets the skill below pull calls for you

Update the CONFIG block to name what you connected.

## 6. Optional: the run-deal-kit skill
Only useful with a call recorder connected.
1. Zip the `skills/run-deal-kit` folder.
2. Add it as a skill in Claude (Settings → Capabilities → Skills, or wherever your plan offers skills).
3. In a deal chat, say **"run deal kit"** (or "run deal kit on yesterday's call").

## Tips
- Keep one deal per chat. If you paste the wrong company's call, Deal Kit will ask whether you're in the wrong chat.
- Correct it when it's wrong (a status, a person's role, a date). It keeps your corrections for the rest of that deal's chat.
- Edit the example emails in the template files to sound like you. That's the fastest way to get drafts in your voice.

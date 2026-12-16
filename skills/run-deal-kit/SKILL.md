---
name: run-deal-kit
description: Run Deal Kit on a call. Finds the meeting in your connected call recorder, checks the transcript is complete, saves a cleaned copy, then runs the deal package from the project instructions. Use when the user says "run deal kit".
---

# Run Deal Kit

Optional. Use it only if a call recorder is connected (Gong, Zoom, Fathom, Fireflies or similar). Without one, just paste the transcript into the deal chat. The package is the same.

Each deal has its own chat in the Deal Kit project. This skill gets the call in: it finds the meeting, confirms the transcript is complete, saves a cleaned copy in the chat, then hands off to the deal package in the project instructions. It never runs the package on a partial, unconfirmed or wrong-deal transcript.

## Trigger phrases
- "Run deal kit" / "Run deal kit on my latest call" (default: the most recent ended call for this deal)
- "... today's call" / "... yesterday's call" / "... the call before last"
- "... the [demo / pricing / kickoff] call" (a keyword picks between calls on the same day)

The rep may be dictating, so allow loose wording. Everything after "run deal kit" is optional.

## Step 0: Deal context
Look for `deal-context.md` in this chat's files.
- If it exists, use the account name, CRM ids (if any) and the list of processed meetings.
- If not (first run for this deal): use the company name from the chat. If a CRM is connected, search for the account (try spelling variants) and ask ONE multiple-choice question to confirm the account and opportunity. If you can't ask (unattended run), pick the best match, state the assumption at the top of the output and continue. Save what was confirmed to `deal-context.md`: account name and id, opportunity name and id, processed meetings list. Only save what the rep confirmed or the CRM returned.

## Step 1: Find the meeting
- Use the call recorder connector's meeting-list tool, newest first. Keep only meetings that have ended.
- Match to the deal by company name in the title. If titles are vague ("Intro"), compare attendees with the account's contacts and email domain.
- Apply the rep's time hint ("today," "yesterday," a keyword). Default is the most recent ended match.
- Page back up to 3 pages. Then stop and report no match.
- If two or more candidates fit (two calls the same day), ask which one. Otherwise don't ask.

Then three checks:
- **Wrong deal:** if the meeting's company or attendees belong to another account, stop and ask: "This looks like [company]. Wrong chat?"
- **Internal only:** if every attendee is from the rep's own company, skip it and say so.
- **Already processed:** if the meeting id is already in `processed_meetings`, ask: "Already ran this on [date]. Re-run?" On a re-run, update existing drafts instead of creating new ones.

Always state the pick at the top of the output: title, platform, start and end time in the rep's timezone, meeting id.

## Step 2: Pull the transcript and check it's ready
Use the connector's transcript tool for that meeting. Transcripts are large and tool output may be cut off. If a cut-off notice points to a saved copy, use that copy. If there's no full copy, say the transcript is incomplete and stop.

The transcript is READY only if all of these are true:
- at least one recording with speaker lines came back
- there are no more pages to fetch
- the last line is within about 2 minutes of the meeting's end time

If not, say which check failed and stop. Don't run the package.

If the connector returns nothing: check whether the CRM stores call transcripts as a fallback, and say clearly that it's a different source. If neither has it, ask the rep to paste the transcript or notes. A same-day call may simply not be processed yet.

## Step 3: Clean and save
File name: `YYYY-MM-DD_<account>_<short-title>.md` in this chat. If a file already exists for this meeting id, reuse it.

When the raw transcript is saved as a file, use the script:
```
python scripts/clean_transcript.py <raw_file> <output.md> --title "<title>" --meeting-id "<id>" --platform "<platform>" --start "<start>" --end "<end>" --attendees "<a, b, c>" --source "<recorder name>"
```
It merges consecutive lines from the same speaker, drops one-word filler ("Mhm," "Yeah"), removes raw timestamps but keeps a rough time marker per paragraph, and prints the last line's timestamp. If the script fails, or the transcript is only in the tool result, clean it by hand the same way.

Header: title, meeting id, platform, start and end, attendees, source and last-line timestamp.

**Transcription notes:** don't silently fix names. Add a short "Transcription notes" list at the end of the file for obvious errors (a misheard name), with the correction only in the notes.

Then add the meeting to `processed_meetings` (`{id, date, title}`) in `deal-context.md`.

## Step 4: Run the deal package
Work from the saved file, not the raw pull.
1. Produce the Mode 1 deal package exactly as the project instructions define it.
2. If an email provider is connected, save the emails as drafts as the instructions define. Never send.
3. End with the Deal Snapshot.

Ground every claim in the transcript. If something wasn't said, leave it out of emails and summaries.

## Output order
1. One line: the meeting picked (title, time, id) and the source.
2. One line: readiness (complete, or not ready and why).
3. The deal package.
4. **Drafts:** one line per email.
5. **Snapshot changes.**
6. The saved transcript's file name.

## Guardrails
- Never run the package on a transcript that failed the readiness check.
- Never run it on another deal's meeting or an internal-only call.
- Never write to the CRM.
- Never send an email. Drafts only.
- Never guess an email address. Leave the To line blank and flag it.
- State every assumption (meeting choice, account match) in the output.

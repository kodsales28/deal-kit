# Room Banner (deal room header) — on request only

On-request only. Generate ONLY when the rep asks for a room banner, deal room banner, or "the banner" for a deal. It is NOT part of the automatic deal package and must not change any existing output.

## What it is
A buyer-facing header for the top of a deal room (any digital sales room or shared page that accepts HTML): the shared goal, then "The 3 steps we need to align on," one card per step, each with a date, why it matters, and what we need to align on. It is a call to align on the next three steps, not a status recap. The mutual action plan link is a separate button placed below it (template at the end of this file).

## Buyer-safe rules (the buyer's whole team sees this)
- No names (a team or function like "Marketing" or "leadership" is fine), no quotes, no champion inside information, no blame, never "overdue".
- No internal numbers (the buyer's private figures, internal metrics, pricing) unless the buyer agreed to share them in the room.
- Only real dates from the plan or a call. Never invent a date to create urgency.
- Plain partnership language. No game wording.
- Mirror the buyer's own terminology.

## Fields
- {{VALUE_STATEMENT}}: the outcome they want, in their language. Wrap the 1–2 key outcome phrases in <em>…</em> to highlight them in blue. The rep may supply the exact wording; use it verbatim (fix typos only).
- {{STEP1–3}}: the three most important open steps the buyer owns or drives (joint is fine), in date order. Verb first, 3–6 words.
- {{WHY1–3}}: what the step unlocks for them, max 8 words.
- {{ALIGN1–3}}: the specific decisions or inputs we need from them for that step (who, what, when), max 12 words.
- {{DATE1–3}}: "Mon D" (e.g., Nov 9), or "Date to agree".
- {{DATE1–3_CLASS}}: empty for an agreed date (solid navy pill); " tbd" (with leading space) for "Date to agree" (dashed pill).
- {{MAP_LINK}} (button only): link to the action plan in the room, or #.
- {{LOGO_URL}}: a link to your company's logo (white or light version works best on the dark background), or remove the logo line.
- {{COMPANY_NAME}}: your company name, for the logo's alt text.
- Escape & as &amp;.

## Design (keep consistent across deals; change the colors once to match your brand)
Flat navy #0B2545 background (swap for your brand color); your logo at the top; Figtree font (Google Fonts) with Aptos / Segoe UI / Arial fallback; white cards with a light-blue (#5FA8FF) top border; navy number circles; navy date pills (dashed when open); light-blue "WE NEED TO ALIGN ON" box per card; "OUR SHARED GOAL" label above the value statement. No orange, no gradients, no glass effects.

## Output
Return the finished banner HTML in one code block (or as an .html file if that's easier to copy), then the button HTML. Below that, for the rep only: up to 3 bullets on anything sensitive left out, and up to 3 questions that would firm up the value statement or the steps.

## Banner template (replace the {{FIELDS}} only; change nothing else)

```html
<div class="sb">
<style>
@import url("https://fonts.googleapis.com/css2?family=Figtree:wght@400;600;700;800&display=swap");
.sb,.sb *{box-sizing:border-box}
.sb{width:100%;font-family:Figtree,Aptos,"Segoe UI",Arial,sans-serif;-webkit-font-smoothing:antialiased}
.sb p{margin:0}
.sb-card{border-radius:16px;padding:32px 36px 36px;color:#FFFFFF;background:#0B2545;
  display:grid;grid-template-columns:repeat(3,minmax(0,1fr));grid-template-areas:"logo logo logo" "stmt stmt stmt" "head head head" "a1 a2 a3";gap:16px 22px;align-items:stretch}
.sb-logo{grid-area:logo;align-self:center}
.sb-logo img{height:26px;width:auto;display:block}
.sb .sb-stmt{grid-area:stmt;font-size:24px;font-weight:700;line-height:1.35;text-align:center;max-width:900px;justify-self:center;color:#FFFFFF;padding:6px 0 18px;border-bottom:1px solid rgba(255,255,255,.18)}
.sb .sb-stmt em{font-style:normal;color:#5FA8FF}
.sb .sb-goal{display:block;font-size:13px;font-weight:800;letter-spacing:.06em;color:#8FB8EE;margin-bottom:8px}
.sb .sb-head{grid-area:head;text-align:center;font-size:30px;font-weight:800;line-height:1.2;letter-spacing:-.01em;padding:6px 0 10px}
.sb .sb-head span{color:#5FA8FF}
.sb-act{background:#FFFFFF;border-radius:12px;padding:22px 24px 24px;display:flex;flex-direction:column;gap:12px;color:#0B2545;border-top:5px solid #5FA8FF}
.sb-a1{grid-area:a1}.sb-a2{grid-area:a2}.sb-a3{grid-area:a3}
.sb .sb-top{display:flex;justify-content:space-between;align-items:center;gap:8px}
.sb .sb-n{width:36px;height:36px;border-radius:50%;background:#0B2545;color:#FFFFFF;font-size:17px;font-weight:800;display:flex;align-items:center;justify-content:center}
.sb .sb-d{padding:5px 12px;border-radius:999px;background:#0B2545;color:#FFFFFF;font-size:15px;font-weight:700;white-space:nowrap}
.sb .sb-d.tbd{background:#FFFFFF;color:#0B2545;border:1.5px dashed #8FA2BC}
.sb-t{font-size:19px;font-weight:800;line-height:1.3}
.sb-l{font-size:15px;line-height:1.5;color:#33475F}
.sb-l b{font-weight:700;color:#0B2545;margin-right:4px}
.sb .sb-ask{margin-top:auto;background:#EEF4FB;border-radius:8px;padding:10px 12px;font-size:15px;line-height:1.45;color:#0B2545}
.sb .sb-ask b{display:block;font-size:12px;font-weight:800;letter-spacing:.04em;color:#0B4C9C;margin-bottom:2px}
@media (max-width:1050px){.sb-card{gap:12px;padding:20px}.sb-act{padding:16px}.sb-t{font-size:16px}.sb-l,.sb .sb-ask{font-size:13.5px}.sb .sb-head{font-size:24px}.sb .sb-stmt{grid-area:stmt;font-size:24px;font-weight:700;line-height:1.35;text-align:center;max-width:900px;justify-self:center;color:#FFFFFF;padding:6px 0 18px;border-bottom:1px solid rgba(255,255,255,.18)}
.sb .sb-stmt em{font-style:normal;color:#5FA8FF}
.sb .sb-goal{display:block;font-size:13px;font-weight:800;letter-spacing:.06em;color:#8FB8EE;margin-bottom:8px}}
@media (max-width:700px){.sb-card{grid-template-columns:1fr;grid-template-areas:"logo" "stmt" "head" "a1" "a2" "a3"}}
</style>
<div class="sb-card">
  <div class="sb-logo"><img src="{{LOGO_URL}}" alt="{{COMPANY_NAME}}"></div>
  <p class="sb-stmt"><span class="sb-goal">OUR SHARED GOAL</span>{{VALUE_STATEMENT}}</p>
  <p class="sb-head">The <span>3 steps</span> we need to align on</p>
  <div class="sb-act sb-a1"><div class="sb-top"><p class="sb-n">1</p><p class="sb-d{{DATE1_CLASS}}">{{DATE1}}</p></div><p class="sb-t">{{STEP1}}</p><p class="sb-l"><b>Why it matters:</b>{{WHY1}}</p><p class="sb-ask"><b>WE NEED TO ALIGN ON</b>{{ALIGN1}}</p></div>
  <div class="sb-act sb-a2"><div class="sb-top"><p class="sb-n">2</p><p class="sb-d{{DATE2_CLASS}}">{{DATE2}}</p></div><p class="sb-t">{{STEP2}}</p><p class="sb-l"><b>Why it matters:</b>{{WHY2}}</p><p class="sb-ask"><b>WE NEED TO ALIGN ON</b>{{ALIGN2}}</p></div>
  <div class="sb-act sb-a3"><div class="sb-top"><p class="sb-n">3</p><p class="sb-d{{DATE3_CLASS}}">{{DATE3}}</p></div><p class="sb-t">{{STEP3}}</p><p class="sb-l"><b>Why it matters:</b>{{WHY3}}</p><p class="sb-ask"><b>WE NEED TO ALIGN ON</b>{{ALIGN3}}</p></div>
</div>
</div>

```

## Mutual action plan button (separate element, placed below the banner)

```html
<div class="sm">
<style>
@import url("https://fonts.googleapis.com/css2?family=Figtree:wght@400;600;700&display=swap");
.sm,.sm *{box-sizing:border-box}
.sm{width:100%;font-family:Figtree,Aptos,"Segoe UI",Arial,sans-serif;-webkit-font-smoothing:antialiased}
.sm-link{display:flex;align-items:center;justify-content:space-between;gap:16px;border-radius:12px;padding:16px 20px;
  background:#FFFFFF;border:1px solid #C8D4E5;color:#0B2545 !important;text-decoration:none !important}
.sm-link:hover{background:#F2F5FA}
.sm-k{display:block;font-size:13px;font-weight:700;color:#33475F;margin-bottom:2px}
.sm-t{display:block;font-size:18px;font-weight:700;line-height:1.25}
.sm-a{font-size:22px;font-weight:700;color:#0B2545}
</style>
<a class="sm-link" href="#" target="_top"><span><span class="sm-k">Mutual action plan</span><span class="sm-t">See the full plan</span></span><span class="sm-a">&rarr;</span></a>
</div>
```

## Example (fictional)
- VALUE_STATEMENT: Give advisors and managers back <em>hours every week</em> and a <em>forecast leadership can trust</em>.
- Step 1 (Mar 10): Confirm the manager workflow / Proof it fits how Monday reviews run / Must-see workflows and who signs off on fit
- Step 2 (Date to agree): Complete the IT and security review / Clear path to approval without surprises / Review owner, required documents and a target date
- Step 3 (Date to agree): Build the business case together / A confident decision for leadership / Key inputs, who reviews it and a leadership review date

---
name: founder-email
description: Turn a founder's name and email into a researched, personalized cold email for a job, saved as a Gmail draft with Prakhar's CV attached and his links in the footer. Never sends. Use whenever the user gives a founder/CEO/CTO/hiring manager name with an email (one or many) and wants a mail drafted, e.g. "draft for Himanshu himanshu@gooseworks.ai", "in founders ko mail draft kar do", "cold email draft", "cc co-founder".
---

# Founder email drafter

The user gives a name and an email (sometimes a co-founder to CC, a role, or a job link). You research the company for a few minutes, write a short email that sounds like Prakhar typed it himself, and save it as a **Gmail draft** with his CV attached. You never send anything.

Read `profile.md` once per session. It's the only source of facts about Prakhar. Never invent a project, number, mutual friend, or "I've been using your product" story.

## Input

Accept anything like:

```
Himanshu himanshu@gooseworks.ai
Himanshu himanshu@gooseworks.ai, cc shiv@gooseworks.ai, Founding Engineer
Alok alok@hellocozmo.ai https://jobs.ashbyhq.com/cozmo/...
```

One per line for batches. The company is the email's domain unless the user says otherwise. If a co-founder email is given, put it in CC. If the user gives a role or job link, use it as is.

## Steps for each person

### 1. Check it's not a repeat

Search Gmail sent mail: `in:sent (to:{email} OR cc:{email})`, then `in:sent {domain}`. If there's an earlier mail to this person or company, don't draft. Tell the user the date and subject of the earlier mail, and ask whether to write a follow-up instead. A generic domain like gmail.com only needs the exact-address check.

### 2. Research (keep it to about 5 lookups)

Find out, in this order:
1. **What they build**: fetch the homepage (the domain from the email), plus /about if the homepage is thin. One plain sentence on what the product does and who it's for.
2. **Open roles**: look for a careers or jobs page (`/careers`, `/jobs`, `jobs.ashbyhq.com/{company}`, `boards.greenhouse.io/{company}`, `jobs.lever.co/{company}`, `ycombinator.com/companies/{company}/jobs`). Note the AI/engineering role that fits best, and whether it's remote, which countries it's open to, and whether it's onsite.
3. **Something recent or specific**: a launch, changelog entry, blog post, funding news, YC batch, or the founder's own post on X/LinkedIn. Search `"{company}" {founder name}` and `"{company}" launch OR raises OR YC`.
4. **The founder**: their role (CEO/CTO) and background, in one line. Only use it in the email if it's useful.

Stop as soon as you have one real hook. If you find nothing specific after 5 lookups, use the product itself ("a context layer for marketing agents") or a line from the JD. Never make up a hook.

**Location check:** if the role says US-only work authorization, onsite-only in a country where he can't get a visa easily, or India-office only, don't draft. Tell the user why in one line. Remote-global, APJ, EU, or "will sponsor/relocate" are fine.

### 3. Pick the proof

Use the mapping in `profile.md` → "Which proof for which company". Pick **2 or at most 3** proof points that match what this company builds. Always include Carrerlift's 40,000+ users unless it really doesn't fit. Don't list everything.

### 4. Write the email

**Subject** (his standing format): `{Role} at {Company} | Prakhar, IIT Guwahati`
- No open role found: use the closest real title for what they'd need, like `AI Engineer at {Company} | Prakhar, IIT Guwahati`.

**Body: 90 to 150 words, plain sentences, in this order.**

1. `Hi {first name},`
2. **Hook (1 to 2 sentences).** What you saw (the role, a launch, what they build), plus one honest line on why it clicks with something he's actually done. Start with what you saw, never with "I".
3. **Who (1 sentence).** "I'm Prakhar, an AI engineer from IIT Guwahati." Then the strongest matching proof.
4. **Proof (1 to 3 sentences).** The picked proof points, with numbers. Written as sentences, not bullets.
5. **Location + ask (1 to 2 sentences).** Say plainly what he's open to: "I'm in India and happy to work remote on US hours, or relocate." Use onsite only if the role is onsite and that place is realistic. Then mention the CV ("CV attached.") and make one small ask ("Open to a quick chat this week?").
6. `Thanks,` then `Prakhar`
7. Footer line: `Portfolio · GitHub · LinkedIn · X`, each one hyperlinked (the HTML version) and written out with its URL (the plain-text version).

### 5. Make it sound human

Follow `references/human-voice.md`. The non-negotiables:
- No em dashes (—). No "I hope this finds you well", "I came across", "passionate", "excited", "thrilled", "leverage", "align", "great fit", "I look forward to hearing from you", "Best regards".
- Use contractions (I'm, I've, didn't). Mix short and long sentences. One specific detail beats three adjectives.
- Every email must be different. If you swap the company name and the email still works, the hook is too generic. Rewrite it.
- No bold, no bullets, no emojis in the body.

Then save the subject and body to a temp file and run:

```bash
python3 {skill_dir}/scripts/humanize_check.py /tmp/draft.txt --channel email
```

Fix every FAIL. Fix WARNs unless they're on purpose. Then read it once as the founder would and cut anything that doesn't help.

### 6. Save as a Gmail draft (never send)

Use the Gmail `create_draft` tool with:
- `to`: the founder. `cc`: the co-founder if given.
- `subject`: from step 4.
- `body`: the plain-text version, with the footer URLs written out.
- `htmlBody`: the same text in simple `<p>` paragraphs, with the footer as links:
  `<a href="https://www.prakharpandey.dev">Portfolio</a> · <a href="https://github.com/prakhar1605">GitHub</a> · <a href="https://www.linkedin.com/in/prakhar-pandey-56267a2a2/">LinkedIn</a> · <a href="https://x.com/PRAKHARPANDEY31">X</a>`
  Carrerlift in the body links to https://carrerlift.in.
- `attachments`: the CV at `{skill_dir}/assets/Prakhar_Pandey.pdf`. Get its hash with `sha256sum`, then pass the content as a file reference `sha256:{hash}:{absolute path}`, with filename `Prakhar_Pandey.pdf` and mimeType `application/pdf`. If the user gave a newer CV in the chat, use that one instead.

If the CV file isn't reachable, still create the draft, change "CV attached." to "Happy to send my CV.", and tell the user.

**Never call send_message.** Drafts only, even if the user says "bhej do" in passing. Ask once to confirm before sending anything.

### 7. Report back

One short line per person: company, who it's to (and CC), the hook used in under 8 words, and the draft link. If anything was skipped, say why in one line (already emailed, US-only, no email domain).

## Batches

- Do the research and drafting one person at a time. Don't reuse a hook or proof wording across companies in the same batch.
- For 5 or more people, draft the first one and show its full text in chat, then continue with the rest without waiting (they're only drafts, and he can delete any). If he asks for changes, apply them to the rest and offer to redo the drafts already made.
- At the end, give a table: Company | To | CC | Role | Hook | Draft.

## Files

- `profile.md`: facts, links, proof bank, and which proof to use for which company. Update it when the CV changes.
- `references/human-voice.md`: the anti-AI writing rules, with a before/after.
- `references/examples.md`: good emails in his format, plus what made them work.
- `scripts/humanize_check.py`: lints a draft for AI tells.
- `assets/Prakhar_Pandey.pdf`: the CV that gets attached. Replace the file to update it, keeping the name.

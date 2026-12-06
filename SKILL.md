---
name: founder-email
description: Turn a founder's name and email into a researched, personalized cold email for a job, saved as a Gmail draft with Prakhar's CV attached and his links in the footer. Never sends. Use whenever the user gives a founder/CEO/CTO/hiring manager name with an email (one or many) and wants a mail drafted, e.g. "draft for Himanshu himanshu@gooseworks.ai", "in founders ko mail draft kar do", "cold email draft", "cc co-founder".
---

# Founder email drafter

The user gives a name and an email (sometimes a co-founder to CC, a role, or a job link). You research the company for a few minutes, write a short email that sounds like Prakhar typed it himself, and save it as a **Gmail draft** with his CV attached. You never send anything.

Read `profile.md` once per session. It's the only source of facts about Prakhar. Every number in the email must appear in `profile.md` exactly as written. Ignore numbers from memory, older chats, or his old sent mails. If they disagree with `profile.md`, `profile.md` wins, because it matches the attached CV. Never invent a project, number, mutual friend, or "I've been using your product" story.

**Two rules that matter most:**
1. **Short.** 60 to 100 words in the body (greeting, sign-off and footer don't count). Hard cap 110. A founder reads it on a phone in 15 seconds.
2. **Right CV.** There are two CVs in this skill's `assets/`: the Job CV (default) and the Research CV. `profile.md` → "Which CV to attach" says which one to use, and lists both fingerprints. Never attach a CV found anywhere else (Gmail, Drive, old chats), even if it has the same name. See step 6.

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

Use the mapping in `profile.md` → "Which proof for which company". Pick **exactly 2**: the one that best matches what this company builds, plus Carrerlift's 50,000+ users. For research-type companies (Research CV), use a research proof (the NeurIPS paper, GRPO or RAIVN) as the second one instead of Carrerlift's user count. Use one number per proof. If the hook already used a proof point (say RAIVN), that counts as one of the two. Don't stack a third.

### 4. Write the email

**Subject** (his standing format): `{Role} at {Company} | Prakhar, IIT Guwahati`
- No open role found: use the closest real title for what they'd need, like `AI Engineer at {Company} | Prakhar, IIT Guwahati`.

**Body: 60 to 100 words, three short paragraphs, nothing else.**

1. `Hi {first name},`
2. **Paragraph 1, hook (2 sentences, under 40 words).** What you saw (the role, a launch, what they build), then one line tying it to the matching proof. Start with what you saw, never with "I". Don't explain their product back to them in detail, since they built it.
3. **Paragraph 2, who + proof (2 sentences, under 35 words).** "I'm Prakhar, an AI engineer from IIT Guwahati." Then the second proof point, usually Carrerlift with 50,000+ users.
4. **Paragraph 3, location + CV + ask (1 to 2 sentences, under 25 words).** For example: "I'm in India, happy to work remote on your hours or relocate. CV attached. Quick chat this week?" Mention onsite only if the role is onsite and the place is realistic.
5. `Thanks,` then `Prakhar`
6. Footer line: `Portfolio · GitHub · LinkedIn · X`, each one hyperlinked (the HTML version) and written out with its URL (the plain-text version).

**Cutting list.** If you're over 100 words, cut in this order: the second clause of the hook, any explanation of how their product works, adjectives, "also", the second sentence of the ask. Never cut the location line or the CV mention.

### 5. Make it sound human

Follow `references/human-voice.md`. The non-negotiables:
- No em dashes (—). No "I hope this finds you well", "I came across", "passionate", "excited", "thrilled", "leverage", "align", "great fit", "I look forward to hearing from you", "Best regards".
- Use contractions (I'm, I've, didn't). Mix short and long sentences. One specific detail beats three adjectives.
- Every email must be different. If you swap the company name and the email still works, the hook is too generic. Rewrite it.
- No bold, no bullets, no emojis in the body.

Then save the subject and body to a temp file and run:

```bash
python3 {skill_dir}/scripts/humanize_check.py /tmp/draft.txt --channel founder --profile {skill_dir}/profile.md
```

Leave the greeting, sign-off and footer out of the file. Fix every FAIL, including the word count. Fix WARNs unless they're on purpose. Then read it once as the founder would and cut anything that doesn't help.

### 6. Save as a Gmail draft (never send)

Use the Gmail `create_draft` tool with:
- `to`: the founder. `cc`: the co-founder if given.
- `subject`: from step 4.
- `body`: the plain-text version, with the footer URLs written out.
- `htmlBody`: the same text in simple `<p>` paragraphs, with the footer as links:
  `<a href="https://www.prakharpandey.dev">Portfolio</a> · <a href="https://github.com/prakhar1605">GitHub</a> · <a href="https://www.linkedin.com/in/prakhar-pandey-56267a2a2/">LinkedIn</a> · <a href="https://x.com/PRAKHARPANDEY31">X</a>`
  Carrerlift in the body links to https://carrerlift.in.
- `attachments`: one CV from this skill, picked with `profile.md` → "Which CV to attach", then found and checked like this:
  1. Find it: `find / -path "*founder-email*/assets/Prakhar_Pandey*.pdf" 2>/dev/null`. The skill folder may be mounted somewhere like `/mnt/skills/...` or `~/.claude/skills/...`, so don't assume the path.
  2. Check it: `sha256sum` must equal that CV's fingerprint in `profile.md`. If it doesn't match, it's the wrong file. Don't use it.
  3. Attach it as a file reference: content `sha256:{hash}:{absolute path}`, filename `Prakhar_Pandey.pdf` for both (so the founder sees a clean name), mimeType `application/pdf`.
  - If the user uploads a new CV in this chat, use that one for this session, and tell them to update the skill's `assets/` and fingerprint.
  - **Never search Gmail, Drive, or the computer for "a CV" to attach.** Old CVs with the same filename exist there, and they have outdated numbers.
  - If the right CV can't be found or doesn't match, create the draft without an attachment, write "Happy to send my CV." instead of "CV attached.", and say clearly in the report: "CV NOT attached, skill file missing."
- After creating the draft, verify it: call `download_gmail_attachment` with the draft's messageId and filename `?`. The error it returns lists the attachments with their sizes. The size must match that CV's size in `profile.md`. If it doesn't, say so in the report.

**Never call send_message.** Drafts only, even if the user says "bhej do" in passing. Ask once to confirm before sending anything.

### 7. Report back

One short line per person: company, who it's to (and CC), the hook used in under 8 words, which CV (Job/Research) and why, and the draft link. If anything was skipped, say why in one line (already emailed, US-only, no email domain).

## Batches

- Do the research and drafting one person at a time. Don't reuse a hook or proof wording across companies in the same batch.
- For 5 or more people, draft the first one and show its full text in chat, then continue with the rest without waiting (they're only drafts, and he can delete any). If he asks for changes, apply them to the rest and offer to redo the drafts already made.
- At the end, give a table: Company | To | CC | Role | Hook | Draft.

## Files

- `profile.md`: facts, links, proof bank, and which proof to use for which company. Update it when the CV changes.
- `references/human-voice.md`: the anti-AI writing rules, with a before/after.
- `references/examples.md`: good emails in his format, plus what made them work.
- `scripts/humanize_check.py`: lints a draft for AI tells.
- `assets/Prakhar_Pandey.pdf`: Job CV (default). `assets/Prakhar_Pandey_Research.pdf`: Research CV. Replace a file to update it, keeping the name, and update its fingerprint in `profile.md`.

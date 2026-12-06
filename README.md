# founder-email

A Claude skill that turns a founder's name and email into a researched, personalized job cold email, saved as a **Gmail draft** with your CV attached and your links in the footer. It never sends.

```
Himanshu himanshu@gooseworks.ai, cc shiv@gooseworks.ai
Alok alok@hellocozmo.ai https://jobs.ashbyhq.com/...
```

For each person it:

1. Checks Gmail Sent, so nobody gets mailed twice
2. Researches the company: what they build, open roles and location rules, something recent
3. Picks the 2 or 3 proof points that fit that company
4. Writes 90 to 150 words in the format `{Role} at {Company} | Name, School`
5. Lints the draft for AI tells (`scripts/humanize_check.py`) and rewrites until it reads human
6. Creates the Gmail draft (to, cc, plain + HTML body, CV attached)

## Setup

1. Copy this folder to `~/.claude/skills/founder-email/` (Claude Code), or zip it and upload it as a skill in the Claude app.
2. Put your CVs in `assets/`: `Prakhar_Pandey.pdf` (job, default) and `Prakhar_Pandey_Research.pdf` (research labs, evals, professors). Then put each file's sha256 and size in `profile.md`.
3. Edit `profile.md` with your own facts, links, and the "which proof for which company" table.
4. Connect Gmail so drafts can be created.

## Layout

```
SKILL.md                    the workflow
profile.md                  facts, links, proof bank, proof-to-company map
references/human-voice.md   anti-AI writing rules
references/examples.md      good emails in this format
scripts/humanize_check.py   draft linter
assets/                     job CV + research CV
```

MIT licensed.

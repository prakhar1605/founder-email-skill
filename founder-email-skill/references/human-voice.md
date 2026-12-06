# Writing like a human

> In this skill the subject line is fixed: `{Role} at {Company} | Prakhar, IIT Guwahati`. Ignore the lowercase-subject advice below. The example email also uses a shorter sign-off and footer than this skill does, so follow SKILL.md for those.

AI-written outreach is easy to spot: same rhythm in every sentence, the same 40 words, praise that could fit any company, and a weird mix of stiff and eager. Founders get dozens of these a day and delete them in a second. This file is about how not to be one of them.

## The tests (run all three on every draft)

1. **Read-aloud test.** Read it as if you're saying it to the founder at a meetup. Anything you'd never say out loud ("I am reaching out to express my interest") goes.
2. **Swap test.** Replace the company name with a competitor's. If the email still works, the hook is fake. Rewrite it.
3. **Two-minute test.** Could a busy, smart engineer have typed this in two minutes? Polished, symmetric, every-sentence-the-same-length writing fails. Slightly rough and specific passes.

## What makes text read as AI

**Words and phrases.** The checker flags these. Don't use them:

- Openers: "I hope this email finds you well", "I hope you're doing well", "I came across your profile/company", "I am writing to", "I wanted to reach out", "My name is X and I", "Allow me to introduce myself"
- Eager words: passionate, excited, thrilled, eager, keen interest, love the opportunity, dream company, would be honored
- Corporate filler: leverage, utilize, synergy, robust, seamless, cutting-edge, state-of-the-art, innovative, dynamic, fast-paced, results-driven, detail-oriented, team player, value-add, align/aligns with, resonate(s) with, spearhead, drive impact, best-in-class, world-class, game-changer, revolutionize
- AI favorites: delve, tapestry, testament, realm, landscape, navigate (the landscape), journey, embark, unlock, elevate, empower, foster, harness, pivotal, crucial, paramount, intricate, nuanced, multifaceted, holistic, meticulous, comprehensive, furthermore, moreover, additionally, in conclusion, notably, it's worth noting
- Closers: "I look forward to hearing from you", "Looking forward to your response", "Please find attached", "Thank you for your time and consideration", "Please don't hesitate to reach out", "at your earliest convenience", "Best regards" followed by a full signature block
- Flattery templates: "I've been following your work", "I'm a huge fan", "impressive work", "your incredible team", "truly inspiring"

**Structures.** Watch for these too:

- Em dashes (—). The single biggest tell right now. Use a comma, a period, or "and".
- "It's not just X, it's Y" and "not only X but also Y".
- Groups of three adjectives ("fast, scalable, and reliable").
- Every sentence starting with "I".
- Every sentence the same medium length.
- A colon before a reveal ("Here's the thing: ...").
- Rhetorical questions as hooks ("Ever wondered why agents fail?").
- Bold text, headers, emojis, exclamation marks.
- Summing up at the end what was already said.
- Hedging stacks ("I believe I could potentially contribute").
- Semicolons in an email.

## What makes text read as human

- **One specific detail only an insider would notice.** A changelog line, a weird JD requirement, a bug you hit using their product, a design choice in their API.
- **An opinion.** "Yours is a lot cleaner than what we hacked together" is human. "Your platform is impressive" isn't.
- **Contractions.** I'm, I've, didn't, that's, you're.
- **Uneven rhythm.** A short sentence. Then a longer one that carries the actual detail and maybe runs a little long. Then short again.
- **Plain verbs.** built, shipped, broke, fixed, moved, cut, ran, wrote.
- **Numbers instead of adjectives.** "50k users", "9s to 1.2s", "1,383 runs".
- **Starting a sentence with "And" or "But"** now and then.
- **Small casualness.** "Saw", "Noticed", "Quick one", lowercase subject. Keep it to one or two per email. Overdone, it reads as fake.
- **A plain sign-off.** Just the first name, plus a link on the next line.

## Before and after

**Before (AI):**

> Subject: Exciting Opportunity: Passionate AI Engineer Eager to Contribute!
>
> Dear Hiring Team,
>
> I hope this email finds you well. I came across your company and was truly inspired by your innovative approach to revolutionizing the AI landscape. As a passionate AI engineer with a proven track record of building robust, scalable solutions, I believe I would be a great fit for your dynamic team.
>
> I would love the opportunity to discuss how my skills align with your needs. I look forward to hearing from you.
>
> Best regards,
> Prakhar Pandey

**After (human):**

> Subject: agent tool-loading at ledgerly
>
> Hi Maya,
>
> Saw the post about Ledgerly agents now pulling tools on demand instead of loading all 40 up front. I built almost the same thing at Rowboat (YC S24), skill and tool loading for their desktop agent, so the context-bloat problem is very familiar.
>
> I'm an AI engineer from IIT Guwahati. I also built CareerLift, an AI job-matching product with 50k+ users.
>
> Noticed you're hiring an agent engineer. I'm in India and work remote on US hours. Worth a 15 min chat?
>
> Prakhar
> prakharpandey.dev

(Ledgerly and Maya are made up. A real email uses a real detail you checked.)

Why the second one works: the first line proves research, the second ties it to real work, there's one product with a number, location comes up front, the ask is small, and there's no filler. It's 84 words.

## Fixing a draft that sounds like AI

1. Delete the first sentence. It's usually throat-clearing.
2. Delete every adjective that isn't a number or a fact.
3. Change every "I am / I have / I would" to a contraction.
4. Find the most generic sentence and replace it with a specific one, or cut it.
5. Read it aloud. Split any sentence you run out of breath on.
6. Run `scripts/humanize_check.py`.

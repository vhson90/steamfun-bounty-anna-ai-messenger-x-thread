# Introducing Anna AI Messenger (`@annaos_ai`) — Original X Thread & Visual Asset Kit

An original English X (Twitter) thread and custom visual diagram kit introducing **Anna** ([annaos.ai](https://annaos.ai/)), the AI-native messenger built by **Causis Research** ([causisresearch.com](https://causisresearch.com/)).

## What's Included

| File | Purpose |
| --- | --- |
| [`THREAD.md`](./THREAD.md) | 7-post English X thread (strictly verified `<= 280` chars/post) |
| [`CREATIVE_APPROACH.md`](./CREATIVE_APPROACH.md) | Summary of narrative structure, positioning, and visual design choices |
| [`assets/01-fragmented-ai-vs-anna.png`](./assets/01-fragmented-ai-vs-anna.png) | 1600×900 side-by-side comparison graphic (Fragmented AI Tabs vs. Anna Messenger) |
| [`assets/02-how-anna-works-flow.png`](./assets/02-how-anna-works-flow.png) | 1600×900 3-step workflow diagram (*Goal → AI Colleagues → Human Approval*) |
| [`assets/03-anna-editorial-hero.png`](./assets/03-anna-editorial-hero.png) | Minimalist editorial cover artwork |
| [`assets/01-fragmented-ai-vs-anna.svg`](./assets/01-fragmented-ai-vs-anna.svg) & [`assets/02-how-anna-works-flow.svg`](./assets/02-how-anna-works-flow.svg) | Editable vector sources |
| [`tests/verify-thread.test.mjs`](./tests/verify-thread.test.mjs) | Automated compliance & character-limit verification suite |

## Visual Previews

### 1. Fragmented AI Stack vs. Anna AI-Native Messenger
![Fragmented AI vs Anna](./assets/01-fragmented-ai-vs-anna.png)

### 2. How Anna Works (3-Step Human-in-the-Loop Flow)
![How Anna Works](./assets/02-how-anna-works-flow.png)

## Fact-Check & Compliance Verification
Every claim in [`THREAD.md`](./THREAD.md) was verified strictly against official sources:
- **Official Product & Waitlist:** [https://annaos.ai/](https://annaos.ai/)
- **Research Lab:** [https://causisresearch.com/](https://causisresearch.com/)
- **Private Preview Transparency:** Explicitly states Anna is in private preview with selected testers, does **not** claim hands-on usage, and does **not** overstate future roadmap features.
- **Competition Disclosure:** Includes explicit bounty disclosure and X Paid Partnership reminder.

## Run Automated Compliance Tests
```bash
node --test tests/verify-thread.test.mjs
```

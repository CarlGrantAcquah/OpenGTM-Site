# OpenGTM Distribution & Copy Playbook

## Weekly Rhythm
- **Daily (blog-adapted posts):** Copy from the newest folder in `social-queue/`.
- **1-2x per week (founder / build-in-public story):** Share why you started OpenGTM, real bugs fixed, or live test numbers (`founder-story/` + `build-in-public/`).

## Quick Copy Links (Browser or Phone)
- Daily blog-adapted posts: https://github.com/CarlGrantAcquah/OpenGTM-Site/tree/main/social-queue
- Build-in-public notes: https://github.com/CarlGrantAcquah/OpenGTM-Site/tree/main/build-in-public
- Reusable founder story: https://github.com/CarlGrantAcquah/OpenGTM-Site/tree/main/founder-story

## Always-Latest Mac Terminal Commands (Auto-picks newest date)
- LinkedIn: `cd /Users/user/CarlClaudeCode/OpenGTM-Site && git pull && cat "social-queue/$(ls social-queue | sort | tail -n 1)/linkedin-post.txt" | pbcopy`
- X / Twitter: `cd /Users/user/CarlClaudeCode/OpenGTM-Site && git pull && cat "social-queue/$(ls social-queue | sort | tail -n 1)/x-thread.txt" | pbcopy`
- Reddit: `cd /Users/user/CarlClaudeCode/OpenGTM-Site && git pull && cat "social-queue/$(ls social-queue | sort | tail -n 1)/reddit-post.txt" | pbcopy`
- Hacker News: `cd /Users/user/CarlClaudeCode/OpenGTM-Site && git pull && cat "social-queue/$(ls social-queue | sort | tail -n 1)/hn-note.txt" | pbcopy`
- Founder Story (Reddit): `cd /Users/user/CarlClaudeCode/OpenGTM-Site && git pull && cat founder-story/reddit-founder-story.txt | pbcopy`

## Target Platforms Checklist
1. **X / Twitter** — daily value thread + 1-2x/week founder update + demo clip
2. **LinkedIn** — daily practical takeaway + 1-2x/week founder story
3. **Reddit** — `r/SideProject`, `r/opensource`, `r/selfhosted`, `r/coldemail`, `r/SaaS` (lead with story & lessons, never hard-sell)
4. **Hacker News** — `Show HN` once account is slightly warmed up (`news.ycombinator.com`)
5. **Dev.to & Hashnode** — cross-post daily blog posts with canonical URL set to `https://opengtm.online/blog/posts/...`
6. **AlternativeTo.net** — submit OpenGTM as a free MIT alternative to Explee, Instantly, and Smartlead
7. **GitHub `awesome-*` lists** — open short PRs adding OpenGTM to relevant open-source marketing / outbound / self-hosted lists
8. **AI Agent Marketplaces** — evaluate Agensi.io (confirm Ghana payout support or list a free skill funnel back to `opengtm.online`)

# OpenGTM-Site (Landing Page, Daily SEO Blog & Social Queues)

Dedicated GitHub Pages repo containing:
- `index.html` — Landing page ($2 micro-credit waitlist, GitHub repo CTA, Sponsor button).
- `blog/` — Daily 2-stage Value-Add SEO blog posts + index.
- `social-queue/YYYY-MM-DD/` — Daily blog adaptations for X, LinkedIn, Reddit, and Hacker News.
- `build-in-public/YYYY-MM-DD/` — Daily founder journey posts for X, LinkedIn, and Reddit.
- `docs/GBP_SETUP.md` — Reusable Google Business Profile blueprint.

## Setup (3 Minutes)
1. Push this folder to a public GitHub repo (e.g., `OpenGTM-Site`).
2. Open **Settings -> Pages -> Deploy from branch (`main` / root)**.
3. Add `GROQ_API_KEY` under **Settings -> Secrets and variables -> Actions**.
4. Test under **Actions -> Daily OpenGTM Blog & Social Queue -> Run workflow**.
5. Replace `YOUR_GITHUB_USERNAME` and `YOUR_EMAIL@example.com` in `index.html` and `scripts/generate_daily_content.py`.

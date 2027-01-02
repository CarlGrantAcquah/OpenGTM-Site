#!/usr/bin/env python3
import os, re, json, datetime, urllib.request, urllib.error

GROQ_KEY = os.environ.get("GROQ_API_KEY", "").strip()
SERPER_KEY = os.environ.get("SERPER_API_KEY", "").strip()
GROQ_MODELS = [
    os.environ.get("GROQ_MODEL", "openai/gpt-oss-120b"),
    "llama-3.3-70b-versatile",
    "llama-3.1-8b-instant",
]
UA = "Mozilla/5.0 (compatible; OpenGTM-Bot/1.0)"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOW_UTC = datetime.datetime.now(datetime.timezone.utc)
TODAY = NOW_UTC.strftime("%Y-%m-%d")

TOPICS = [
    "Best open source alternatives to Clay, Explee, and Apollo for solo founders",
    "How to run B2B lead discovery and email verification locally with zero SaaS fees",
    "How to verify cold email addresses without paying for expensive SaaS tools",
    "Why personal Gmail accounts throttle cold outreach and safe daily limits",
    "How to handle cold email replies with AI without hallucinating pricing or links",
    "Open-source alternatives to Explee for solo founders and small agencies",
    "DNS MX vs SMTP verification: what actually lowers bounce rate",
    "How to write a Day-5 cold email follow-up that gets replies without being pushy",
    "Natural-language unsubscribe detection: protecting sender reputation automatically",
    "Building a local-first B2B outbound engine with Python and SQLite",
    "Round-robin email sending across two mailboxes: setup and safety rules",
    "Why invented email patterns like info@ and sales@ hurt cold email deliverability",
]

BUILD_IN_PUBLIC_ANGLES = [
    "Why I refused a $30 card wall for free credits and built OpenGTM locally instead",
    "Fixing a 4-space indentation bug that quietly threw away 90 percent of search leads",
    "Why I replaced exact-word unsubscribe checks with Groq AI sentiment analysis",
    "Building a Resource Vault so AI replies flag missing links instead of inventing pricing",
    "Testing a 50-lead repeat-until-target loop live and hitting the safe Gmail cap guard",
    "Keeping our private working OpenGTM separate from the clean MIT open-source repo",
]

def serper_research(query):
    if not SERPER_KEY:
        return "No live SERP key provided; rely on general operational best practices without inventing stats."
    try:
        req = urllib.request.Request(
            "https://google.serper.dev/search",
            data=json.dumps({"q": query, "num": 6}).encode("utf-8"),
            headers={"X-API-KEY": SERPER_KEY, "Content-Type": "application/json", "User-Agent": UA},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        lines = []
        organic = data.get("organic", [])[:5]
        if organic:
            lines.append("Top-ranking pages:")
            for o in organic:
                lines.append("- " + str(o.get("title", "")) + ": " + str(o.get("snippet", "")))
        paa = data.get("peopleAlsoAsk", [])[:5]
        if paa:
            lines.append("People Also Ask:")
            for q in paa:
                lines.append("- " + str(q.get("question", "")))
        rel = data.get("relatedSearches", [])[:6]
        if rel:
            lines.append("Related keywords: " + ", ".join(str(r.get("query", "")) for r in rel))
        return "\n".join(lines) if lines else "No SERP items returned."
    except Exception as e:
        print("SERPER_WARN:", e)
        return "SERP lookup unavailable for this run."

def groq_call(prompt, max_tokens=2000, json_mode=False):
    import re as _re, time as _time, json as _json, urllib.request as _ur, urllib.error as _ue
    api_key = os.environ["GROQ_API_KEY"].strip()
    models = ["openai/gpt-oss-120b"]
    last_err = None
    for model in models:
        for attempt in range(6):
            body = {
                "model": model,
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.4,
                "max_tokens": max_tokens,
            }
            if json_mode and "json" in prompt.lower():
                body["response_format"] = {"type": "json_object"}
            req = _ur.Request(
                "https://api.groq.com/openai/v1/chat/completions",
                data=_json.dumps(body).encode("utf-8"),
                headers={
                    "Authorization": "Bearer " + api_key,
                    "Content-Type": "application/json",
                    "User-Agent": "Mozilla/5.0 (compatible; OpenGTM-Bot/1.0)",
                },
                method="POST",
            )
            try:
                with _ur.urlopen(req, timeout=90) as resp:
                    data = _json.loads(resp.read().decode("utf-8"))
                out = data["choices"][0]["message"]["content"]
                _time.sleep(2)
                return out
            except _ue.HTTPError as e:
                err_txt = e.read().decode("utf-8", errors="replace")
                last_err = f"{model} HTTP {e.code}: {err_txt[:300]}"
                print("GROQ_RETRY:", last_err, flush=True)
                if e.code == 429:
                    m = _re.search(r"try again in ([0-9.]+)s", err_txt)
                    wait = (float(m.group(1)) + 2.5) if m else 18.0
                    print(f"GROQ_WAIT: sleeping {wait:.1f}s (attempt {attempt + 1}/6)", flush=True)
                    _time.sleep(wait)
                    continue
                if e.code >= 500:
                    _time.sleep(5)
                    continue
                break
            except Exception as e:
                last_err = f"{model} {e}"
                print("GROQ_RETRY:", last_err, flush=True)
                _time.sleep(4)
    raise RuntimeError("All Groq models failed: " + str(last_err))



def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:60]

def main():
    day_idx = NOW_UTC.timetuple().tm_yday
    topic = TOPICS[day_idx % len(TOPICS)]
    bip_angle = BUILD_IN_PUBLIC_ANGLES[day_idx % len(BUILD_IN_PUBLIC_ANGLES)]
    slug = slugify(topic)
    site_url = os.environ.get("SITE_BASE_URL", "https://opengtm.online")
    post_url = site_url.rstrip("/") + "/blog/posts/" + slug + ".html"

    # LIVE SERP / COMPETITOR / KEYWORD RESEARCH (via Serper)
    serp_notes = serper_research(topic)

    # STAGE 1: Operational Intelligence & Fact Brief
    brief = groq_call(
        "You are a B2B outbound and SEO researcher. Prepare an honest, evidence-grounded brief to outrank current page-1 results for: "
        + topic
        + "\n\nLIVE GOOGLE SERP DATA:\n" + serp_notes
        + "\n\nInclude: (1) primary search intent & target keywords from the SERP data, "
        "(2) 4 concrete operational steps (no invented statistics), "
        "(3) 2 gaps/contradictions the top-ranking posts miss, "
        "(4) 3 real FAQs (prefer People Also Ask above), and "
        "(5) where an open-source tool like OpenGTM (https://github.com/CarlGrantAcquah/OpenGTM) fits naturally.",
        max_tokens=1100,
        json_mode=True,
    )

    # STAGE 2: Value-Add SEO Article HTML Body
    article_html = groq_call(
        "Write a clean, publish-ready HTML article body (NO html/head/body tags) for: " + topic
        + "\nGround every claim in this brief:\n" + brief
        + "\nRequired structure: <blockquote><strong>TL;DR:</strong> 2-sentence takeaway.</blockquote>, "
        "clear <h2> sections covering what competing pages miss, one compact HTML <table> comparing approaches, "
        "a 10-point Before You Launch <ul> checklist, a Limits and Human Verification section, "
        "a 3-question <h2>FAQ</h2>, and a 1-sentence CTA linking to https://github.com/CarlGrantAcquah/OpenGTM.",
        max_tokens=3800,
    )

    post_path = os.path.join(ROOT, "blog", "posts", slug + ".html")
    os.makedirs(os.path.dirname(post_path), exist_ok=True)
    page = (
        "<!doctype html><html lang='en'><head><meta charset='utf-8'>"
        "<meta name='viewport' content='width=device-width,initial-scale=1'>"
        "<title>" + topic + " | OpenGTM</title>"
        "<meta name='description' content='" + topic + " — practical guide from OpenGTM.'>"
        "<style>body{margin:0;font-family:Inter,system-ui,sans-serif;background:#0b0d14;color:#eef2ff;line-height:1.7}"
        ".wrap{max-width:780px;margin:0 auto;padding:40px 20px}a{color:#a5b4fc}"
        "blockquote{margin:18px 0;padding:14px 18px;border-left:3px solid #6366f1;background:#131724;border-radius:8px}"
        "table{width:100%;border-collapse:collapse;margin:18px 0;font-size:14px}"
        "th,td{border:1px solid rgba(255,255,255,.12);padding:10px;text-align:left}th{background:#131724}</style>"
        "<link rel='icon' type='image/png' href='/favicon.png' />"
        "<style id='og-layout-guard'>body{background:#0b1020;color:#e5e7eb}body > section, body > div.og-extra-wrap, body > h2, body > h3, body > p, body > ul, body > details, body > .author-box{max-width:780px;margin-left:auto;margin-right:auto;padding-left:20px;padding-right:20px;box-sizing:border-box;}</style>"
        "</head>"
        "<body><div class='wrap'>"
        "<nav class='og-crumb' aria-label='Breadcrumb' style='font-size:13px;margin:0 0 18px;display:flex;gap:8px;flex-wrap:wrap;align-items:center;color:#9aa4bf'><a href='/blog/' style='color:#a78bfa;text-decoration:none'>&larr; All Posts</a><span aria-hidden='true'>&middot;</span><a href='/' style='color:#a78bfa;text-decoration:none'>OpenGTM Home</a><span aria-hidden='true'>&middot;</span><a href='https://github.com/CarlGrantAcquah/OpenGTM' target='_blank' rel='noopener' style='color:#a78bfa;text-decoration:none'>GitHub (MIT)</a></nav>"
        "<h1>" + topic + "</h1>"
        "<p class='meta' style='color:#9aa4bf;font-size:13px;margin:0 0 22px'>Updated " + TODAY + " &middot; By Carl Grant-Acquah &middot; OpenGTM</p>"
        + article_html + "</div></body></html>"
    )
    AUTHOR_BOX_HTML = "<link rel=\"icon\" type=\"image/png\" href=\"/favicon.png\" /><style id=\"opengtm-blog-fix\">body{background:#060913!important;color:#e2e8f0!important;font-family:Inter,-apple-system,BlinkMacSystemFont,sans-serif;}main,article,.container,.post,.content{max-width:780px!important;margin-left:auto!important;margin-right:auto!important;padding-left:20px;padding-right:20px;box-sizing:border-box;}pre,code{white-space:pre-wrap!important;word-break:break-word!important;overflow-wrap:anywhere!important;max-width:100%!important;box-sizing:border-box;}pre{overflow-x:auto!important;padding:14px 16px!important;border-radius:12px!important;background:rgba(15,23,42,0.85)!important;border:1px solid rgba(148,163,184,0.2)!important;}table{display:block;width:100%!important;overflow-x:auto!important;border-collapse:collapse;}img{max-width:100%;height:auto;}.author-box{max-width:780px!important;margin:44px auto 40px!important;padding:26px!important;border:1px solid rgba(148,163,184,0.2)!important;border-radius:20px!important;background:rgba(15,23,42,0.88)!important;color:#e2e8f0!important;display:flex!important;gap:20px!important;align-items:center!important;flex-wrap:wrap!important;box-sizing:border-box!important;}.author-box a{padding:6px 12px;border-radius:8px;background:rgba(148,163,184,0.12);color:#e2e8f0!important;border:1px solid rgba(148,163,184,0.2);text-decoration:none!important;font-size:13px;font-weight:600;}.author-box a:hover{background:rgba(99,102,241,0.25);color:#fff!important;}@media(max-width:680px){.author-box{flex-direction:column!important;text-align:center!important;}.author-box .ab-links{justify-content:center!important;}}</style><div class=\"author-box\"><img src=\"../../author.png\" alt=\"Carl Grant-Acquah\" style=\"width:84px;height:84px;border-radius:999px;object-fit:cover;border:3px solid rgba(129,140,248,0.45);flex-shrink:0;\" /><div style=\"flex:1;min-width:220px;\"><div style=\"font-size:18px;font-weight:700;color:#fff;margin-bottom:6px;\">Built by Carl Grant-Acquah</div><p style=\"margin:0 0 12px;font-size:14px;color:#94a3b8;line-height:1.55;\">Independent builder based in Accra, Ghana. I built OpenGTM so solo founders and small teams can run honest, verifiable B2B outbound and AI reply workflows without hitting a $30 card wall.</p><div class=\"ab-links\" style=\"display:flex;gap:10px;flex-wrap:wrap;\"><a href=\"/carl-grant-acquah/\">Full Bio</a><a href=\"https://www.linkedin.com/in/carl-grant-acquah/\" target=\"_blank\" rel=\"noopener\">LinkedIn</a><a href=\"https://books2read.com/u/WKjAQ1\" target=\"_blank\" rel=\"noopener\">Calm in Chaos</a><a href=\"mailto:carl@opengtm.online\">carl@opengtm.online</a><a href=\"https://calendly.com/acquahgrantcarl/30min\" target=\"_blank\" rel=\"noopener\">Book a 30-min call</a><a href=\"https://github.com/CarlGrantAcquah/OpenGTM\" target=\"_blank\" rel=\"noopener\">GitHub Repo</a><a href=\"../../index.html#waitlist\">Join Waitlist</a></div></div></div>"
    if 'class="author-box"' not in page:
        page = page.replace('</body>', AUTHOR_BOX_HTML + '\n</body>', 1) if '</body>' in page else (page + AUTHOR_BOX_HTML)
    with open(post_path, "w", encoding="utf-8") as f:
        f.write(_enforce_post_standards(page))

    # Update blog/index.html
    idx_path = os.path.join(ROOT, "blog", "index.html")
    with open(idx_path, "r", encoding="utf-8") as f:
        idx_html = f.read()
    entry = "<div class='post'><div style='font-size:12px;color:#9aa4bf'>" + TODAY + "</div><h2 style='margin:6px 0'><a href='posts/" + slug + ".html'>" + topic + "</a></h2></div>\n  <!-- POSTS_LIST -->"
    if ("posts/" + slug + ".html") not in idx_html:
        idx_html = idx_html.replace("<!-- POSTS_LIST -->", entry, 1)
        with open(idx_path, "w", encoding="utf-8") as f:
            f.write(idx_html)

    # Adapted Social Posts (reliable per-platform generation — zero JSON breakage)
    soc_dir = os.path.join(ROOT, "social-queue", TODAY)
    os.makedirs(soc_dir, exist_ok=True)
    for fname, label, rule in (
        ("x-thread.txt", "X / Twitter 4-tweet thread", "Number tweets 1/ to 4/, crisp and practical, include Post URL in tweet 4."),
        ("linkedin-post.txt", "LinkedIn post", "Warm founder voice, short paragraphs, practical takeaway, end with Post URL."),
        ("reddit-post.txt", "Reddit post (r/SaaS or r/entrepreneur)", "Helpful, non-salesy title + body sharing concrete lessons, mention Post URL naturally at the end."),
        ("hn-note.txt", "Hacker News short note", "Concise, technical, matter-of-fact summary with Post URL."),
    ):
        post_txt = groq_call(
            "Write a ready-to-paste " + label + " adapting this article. Zero hype.\n"
            "Rule: " + rule + "\nTopic: " + topic + "\nPost URL: " + post_url + "\nBrief:\n" + brief,
            max_tokens=700,
        )
        with open(os.path.join(soc_dir, fname), "w", encoding="utf-8") as f:
            f.write(post_txt.strip() + "\n")

    # Build-in-Public Founder Journey Posts
    bip_dir = os.path.join(ROOT, "build-in-public", TODAY)
    os.makedirs(bip_dir, exist_ok=True)
    bip_raw = groq_call(
        "Write 3 authentic build-in-public posts sharing our real journey building OpenGTM "
        "(open-source local-first B2B outbound engine, zero $30 card wall, Resource-Aware AI Auto-Reply Pipeline).\n"
        "Today angle: " + bip_angle + "\nNo buzzwords. Return ONLY valid JSON with keys: "
        "x_build_in_public, linkedin_build_in_public, reddit_build_in_public",
        max_tokens=1100,
        json_mode=True,
    )
    mb = re.search(r"\{.*\}", bip_raw, re.S)
    bip = json.loads(mb.group(0)) if mb else {"x_build_in_public": bip_raw, "linkedin_build_in_public": "", "reddit_build_in_public": ""}
    for fname, key in (("x-build-in-public.txt", "x_build_in_public"), ("linkedin-build-in-public.txt", "linkedin_build_in_public"), ("reddit-build-in-public.txt", "reddit_build_in_public")):
        with open(os.path.join(bip_dir, fname), "w", encoding="utf-8") as f:
            f.write(str(bip.get(key, "")).strip() + "\n")

    print("GENERATED_OK", slug)

if __name__ == "__main__":
    main()
    import subprocess, sys
    subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), "update_sitemap.py")], check=False)


def _enforce_post_standards(html_txt):
    import re as _re
    # Remove duplicate second <h1> generated inside body
    h1s = list(_re.finditer(r'<h1\b[^>]*>.*?</h1>', html_txt, _re.S | _re.I))
    if len(h1s) >= 2:
        s = h1s[1]
        html_txt = html_txt[:s.start()] + html_txt[s.end():]
    # Convert stray **bold** markdown inside body
    if "<body" in html_txt:
        bi = html_txt.find("<body")
        html_txt = html_txt[:bi] + _re.sub(r'\*\*([^*\n]{2,120})\*\*', r'<strong>\1</strong>', html_txt[bi:])
    # Guarantee root-relative favicon
    fav = '<link rel="icon" type="image/png" href="/favicon.png" />'
    if "</head>" in html_txt and 'rel="icon"' not in html_txt:
        html_txt = html_txt.replace("</head>", "  " + fav + "\n</head>", 1)
    return html_txt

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
    if not GROQ_KEY:
        raise RuntimeError("Missing GROQ_API_KEY environment variable")
    last_err = None
    for model in dict.fromkeys([m for m in GROQ_MODELS if m]):
        try:
            req = urllib.request.Request(
                "https://api.groq.com/openai/v1/chat/completions",
                data=json.dumps({
                    "model": model,
                    "messages": [{"role": "user", "content": prompt}],
                    "temperature": 0.4,
                    "max_tokens": max_tokens,
                }).encode("utf-8"),
                headers={
                    "Authorization": "Bearer " + GROQ_KEY,
                    "Content-Type": "application/json",
                    "User-Agent": UA,
                },
                method="POST",
            )
            with urllib.request.urlopen(req, timeout=60) as resp:
                raw = resp.read().decode("utf-8")
            return json.loads(raw)["choices"][0]["message"]["content"].strip()
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", errors="ignore")[:300]
            last_err = f"{model} HTTP {e.code}: {body}"
            print("GROQ_RETRY:", last_err)
        except Exception as e:
            last_err = f"{model}: {e}"
            print("GROQ_RETRY:", last_err)
    raise RuntimeError("All Groq models failed: " + str(last_err))

def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:60]

def main():
    day_idx = NOW_UTC.timetuple().tm_yday
    topic = TOPICS[day_idx % len(TOPICS)]
    bip_angle = BUILD_IN_PUBLIC_ANGLES[day_idx % len(BUILD_IN_PUBLIC_ANGLES)]
    slug = TODAY + "-" + slugify(topic)
    site_url = os.environ.get("SITE_BASE_URL", "https://carlgrantacquah.github.io/OpenGTM-Site")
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
        max_tokens=2200,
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
        "th,td{border:1px solid rgba(255,255,255,.12);padding:10px;text-align:left}th{background:#131724}</style></head>"
        "<body><div class='wrap'><p><a href='../index.html'>&larr; All Posts</a> &bull; <a href='../../index.html'>OpenGTM</a></p>"
        "<p style='color:#9aa4bf;font-size:13px'>" + TODAY + "</p>"
        "<h1>" + topic + "</h1>" + article_html + "</div></body></html>"
    )
    with open(post_path, "w", encoding="utf-8") as f:
        f.write(page)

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

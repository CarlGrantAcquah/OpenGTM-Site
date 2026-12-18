# GitHub Controls & Daily Content Cheat Sheet

Quick commands for managing **OpenGTM-Site** (daily blog, adapted social posts, and build-in-public posts).

## 1. Pull Latest Generated Posts to Your Mac
```bash
cd /Users/user/CarlClaudeCode/OpenGTM-Site && git pull
```

## 2. List All Generated Blog Posts, Social Packs & Build-in-Public Posts
```bash
cd /Users/user/CarlClaudeCode/OpenGTM-Site && ls -la blog/posts social-queue build-in-public
```

## 3. Read & Copy Today's Social Pack (or Build-in-Public Pack)
```bash
cd /Users/user/CarlClaudeCode/OpenGTM-Site && TODAY=$(date -u +%Y-%m-%d) && head -n 100 social-queue/$TODAY/*.txt build-in-public/$TODAY/*.txt
```
Copy any single file straight to your macOS clipboard:
```bash
pbcopy < social-queue/$(date -u +%Y-%m-%d)/linkedin-post.txt
```

## 4. Trigger a Fresh Blog + Social Run Manually
```bash
gh workflow run daily-blog.yml --repo CarlGrantAcquah/OpenGTM-Site
```

## 5. Check Recent Workflow Runs & Failure Logs
```bash
gh run list --repo CarlGrantAcquah/OpenGTM-Site --limit 5
gh run view <RUN_ID> --repo CarlGrantAcquah/OpenGTM-Site --log-failed
```

## 6. View Directly on GitHub.com (No Terminal Needed)
- Live site: `https://carlgrantacquah.github.io/OpenGTM-Site/`
- Blog index: `https://carlgrantacquah.github.io/OpenGTM-Site/blog/`
- Social queue folder: `https://github.com/CarlGrantAcquah/OpenGTM-Site/tree/main/social-queue`
- Build-in-public folder: `https://github.com/CarlGrantAcquah/OpenGTM-Site/tree/main/build-in-public`
- GitHub Actions runs: `https://github.com/CarlGrantAcquah/OpenGTM-Site/actions`

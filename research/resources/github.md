# GitHub Capture Guide (Details)

## Actual Repo
- **GitHub URL**: https://github.com/maxlife11/ai-factory-flora  
- **Clone URL**: `https://github.com/maxlife11/ai-factory-flora.git`  
- **Local path**: `/var/minis/workspace/ai-factory-flora`

## Push workflow (already done)
1. Repo created via GitHub API (`POST https://api.github.com/user/repos`).
2. Local git repo initialized.
3. All files committed and pushed to `origin` (`https://github.com/maxlife11/ai-factory-flora.git`).

## To add new content
```bash
cd /var/minis/workspace/ai-factory-flora
git add -A
git commit -m "Add/Update <file>"
git push origin main
```

## Helper scripts in /var/minis (for future use)
- `create_repo.py` – create a GitHub repo via API (set `GITHUB_TOKEN`).
- `add_readme.py` – push an AI‑agent‑friendly README to a configured repo.
- `api_add_file.py` – add one or more files via the GitHub Content API.
- `add_to_repo.py` – full‑featured file adder (checks existing files).

See the earlier workflow output for exact usage examples.

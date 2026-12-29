# Notion Capture Guide (Detailed)

## Prerequisites
1. **Notion integration token**  
   - Go to **Notion → Settings & Members → Integrations → Create integration**.  
   - Copy the **Internal Integration ID** and the **Secret token** (starts with `secret_…`).  
   - Export them as environment variables:

```bash
export NOTION_TOKEN="secret_…"
export NOTION_PARENT_PAGE_ID="your‑parent‑page‑id"
```

2. **GitHub token** (already set as `GITHUB_TOKEN` for repo work).

## Step‑by‑step: Create a Notion page that embeds the GitHub repo

### 1️⃣ Create a parent page (once)
- Open Notion, create a new page where you want the repo embedded.  
- Click **•••** → **Copy link** → the link contains the page ID (e.g., `1234567890abcdef1234567890abcd`).  
- Set `NOTION_PARENT_PAGE_ID` to that ID.

### 2️⃣ Create a new page (or use an existing one) that will host the repo embed
```bash
curl -X POST \
  -H "Authorization: Bearer $NOTION_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
        "parent": {"type": "page_id", "page_id": "'"$NOTION_PARENT_PAGE_ID"'"},
        "properties": {
          "title": {"title": [{"text": {"content": "Dad Half Dev – Blog Digest"}}]}
        },
        "children": [
          {
            "object": "block",
            "type": "paragraph",
            "paragraph": {
              "rich_text": [{"text": {"content": "GitHub repository:"}}],
              "annotations": {"code": false, "italic": false, "bold": false, "strikethrough": false, "underline": false, "horizontal": false, "list": "bullet"}
            }
          },
          {
            "object": "block",
            "type": "embed",
            "embed": {
              "url": "https://github.com/maxlife11/ai-factory-flora"
            }
          }
        ]
      }' \
  https://api.notion.com/v1/pages
```

**Result:** a Notion page with a heading and a clickable GitHub embed.

### 3️⃣ Create a database inside the same parent page
```bash
curl -X POST \
  -H "Authorization: Bearer $NOTION_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Notion-Version: 2022-06-28" \
  -d '{
        "parent": {"type": "page_id", "page_id": "'"$NOTION_PARENT_PAGE_ID"'"},
        "title": [{"text": {"content": "Blog‑Digest Tracker"}}],
        "properties": {
          "Post": {"title": {}},
          "Stars": {"number": {"format": "integer"}},
          "Last Updated": {"date": {}}
        }
      }' \
  https://api.notion.com/v1/databases
```

The response contains a `database_id`. Save it (e.g., `DB_ID=$(...)`).

### 4️⃣ Populate the database (example row)
```bash
curl -X POST \
  -H "Authorization: Bearer $NOTION_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Notion-Version: 2022-06-28" \
  -d '{
        "parent": {"database_id": "'"$DB_ID"'"},
        "properties": {
          "Post": {"title": [{"text": {"content": "Post 1 – Intro to Agents"}}]},
          "Stars": {"number": {"format": "integer", "value": 12}},
          "Last Updated": {"date": {"start": "2025-08-01"}}
        }
      }' \
  https://api.notion.com/v1/pages
```

### 5️⃣ Query the database (optional, for LLM feeding)
```bash
curl -s "https://api.notion.com/v1/databases/<database-id>/query" \
  -H "Authorization: Bearer $NOTION_TOKEN" \
  -H "Notion-Version: 2022-06-28" > /tmp/notion-db.json
```

### 6️⃣ Feed the JSON to the LLM (example)
```bash
minis-model-use run \
  --model openrouter/free \
  --prompt "$(cat /tmp/notion-db.json)" \
  --system "You are a data‑ analyst. Summarise the top‑3 posts by star count and suggest next steps."
```

The model receives the full database dump and can produce a concise report.

---

## Quick cheat‑sheet

| Action | Command (replace placeholders) |
|--------|--------------------------------|
| **Create page with embed** | `curl -X POST -H "Authorization: Bearer $NOTION_TOKEN" -H "Content-Type: application/json" -d '{"parent":{"type":"page_id","page_id":"'"$NOTION_PARENT_PAGE_ID"'"},"properties":{"title":{"title":[{"text":{"content":"Dad Half Dev – Blog Digest"}}]}}','children':[{"object":"block","type":"paragraph","paragraph":{"rich_text":[{"text":{"content":"GitHub repository:"}}]},"annotations":{"code":false,"italic":false,"bold":false,"strikethrough":false,"underline":false,"horizontal":false,"list":"bullet"}},{"object":"block","type":"embed","embed":{"url":"https://github.com/maxlife11/ai-factory-flora"}}]}' https://api.notion.com/v1/pages` |
| **Create database** | `curl -X POST -H "Authorization: Bearer $NOTION_TOKEN" -H "Content-Type: application/json" -H "Notion-Version: 2022-06-28" -d '{"parent":{"type":"page_id","page_id":"'"$NOTION_PARENT_PAGE_ID"'"},"title":[{"text":{"content":"Blog‑Digest Tracker"}}],"properties":{"Post":{"title":{}},"Stars":{"number":{"format":"integer"}},"Last Updated":{"date":{}}}}' https://api.notion.com/v1/databases` |
| **Add row to database** | `curl -X POST -H "Authorization: Bearer $NOTION_TOKEN" -H "Content-Type: application/json" -H "Notion-Version: 2022-06-28" -d '{"parent":{"database_id":"<db-id>"},"properties":{"Post":{"title":[{"text":{"content":"Post 1 – Intro to Agents"}}]}},"Stars":{"number":{"format":"integer","value":12}},"Last Updated":{"date":{"start":"2025-08-01"}}}}' https://api.notion.com/v1/pages` |

---

## How to use with the LLM

1. **Export tokens** (once per session):
   ```bash
   export NOTION_TOKEN="secret_…"
   export NOTION_PARENT_PAGE_ID="your‑page‑id"
   ```
2. **Run the workflow script** (creates repo, adds README, creates Notion page + DB, then asks the LLM):
   ```bash
   bash /var/minis/workflow.sh
   ```
   The script will:
   - Create the GitHub repo (via `create_repo.py`).
   - Add a ready‑made README.
   - Build a Notion page + database that embeds the repo URL.
   - Query the LLM for a summary of the repo (via `openrouter/free`).

3. **Ask the LLM directly** (anytime):
   ```bash
   minis-model-use run \
     --model openrouter/free \
     --prompt "Summarise the main themes and top‑6 takeaways from https://github.com/maxlife11/ai-factory-flora. Give bullet points for an AI‑agent audience."
   ```

---

### 🎯 What you get after this setup
1. **GitHub repo** with all AI‑Factory‑Florida docs (including workstreams, research placeholders, expanded plan).  
2. **Notion page** that embeds the repo and holds a database you can populate with post metadata, star counts, etc.  
3. **LLM‑generated summary** (via `openrouter/free`) that you can paste into Notion or use as a quick reference for other agents/models.  

All steps are repeatable, scriptable, and fully automated once your GitHub and Notion tokens are set.  

--- 

**If you need any further tweaks** (e.g., custom repo name, different Notion layout, or additional sub‑agent research), just let me know and I’ll adjust the scripts or trigger the next research job. 🚀
import json, os, re, urllib.request

USER = os.environ.get("GH_USER", "Rajvardhansingh1")
LIMIT = 5
req = urllib.request.Request(
    f"https://api.github.com/users/{USER}/repos?sort=pushed&per_page=30",
    headers={"Authorization": f"Bearer {os.environ.get('GITHUB_TOKEN','')}",
             "Accept": "application/vnd.github+json"},
)
repos = json.load(urllib.request.urlopen(req))
repos = [r for r in repos if not r["fork"] and r["name"].lower() != USER.lower()][:LIMIT]

rows = ["| Repo | Description | Language | Last push |", "|---|---|---|---|"]
for r in repos:
    desc = (r["description"] or "").replace("|", "/")
    rows.append(f"| [{r['name']}]({r['html_url']}) | {desc} | {r['language'] or ''} | {r['pushed_at'][:10]} |")
block = "\n".join(rows)

text = open("README.md", encoding="utf-8").read()
text = re.sub(r"(<!-- RECENT-REPOS:START -->).*?(<!-- RECENT-REPOS:END -->)",
              lambda m: f"{m.group(1)}\n{block}\n{m.group(2)}", text, flags=re.S)
open("README.md", "w", encoding="utf-8").write(text)

"""Lab 2.3: a list of JSON objects, sorted and summarized.

Run:  python github_repos.py              (octocat)
      python github_repos.py torvalds     (any GitHub user)
"""
import sys

import requests

username = sys.argv[1] if len(sys.argv) > 1 else "octocat"
response = requests.get(f"https://api.github.com/users/{username}/repos",
                        params={"per_page": 100}, timeout=10)
response.raise_for_status()
repos = response.json()                      # a list of dicts, one per repository

print(f"{username} has {len(repos)} public repos. The five with the most stars:")
top = sorted(repos, key=lambda r: r["stargazers_count"], reverse=True)[:5]
for repo in top:
    language = repo["language"] or "-"       # language is null (None) for some repos
    print(f"  {repo['stargazers_count']:>7,} stars  {language:<12} {repo['name']}")

total = sum(r["stargazers_count"] for r in repos)
languages = {r["language"] for r in repos if r["language"]}
print(f"Total stars: {total:,}. Languages used: {', '.join(sorted(languages))}")

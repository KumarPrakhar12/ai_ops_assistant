import os
import requests

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
HEADERS = {"Authorization": f"token {GITHUB_TOKEN}"}

class GitHubTool:
    @staticmethod
    def search_repos(query, limit=5):
        """
        Search GitHub repos by query and return top N results.
        """
        url = f"https://api.github.com/search/repositories?q={query}&per_page={limit}"
        res = requests.get(url, headers=HEADERS)
        if res.status_code == 200:
            items = res.json()["items"]
            return [{"name": repo["name"], "stars": repo["stargazers_count"], "url": repo["html_url"]} for repo in items]
        return []

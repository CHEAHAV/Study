#Real-World Example

import requests
import json

class GitHubAPI:
    def __init__(self, token):
        self.base_url = "https://api.github.com"
        self.headers = {
            "Authorization": f"token {token}",
            "Accept": "application/vnd.github.v3+json"
        }
        self.session = requests.Session()
        self.session.headers.update(self.headers)
    
    def get_user_repos(self, username):
        url = f"{self.base_url}/users/{username}/repos"
        response = self.session.get(url, params={"per_page": 100})
        response.raise_for_status()
        return response.json()
    
    def create_issue(self, owner, repo, title, body=None):
        url = f"{self.base_url}/repos/{owner}/{repo}/issues"
        data = {"title": title}
        if body:
            data["body"] = body
        
        response = self.session.post(url, json=data)
        response.raise_for_status()
        return response.json()
    
    def close(self):
        self.session.close()

# Usage
github = GitHubAPI("your_github_token")
try:
    repos = github.get_user_repos("octocat")
    print(f"Found {len(repos)} repositories")
    
    # Create an issue
    issue = github.create_issue(
        owner="octocat",
        repo="Hello-World",
        title="Found a bug",
        body="Detailed description here..."
    )
    print(f"Issue created: {issue['html_url']}")
finally:
    github.close()
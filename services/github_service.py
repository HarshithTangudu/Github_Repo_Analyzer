import requests
import os
from flask import current_app

class GithubService:
    def __init__(self):
        self.base_url = "https://api.github.com"
        self.headers = {
            "Accept": "application/vnd.github.v3+json"
        }
        token = os.getenv("GITHUB_TOKEN")
        if token:
            self.headers["Authorization"] = f"token {token}"

    def get_repo_metadata(self, owner, repo):
        """Fetch repository metadata."""
        url = f"{self.base_url}/repos/{owner}/{repo}"
        response = requests.get(url, headers=self.headers)
        
        if response.status_code == 200:
            return response.json()
        elif response.status_code == 404:
            return None
        else:
            response.raise_for_status()

    def get_repo_contents(self, owner, repo, path=""):
        """
        recursively fetch file tree.
        Note: GitHub API has a tree limit. Using the recursive tree API is better for analysis.
        """
        # First get default branch
        metadata = self.get_repo_metadata(owner, repo)
        if not metadata:
            return None
            
        default_branch = metadata.get("default_branch", "main")
        
        # Get the tree recursively
        url = f"{self.base_url}/repos/{owner}/{repo}/git/trees/{default_branch}?recursive=1"
        response = requests.get(url, headers=self.headers)
        
        if response.status_code == 200:
            return response.json().get("tree", [])
        return []

    def get_file_content(self, owner, repo, path):
         # TODO: Implement if needed for deep analysis (e.g. reading requirements.txt)
         # using raw.githubusercontent.com is often easier/cheaper for raw text
         pass
